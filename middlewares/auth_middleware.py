"""
middlewares/auth_middleware.py — blocks unauthorized input & injects role + tenant_db.

Flow:
  1. Always allows /start (with or without tenant slug)
  2. For /start with slug -> binds user to tenant
  3. SAAS_ADMIN_ID — checks session in master.db, bypasses tenant check
  4. For authorized users -> injects tenant_db, tenant_slug, role, lang
  5. For unauthorized users -> blocks with "use your link" message
"""
from datetime import datetime
from typing import Callable, Dict, Any, Awaitable
from aiogram import BaseMiddleware
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from db.tenant_db_manager import tenant_manager, UserNotBoundError, TenantNotFoundError
from db.database import db
from db.master_db import master_db
from repositories.session_repo import SessionRepository
from constants.enums import Role
from states.admin_states import LoginState
from config import SAAS_ADMIN_ID
from utils.logger import logger

SAAS_ADMIN_COMMANDS = {
    "/add_tenant",
    "/list_tenants",
    "/disable_tenant",
    "/enable_tenant",
    "/tenant_info",
    "/gen_link",
    "/gen_invite",
    "/ocr_debug",
    "/switch_tenant",
}


class AuthMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[Message, Dict[str, Any]], Awaitable[Any]],
        event: Message | CallbackQuery,
        data: Dict[str, Any]
    ) -> Any:

        user = event.from_user
        if not user:
            return await handler(event, data)

        # ── Allow /start unconditionally ─────────────────────────────────
        if isinstance(event, Message) and event.text and event.text.startswith("/start"):
            parts = event.text.split(maxsplit=1)
            if len(parts) > 1:
                invite_or_slug = parts[1].strip()
                await self._try_bind_user(user.id, invite_or_slug, event)
            data["role"] = None
            data["lang"] = "ru"
            data["tenant_slug"] = None
            data["tenant_db"] = None
            return await handler(event, data)

        # ── Allow login FSM states unconditionally ──────────────────────
        state: FSMContext = data.get("state")
        if state:
            current_state = await state.get_state()
            login_states = [
                LoginState.waiting_language.state,
                LoginState.waiting_role.state,
                LoginState.waiting_username.state,
                LoginState.waiting_password.state,
                LoginState.waiting_manager_select.state,
                LoginState.waiting_language_change.state,
            ]
            if current_state in login_states:
                try:
                    tenant_slug, tenant_db = await tenant_manager.get_tenant_db_by_user(user.id)
                    data["tenant_slug"] = tenant_slug
                    data["tenant_db"] = tenant_db
                except UserNotBoundError:
                    data["tenant_slug"] = None
                    data["tenant_db"] = None
                data["role"] = None

                # Preserve language selected in FSM state (so Uzbek/Russian UI stays consistent)
                # If not set yet, default to ru.
                try:
                    fsm_lang = (await state.get_data()).get("lang") if state else None
                except Exception:
                    fsm_lang = None
                data["lang"] = fsm_lang or "ru"

                return await handler(event, data)

        is_saas_command = (
            isinstance(event, Message)
            and bool(event.text)
            and event.text.split(maxsplit=1)[0] in SAAS_ADMIN_COMMANDS
        )

        # ── For SaaS admin, tenant menu actions should still use tenant DB
        if user.id == SAAS_ADMIN_ID and not is_saas_command:
            try:
                tenant_slug, tenant_db = await tenant_manager.get_tenant_db_by_user(user.id)
                session_repo = SessionRepository(tenant_db)
                is_valid, role, lang = await session_repo.is_valid(user.id)
                if is_valid:
                    if hasattr(tenant_db, '_connection'):
                        db.set_tenant_connection(tenant_db._connection)
                    data["tenant_slug"] = tenant_slug
                    data["tenant_db"] = tenant_db
                    data["role"] = role
                    data["lang"] = lang
                    data["user_display_name"] = await session_repo.get_display_name(user.id)
                    return await handler(event, data)
            except (UserNotBoundError, TenantNotFoundError):
                pass

        # ── Check session in master.db for SAAS_ADMIN ──────────────────
        if user.id == SAAS_ADMIN_ID:
            admin_session = SessionRepository(master_db)
            is_valid, role, lang = await admin_session.is_valid(user.id)
            if is_valid:
                data["role"] = role
                data["lang"] = lang
                data["tenant_slug"] = "__saas_admin__"
                data["tenant_db"] = None
                data["user_display_name"] = await admin_session.get_display_name(user.id)
                # Restore default DB connection for SaaS commands
                db.set_tenant_connection(None)
                return await handler(event, data)
            else:
                # SAAS_ADMIN not logged in yet — let through to login FSM
                data["role"] = None
                data["lang"] = "ru"
                data["tenant_slug"] = None
                data["tenant_db"] = None
                return await handler(event, data)

        # ── Resolve tenant for regular users ──────────────────────────
        try:
            tenant_slug, tenant_db = await tenant_manager.get_tenant_db_by_user(user.id)
        except UserNotBoundError:
            await event.answer(
                "❌ Вы не привязаны ни к одной автомойке.\n"
                "Используйте ссылку для входа, полученную от администратора.",
                show_alert=isinstance(event, CallbackQuery),
            )
            return
        except TenantNotFoundError:
            await event.answer(
                "❌ Ваша автомойка отключена. Свяжитесь с администратором.",
                show_alert=isinstance(event, CallbackQuery),
            )
            return

        # ── Check session in tenant DB ─────────────────────────────────
        session_repo = SessionRepository(tenant_db)
        is_valid, role, lang = await session_repo.is_valid(user.id)
        if not is_valid:
            from utils.i18n import t
            text = t(lang, "session_expired")
            if isinstance(event, Message):
                await event.answer(text)
            else:
                await event.message.answer(text)
                await event.answer()
            return

        # Set current tenant connection so global `db` works for all handlers
        if hasattr(tenant_db, '_connection'):
            db.set_tenant_connection(tenant_db._connection)

        # Get tenant count for multi-tenant features
        tenant_count = await tenant_manager.get_tenant_count(user.id)

        # Inject everything into handler
        data["tenant_slug"] = tenant_slug
        data["tenant_db"] = tenant_db
        data["role"] = role
        data["lang"] = lang
        data["tenant_count"] = tenant_count
        data["user_display_name"] = await session_repo.get_display_name(user.id)
        return await handler(event, data)

    async def _try_bind_user(self, telegram_id: int, invite_or_slug: str, event: Message) -> None:
        """Try to bind user to a tenant via /start <slug> or /start <invite_token>."""
        try:
            invite = await master_db.get_invite(invite_or_slug)
            if invite:
                if invite.get("used_by"):
                    await event.answer("❌ Эта ссылка уже использована.")
                    return
                if str(invite.get("expires_at")) < datetime.now().strftime("%Y-%m-%d %H:%M:%S"):
                    await event.answer("❌ Срок действия этой ссылки истек.")
                    return
                if not invite.get("tenant_is_active"):
                    await event.answer("❌ Эта автомойка отключена.")
                    return
                tenant_slug = invite["tenant_slug"]
                await tenant_manager.bind_user_to_tenant(telegram_id, tenant_slug, invite["role"])
                await master_db.mark_invite_used(invite_or_slug, telegram_id)
                logger.info(f"User {telegram_id} bound to tenant '{tenant_slug}' via invite")
                return

            tenant_slug = invite_or_slug
            tenant = await tenant_manager.bind_user_to_tenant(telegram_id, tenant_slug)
            if tenant:
                logger.info(f"User {telegram_id} bound to tenant '{tenant_slug}'")
            else:
                logger.warning(f"User {telegram_id} tried invalid tenant '{tenant_slug}'")
        except Exception as e:
            logger.error(f"Error binding user {telegram_id} to tenant '{tenant_slug}': {e}")
