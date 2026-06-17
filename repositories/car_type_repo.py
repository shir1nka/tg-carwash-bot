"""repositories/car_type_repo.py — DB operations for car_types table."""
from entities.models import CarType
from db.database import Database


class CarTypeRepository:

    def __init__(self, db: Database):
        self.db = db

    async def get_all_active(self) -> list[CarType]:
        rows = await self.db.fetchall(
            "SELECT id, slug, name_ru, name_uz, icon, is_builtin, sort_order, is_active "
            "FROM car_types WHERE is_active=1 ORDER BY sort_order, id"
        )
        return [CarType(**dict(r)) for r in rows]

    async def get_all(self) -> list[CarType]:
        rows = await self.db.fetchall(
            "SELECT id, slug, name_ru, name_uz, icon, is_builtin, sort_order, is_active "
            "FROM car_types ORDER BY sort_order, id"
        )
        return [CarType(**dict(r)) for r in rows]

    async def get_by_slug(self, slug: str) -> CarType | None:
        row = await self.db.fetchone(
            "SELECT id, slug, name_ru, name_uz, icon, is_builtin, sort_order, is_active "
            "FROM car_types WHERE slug=?",
            (slug,),
        )
        return CarType(**dict(row)) if row else None

    async def get_by_id(self, car_type_id: int) -> CarType | None:
        row = await self.db.fetchone(
            "SELECT id, slug, name_ru, name_uz, icon, is_builtin, sort_order, is_active "
            "FROM car_types WHERE id=?",
            (car_type_id,),
        )
        return CarType(**dict(row)) if row else None

    async def add(self, slug: str, name_ru: str, name_uz: str, icon: str) -> CarType:
        max_order = await self.db.fetchone("SELECT COALESCE(MAX(sort_order), 0) + 1 AS n FROM car_types")
        sort_order = max_order["n"] if max_order else 1
        await self.db.execute(
            "INSERT INTO car_types (slug, name_ru, name_uz, icon, sort_order) VALUES (?, ?, ?, ?, ?)",
            (slug, name_ru, name_uz, icon, sort_order),
        )
        row = await self.db.fetchone("SELECT last_insert_rowid()")
        return await self.get_by_id(row[0])

    async def update(self, car_type_id: int, name_ru: str, name_uz: str, icon: str) -> None:
        await self.db.execute(
            "UPDATE car_types SET name_ru=?, name_uz=?, icon=? WHERE id=?",
            (name_ru, name_uz, icon, car_type_id),
        )

    async def deactivate(self, car_type_id: int) -> None:
        await self.db.execute(
            "UPDATE car_types SET is_active=0 WHERE id=?",
            (car_type_id,),
        )

    async def is_used_in_orders(self, slug: str) -> bool:
        row = await self.db.fetchone(
            "SELECT COUNT(*) AS c FROM orders WHERE vehicle_type=?",
            (slug,),
        )
        return row["c"] > 0 if row else False

    async def is_used_in_prices(self, slug: str) -> bool:
        row = await self.db.fetchone(
            "SELECT COUNT(*) AS c FROM service_prices WHERE vehicle_type=?",
            (slug,),
        )
        return row["c"] > 0 if row else False

    async def count_active(self) -> int:
        row = await self.db.fetchone("SELECT COUNT(*) AS c FROM car_types WHERE is_active=1")
        return row["c"] if row else 0
