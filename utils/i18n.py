"""
utils/i18n.py — Localization dictionary and translation function.
"""

TEXTS = {
    # ── Basic navigation / Language Selection
    "lang_prompt": {
        "ru": "🇺🇿 O'zbek tili / 🇷🇺 Русский язык\n\nIltimos, tilni tanlang:\nПожалуйста, выберите язык:",
        "uz": "🇺🇿 O'zbek tili / 🇷🇺 Русский язык\n\nIltimos, tilni tanlang:\nПожалуйста, выберите язык:"
    },

    # ── Roles & Auth
    "welcome_head": {
        "ru": "👑 Добро пожаловать, Глава автомойки! 👑\n\n✨ У вас полный доступ к системе\n🔧 Управление сотрудниками\n📊 Просмотр отчетов\n💰 Финансовый контроль",
        "uz": "👑 Xush kelibsiz, Avtomoyka rahbari! 👑\n\n✨ Sizda tizimga to'liq ruxsat bor\n🔧 Xodimlarni boshqarish\n📊 Hisobotlarni ko'rish\n💰 Moliyaviy nazorat"
    },
    "welcome_manager": {
        "ru": "🧑‍💼 Добро пожаловать, Менеджер! 🧑‍💼\n\n✨ Доступные функции:\n📋 Создание заказов\n🚗 Управление услугами\n🕐 Работа со сменами\n📊 Просмотр статистики",
        "uz": "🧑‍💼 Xush kelibsiz, Menejer! 🧑‍💼\n\n✨ Mavjud funktsiyalar:\n📋 Buyurtmalarni yaratish\n🚗 Xizmatlarni boshqarish\n🕐 Smenalar bilan ishlash\n📊 Statistikani ko'rish"
    },
    "role_head": {
        "ru": "👑 Глава",
        "uz": "👑 Rahbar"
    },
    "role_manager": {
        "ru": "🧑‍💼 Менеджер",
        "uz": "🧑‍💼 Menejer"
    },
    "choose_role_prompt": {
        "ru": "👤 Выберите свою роль:",
        "uz": "👤 O'zingizning rolingizni tanlang:"
    },
    "invalid_role": {
        "ru": "❌ Неверный выбор. Пожалуйста, выберите Главу или Менеджера.",
        "uz": "❌ Noto'g'ri tanlov. Iltimos, Rahbar yoki Menejerni tanlang."
    },
    "choose_language_now": {
        "ru": "✅ Вход выполнен успешно!\n\nТеперь выберите язык интерфейса:",
        "uz": "✅ Tizimga muvaffaqiyatli kirdingiz!\n\nEndi interfeys tilini tanlang:"
    },
    "enter_login": {
        "ru": "🔐 Введите логин администратора:",
        "uz": "🔐 Administrator loginini kiriting:"
    },
    "enter_password": {
        "ru": "🔑 Введите пароль:",
        "uz": "🔑 Parolni kiriting:"
    },
    "wrong_login": {
        "ru": "❌ Неверный логин. Попробуйте еще раз.",
        "uz": "❌ Noto'g'ri login. Qaytadan urinib ko'ring."
    },
    "wrong_password": {
        "ru": "❌ Неверный пароль. Попробуйте еще раз.",
        "uz": "❌ Noto'g'ri parol. Qaytadan urinib ko'ring."
    },
    "login_success_head": {
        "ru": "✅ Вход выполнен успешно!\n\nВы вошли как Глава автомойки.",
        "uz": "✅ Tizimga muvaffaqiyatli kirdingiz!\n\nSiz avtomoyka rahbari sifatida kirdingiz."
    },
    "login_success_manager": {
        "ru": "✅ Вход выполнен успешно!\n\nВы вошли как Менеджер.",
        "uz": "✅ Tizimga muvaffaqiyatli kirdingiz!\n\nSiz menejer sifatida kirdingiz."
    },
    "wrong_credentials": {
        "ru": "❌ Не удалось войти.\n\nПроверьте логин/пароль или выберите другую роль.",
        "uz": "❌ Kirish muvaffaqiyatsiz.\n\nLoginni/parolni tekshiring yoki boshqa rolni tanlang."
    },
    "logout_success": {
        "ru": "🚪 Вы вышли из системы.\n\nНажмите /start для входа",
        "uz": "🚪 Tizimdan chiqdingiz.\n\nKirish uchun /start ni bosing"
    },
    "head_panel": {
        "ru": "👑 <b>ПАНЕЛЬ ГЛАВЫ</b>\n\nВыберите раздел:",
        "uz": "👑 <b>RAHBAR PANELI</b>\n\nBo'limni tanlang:"
    },
    "manager_panel": {
        "ru": "🧑‍💼 <b>ПАНЕЛЬ МЕНЕДЖЕРА</b>\n\nВыберите раздел:",
        "uz": "🧑‍💼 <b>MENEJER PANELI</b>\n\nBo'limni tanlang:"
    },
    "session_expired": {
        "ru": "⏳ Сессия истекла или вы не авторизованы. Нажмите /start для входа.",
        "uz": "⏳ Sessiya tugadi yoki avtorizatsiyadan o'tmagansiz. Kirish uchun /start ni bosing."
    },

    # ── Admin Menu
    "menu_employees": {
        "ru": "👥 Сотрудники",
        "uz": "👥 Xodimlar"
    },
    "menu_services": {
        "ru": "💰 Услуги и цены",
        "uz": "💰 Xizmatlar va narxlar"
    },
    "menu_create_order": {
        "ru": "📝 Создать заказ",
        "uz": "📝 Buyurtma yaratish"
    },
    "menu_view_orders": {
        "ru": "📋 Завершение заказов",
        "uz": "📋 Buyurtmalarni yakunlash"
    },
    "menu_shift": {
        "ru": "💵 Касса (Смена)",
        "uz": "💵 Kassa (Smena)"
    },
    "menu_attendance": {
        "ru": "📊 Посещаемость",
        "uz": "📊 Davomat"
    },
    "menu_report": {
        "ru": "📊 Отчет Excel",
        "uz": "📊 Excel hisobot"
    },
    "menu_expenses": {
        "ru": "💸 Расходы",
        "uz": "💸 Xarajatlar"
    },
    "menu_managers": {
        "ru": "👔 Менеджеры",
        "uz": "👔 Menejerlar"
    },
    "menu_language": {
        "ru": "🌐 Язык",
        "uz": "🌐 Til"
    },
    "lang_changed": {
        "ru": "✅ Язык изменен на Русский",
        "uz": "✅ Til O'zbek tiliga o'zgartirildi"
    },
    "menu_logout": {
        "ru": "🚪 Выйти",
        "uz": "🚪 Chiqish"
    },

    "saas_menu_car_list": {
        "ru": "📋 Список автомоек",
        "uz": "📋 Avtomoykalar ro'yxati"
    },
    "saas_menu_create_carwash": {
        "ru": "➕ Создать автомойку",
        "uz": "➕ Avtomoyka yaratish"
    },
    "saas_menu_switch": {
        "ru": "🔄 Перейти в автомойку",
        "uz": "🔄 Avtomoykaga o'tish"
    },
    "saas_menu_invite": {
        "ru": "🔗 Безопасная ссылка",
        "uz": "🔗 Xavfsiz havola"
    },

    "logged_out": {
        "ru": "🚪 <b>Вы вышли из аккаунта</b>\n\nДля повторного входа нажмите /start",
        "uz": "🚪 <b>Siz akkauntdan chiqdingiz</b>\n\nQayta kirish uchun /start bosing"
    },

    # ── Access Denied
    "access_denied": {
        "ru": "🚫 <b>Доступ запрещен</b>\n\nУ вас нет прав для выполнения этого действия.",
        "uz": "🚫 <b>Ruxsat yo'q</b>\n\nSizda bu amalni bajarish huquqi yo'q."
    },

    # ── Buttons Common
    "btn_back": {
        "ru": "🔙 Назад",
        "uz": "🔙 Orqaga"
    },
    "btn_main_menu": {
        "ru": "⬅️ Главное меню",
        "uz": "⬅️ Asosiy menyu"
    },
    "btn_cancel": {
        "ru": "❌ Отмена",
        "uz": "❌ Bekor qilish"
    },
    "btn_undo_attendance": {
        "ru": "↩️ Отменить последнюю отметку",
        "uz": "↩️ Oxirgi belgini bekor qilish"
    },
    "attendance_undo_success": {
        "ru": "↩️ Последняя отметка отменена: {name}",
        "uz": "↩️ Oxirgi belgi bekor qilindi: {name}"
    },
    "attendance_undo_empty": {
        "ru": "Отменять нечего.",
        "uz": "Bekor qilinadigan belgi yo'q."
    },
    "btn_skip": {
        "ru": "Пропустить ⏭",
        "uz": "O'tkazib yuborish ⏭"
    },
    "btn_add": {
        "ru": "➕ Добавить",
        "uz": "➕ Qo'shish"
    },

    # ── Shifts
    "shift_closed": {
        "ru": "🔴 <b>СМЕНА ЗАКРЫТА</b>\n\n<b>Для создания заказов необходимо открыть смену.</b>",
        "uz": "🔴 <b>SMENA YOPIQ</b>\n\n<b>Buyurtma yaratish uchun smenani oching.</b>"
    },
    "shift_open": {
        "ru": "🟢 <b>СМЕНА ОТКРЫТА</b>\n\n📅 <b>Открыта:</b> <code>{opened_at}</code>\n\n💵 <b>Наличные:</b> <code>{cash}</code>\n💳 <b>Карта:</b> <code>{card}</code>\n📲 <b>Перевод:</b> <code>{transfer}</code>\n\n💰 <b>ИТОГО:</b> <code>{total}</code>",
        "uz": "🟢 <b>SMENA OCHIQ</b>\n\n📅 <b>Ochilgan:</b> <code>{opened_at}</code>\n\n💵 <b>Naqd:</b> <code>{cash}</code>\n💳 <b>Karta:</b> <code>{card}</code>\n📲 <b>O'tkazma:</b> <code>{transfer}</code>\n\n💰 <b>JAMI:</b> <code>{total}</code>"
    },
    "btn_shift_open": {
        "ru": "🟢 Открыть смену",
        "uz": "🟢 Smenani ochish"
    },
    "btn_shift_close": {
        "ru": "🔴 Закрыть смену",
        "uz": "🔴 Smenani yopish"
    },
    "shift_opened_success": {
        "ru": "✅ Смена успешно открыта!",
        "uz": "✅ Smena muvaffaqiyatli ochildi!"
    },
    "shift_closed_success": {
        "ru": "🔴 Смена успешно закрыта!",
        "uz": "🔴 Smena muvaffaqiyatli yopildi!"
    },
    "shift_already_open": {
        "ru": "⚠️ Смена уже открыта.",
        "uz": "⚠️ Smena allaqachon ochiq."
    },
    "shift_already_closed": {
        "ru": "⚠️ Смена уже закрыта.",
        "uz": "⚠️ Smena allaqachon yopiq."
    },
    "alert_shift_open": {
        "ru": "🟢 Смена открыта!",
        "uz": "🟢 Smena ochildi!"
    },
    "alert_shift_close": {
        "ru": "🔴 Смена успешно закрыта!",
        "uz": "🔴 Smena muvaffaqiyatli yopildi!"
    },

    # ── Orders View & Completion
    "order_created_and_started": {
        "ru": "✅ <b>Заказ #{order_id} создан и запущен!</b>\n\n👤 Сотрудник: {emp_name}\n💰 Сумма: {total}\n\n<b>Заказ автоматически переведен в статус 'В работе'</b>",
        "uz": "✅ <b>#{order_id}-buyurtma yaratildi va ishga tushdi!</b>\n\n👤 Xodim: {emp_name}\n💰 Summa: {total}\n\n<b>Buyurtma avtomatik tarzda 'Ish jarayonida' statusiga o'tkazildi</b>"
    },
    "order_in_progress_card": {
        "ru": "🔄 <b>ЗАКАЗ #{id} - В РАБОТЕ</b>\n\n🚗 Тип авто: {vtype}\n🔢 Номер: {car}\n💳 Оплата: {ptype}\n💰 Сумма: {total}\n\n<b>Услуги:</b>\n{srvs}",
        "uz": "🔄 <b>BUYURTMA #{id} - ISH JARAYONIDA</b>\n\n🚗 Avto turi: {vtype}\n🔢 Raqam: {car}\n💳 To'lov: {ptype}\n💰 Summa: {total}\n\n<b>Xizmatlar:</b>\n{srvs}"
    },
    "no_active_orders": {
        "ru": "📋 <b>Нет активных заказов</b>\n\nВсе заказы выполнены! Создайте новый через меню '📝 Создать заказ'.",
        "uz": "📋 <b>Faol buyurtmalar yo'q</b>\n\nBarcha buyurtmalar bajarildi! Yangi buyurtma yaratish uchun '📝 Buyurtma yaratish' menyusidan foydalaning."
    },
    "ask_completion_photo": {
        "ru": "📸 <b>Прикрепите фото готового автомобиля</b>\n\nОтправьте фото чистого автомобиля для завершения заказа.\n\n<b>Или напишите 'пропустить' чтобы завершить без фото.</b>",
        "uz": "📸 <b>Tayyor avtomobil rasmini yuboring</b>\n\nBuyurtmani yakunlash uchun toza avtomobil rasmini yuboring.\n\n<b>Yoki 'o'tkazib yuborish' deb yozing, rasmsiz yakunlash uchun.</b>"
    },
    "btn_skip_photo": {
        "ru": "⏭ Пропустить",
        "uz": "⏭ O'tkazib yuborish"
    },
    "order_completed_with_photo": {
        "ru": "✅ <b>Заказ #{order_id} завершен!</b>\n\n💰 Сумма: {total}\n\n📸 Фото готового авто прикреплено.",
        "uz": "✅ <b>#{order_id}-buyurtma yakunlandi!</b>\n\n💰 Summa: {total}\n\n📸 Tayyor avto rasmi biriktirildi."
    },
    "order_completed_no_photo": {
        "ru": "✅ <b>Заказ #{order_id} завершен!</b>\n\n💰 Сумма: {total}\n\n<b>Без фото</b>",
        "uz": "✅ <b>#{order_id}-buyurtma yakunlandi!</b>\n\n💰 Summa: {total}\n\n<b>Rasmsiz</b>"
    },
    "btn_back_to_orders": {
        "ru": "📋 К заказам",
        "uz": "📋 Buyurtmalarga"
    },
    "what_next": {
        "ru": "Что дальше?",
        "uz": "Nima keyin?"
    },
    "btn_next_order": {
        "ru": "⏭ Следующий заказ",
        "uz": "⏭ Keyingi buyurtma"
    },
    "no_more_orders": {
        "ru": "📋 В этой категории больше нет заказов",
        "uz": "📋 Bu kategoriyada boshqa buyurtmalar yo'q"
    },
    "error_order_not_found": {
        "ru": "❌ Заказ не найден или уже завершен.",
        "uz": "❌ Buyurtma topilmadi yoki allaqachon yakunlangan."
    },
    "error_system": {
        "ru": "❌ Ошибка системы. Попробуйте еще раз.",
        "uz": "❌ Tizim xatosi. Qaytadan urinib ko'ring."
    },

    # ── Order Creation
    "error_shift_closed": {
        "ru": "🔴 <b>Невозможно создать заказ</b>\n\nСмена закрыта. Откройте смену через меню «💵 Касса (Смена)».",
        "uz": "🔴 <b>Buyurtma yaratib bo'lmaydi</b>\n\nSmena yopiq. «💵 Kassa (Smena)» menyusi orqali smenani oching."
    },
    "ask_vtype": {
        "ru": "🚗 Выберите <b>ТИП АВТО</b> клиента:",
        "uz": "🚗 Mijozning <b>AVTO TURINI</b> tanlang:"
    },
    "ask_ptype": {
        "ru": "💳 Выберите <b>ТИП ОПЛАТЫ</b>:",
        "uz": "💳 <b>TO'LOV TURINI</b> tanlang:"
    },
    "ask_services": {
        "ru": "🧽 <b>Выберите УСЛУГИ</b>:",
        "uz": "🧽 <b>XIZMATLARNI tanlang</b>:"
    },
    "btn_next": {
        "ru": "➡ Далее",
        "uz": "➡ Keyingi"
    },
    "ask_client_name": {
        "ru": "✍️ Введите <b>Имя клиента</b> (или нажмите Пропустить):",
        "uz": "✍️ <b>Mijoz ismini</b> kiriting (yoki O'tkazib yuborish):"
    },
    "ask_car_number": {
        "ru": "✍️ Введите <b>Номер авто</b>\n📸 Или отправьте <b>фото номера</b>\n⏭ Или нажмите Пропустить:",
        "uz": "✍️ <b>Avto raqamini</b> kiriting\n📸 Yoki <b>raqam fotosini</b> yuboring\n⏭ Yoki O'tkazib yuborish:"
    },
    "ask_employee": {
        "ru": "👷 <b>Кому назначить заказ?</b>\n<b>🔴 - В работе заказа(ов)</b>",
        "uz": "👷 <b>Buyurtmani kimga biriktiramiz?</b>\n<b>🔴 - Bajarilayotgan buyurtmalar</b>"
    },
    "order_created": {
        "ru": "✅ <b>Заказ #{order_id} создан!</b>\n💰 Сумма: {total}\n\n<b>Заказ взят в работу.</b>",
        "uz": "✅ <b>#{order_id}-buyurtma yaratildi!</b>\n💰 Summa: {total}\n\n<b>Buyurtma ish jarayoniga olindi.</b>"
    },
    "create_order_menu": {
        "ru": "📝 <b>СОЗДАТЬ ЗАКАЗ</b>\n\n<b>Услуги:</b>\n{services}\n\n<b>Сотрудники:</b>\n{employees}\n\n<b>Формат:</b>\n{formats}",
        "uz": "📝 <b>BUYURTMA YARATISH</b>\n\n<b>Xizmatlar:</b>\n{services}\n\n<b>Xodimlar:</b>\n{employees}\n\n<b>Format:</b>\n{formats}"
    },
    "order_formats": {
        "ru": "сотрудник услуга1 услуга2 тип_оплаты\nПример: 1 2 3 1",
        "uz": "xodim xizmat1 xizmat2 to'lov_turi\nMisol: 1 2 3 1"
    },
    "active_orders": {
        "ru": "📋 <b>АКТИВНЫЕ ЗАКАЗЫ</b>\n\n",
        "uz": "📋 <b>FAOL BUYURTMALAR</b>\n\n"
    },
    "complete_hint": {
        "ru": "Для завершения отправьте: #ID",
        "uz": "Yakunlash uchun yuboring: #ID"
    },
    "order_completed": {
        "ru": "✅ Заказ #{id} завершен!",
        "uz": "✅ #{id}-buyurtma yakunlandi!"
    },

    # ── Managing Services
    "services_list": {
        "ru": "💰 <b>УСЛУГИ И ЦЕНЫ</b>\n\n{list}",
        "uz": "💰 <b>XIZMATLAR VA NARXLAR</b>\n\n{list}"
    },
    "services_empty": {
        "ru": "<b>Список пуст.</b>",
        "uz": "<b>Ro'yxat bo'sh.</b>"
    },
    "btn_add_service": {
        "ru": "➕ Добавить услугу",
        "uz": "➕ Xizmat qo'shish"
    },
    "del_service": {
        "ru": "Услуга удалена (скрыта).",
        "uz": "Xizmat o'chirildi (yashirildi)."
    },
    "service_delete_confirm": {
        "ru": "Удалить услугу <b>{name}</b>?\n\n⚠️ Это действие нельзя отменить.",
        "uz": "<b>{name}</b> xizmatini o'chirish?\n\n⚠️ Bu amalni qaytarib bo'lmaydi."
    },
    "ask_service_name": {
        "ru": "✍️ Введите название услуги (напр. 'Комплекс'):",
        "uz": "✍️ Xizmat nomini kiriting (masalan, 'Kompleks'):"
    },
    "ask_price_sedan": {
        "ru": "🪙 Введите цену для <b>Седанов</b> (число):",
        "uz": "🪙 <b>Sedanlar</b> uchun narxni kiriting (raqamda):"
    },
    "ask_price_suv": {
        "ru": "🪙 Введите цену для <b>Внедорожников (SUV)</b>:",
        "uz": "🪙 <b>Yo'ltanlamaslar (SUV)</b> uchun narxni kiriting:"
    },
    "ask_price_minivan": {
        "ru": "🪙 Введите цену для <b>Минивэнов</b>:",
        "uz": "🪙 <b>Minivenlar</b> uchun narxni kiriting:"
    },
    "error_nan": {
        "ru": "❌ Введите только число! Можно использовать пробелы, например 50 000.",
        "uz": "❌ Faqat raqam kiriting! Bo'shliqlardan foydalanish mumkin, masalan 50 000."
    },
    "service_added": {
        "ru": "✅ Услуга <b>{name}</b> успешно добавлена!",
        "uz": "✅ <b>{name}</b> xizmati muvaffaqiyatli qo'shildi!"
    },
    "service_cmds": {
        "ru": "\nКоманды:\n+ус Название — добавить\n-ус ID — удалить",
        "uz": "\nBuyruqlar:\n+ус Nomi — qo'shish\n-ус ID — o'chirish"
    },

    # ── Employees Management
    "employees_empty": {
        "ru": "👥 Нет активных сотрудников.",
        "uz": "👥 Faol xodimlar mavjud emas."
    },
    "employees_list": {
        "ru": "👥 <b>Список сотрудников:</b>\n\n{list}",
        "uz": "👥 <b>Xodimlar ro'yxati:</b>\n\n{list}"
    },
    "emp_info": {
        "ru": "👤 <b>{name}</b>\n┣ 📊 Выполнено: {orders}\n┣ 💰 Выручка: {revenue} sum\n┣ ⏱ Ср. время: {dur} мин.\n┗ 🏎 Статус: {status}\n\n",
        "uz": "👤 <b>{name}</b>\n┣ 📊 Bajarildi: {orders}\n┣ 💰 Tushum: {revenue} sum\n┣ ⏱ O'rtacha vaqt: {dur} daq.\n┗ 🏎 Holat: {status}\n\n"
    },
    "emp_free": {
        "ru": "🟢 Свободен",
        "uz": "🟢 Bo'sh"
    },
    "emp_busy": {
        "ru": "🔴 В работе: {cnt}",
        "uz": "🔴 Ishda: {cnt}"
    },
    "emp_add_error": {
        "ru": "❌ Ошибка добавления сотрудника. Попробуйте еще раз.",
        "uz": "❌ Xodim qo'shishda xatolik. Yana urinib ko'ring."
    },
    "ask_emp_name": {
        "ru": "✍️ Введите Имя сотрудника (будет видно клиентам и в отчетах):",
        "uz": "✍️ Xodimning ismini kiriting (mijozlarga va hisobotlarda ko'rinadi):"
    },
    "emp_exists": {
        "ru": "❌ Сотрудник с ID {id} уже существует.",
        "uz": "❌ {id} ID-li xodim allaqachon mavjud."
    },
    "emp_deleted": {
        "ru": "✅ Сотрудник удален (деактивирован).",
        "uz": "✅ Xodim o'chirildi (faolsizlantirildi)."
    },
    "emp_delete_confirm": {
        "ru": "Удалить сотрудника <b>{name}</b>?\n\n⚠️ Это действие нельзя отменить.",
        "uz": "<b>{name}</b> xodimini o'chirish?\n\n⚠️ Bu amalni qaytarib bo'lmaydi."
    },
    "emp_cmds": {
        "ru": "\nКоманды:\n+ Имя — добавить\n-ID — удалить",
        "uz": "\nBuyruqlar:\n+ Ism — qo'shish\n-ID — o'chirish"
    },
    "menu_emp_list": {
        "ru": "📋 Список",
        "uz": "📋 Ro'yxat"
    },
    "menu_emp_add": {
        "ru": "➕ Добавить",
        "uz": "➕ Qo'shish"
    },
    "menu_emp_rename": {
        "ru": "✏️ Изменить имя",
        "uz": "✏️ Ism o'zgartirish"
    },
    "menu_emp_delete": {
        "ru": "🗑 Удалить",
        "uz": "🗑 O'chirish"
    },
    "menu_emp_back": {
        "ru": "⬅️ Назад",
        "uz": "⬅️ Orqaga"
    },
    "emp_submenu_title": {
        "ru": "👥 <b>УПРАВЛЕНИЕ СОТРУДНИКАМИ</b>\n\nВыберите действие:",
        "uz": "👥 <b>XODIMLAR BOSHQARUVI</b>\n\nAmalni tanlang:"
    },

    # ── Buttons Common
    "btn_yes": {
        "ru": "✅ Да",
        "uz": "✅ Ha"
    },
    "btn_no": {
        "ru": "❌ Нет",
        "uz": "❌ Yo'q"
    },
    "emp_confirm_add": {
        "ru": "👤 <b>Добавить сотрудника?</b>\n\nИмя: <b>{name}</b>\n\nПодтвердите:",
        "uz": "👤 <b>Xodim qo'shish?</b>\n\nIsm: <b>{name}</b>\n\nTasdiqlang:"
    },
    "emp_added": {
        "ru": "✅ Сотрудник <b>{name}</b> добавлен!",
        "uz": "✅ <b>{name}</b> muvaffaqiyatli qo'shildi!"
    },
    "emp_add_cancelled": {
        "ru": "❌ Добавление отменено.",
        "uz": "❌ Qo'shish bekor qilindi."
    },
    "invalid_choice": {
        "ru": "❌ Неверный выбор. Попробуйте еще раз.",
        "uz": "❌ Noto'g'ri tanlov. Qayta urinib ko'ring."
    },
    "ask_emp_select_rename": {
        "ru": "✏️ Выберите сотрудника для переименования:",
        "uz": "✏️ Ism o'zgartirish uchun xodimni tanlang:"
    },
    "ask_emp_select_delete": {
        "ru": "🗑 Выберите сотрудника для удаления:",
        "uz": "🗑 O'chirish uchun xodimni tanlang:"
    },
    "ask_emp_new_name": {
        "ru": "✍️ Текущее имя: <b>{current}</b>\n\nВведите новое имя:",
        "uz": "✍️ Joriy ism: <b>{current}</b>\n\nYangi ism kiriting:"
    },
    "emp_renamed": {
        "ru": "✅ Имя сотрудника изменено на <b>{name}</b>!",
        "uz": "✅ Xodim ismi <b>{name}</b> ga o'zgartirildi!"
    },
    "emp_not_found": {
        "ru": "❌ Сотрудник не найден.",
        "uz": "❌ Xodim topilmadi."
    },

    # ── Notification alerts
    "notify_new_order": {
        "ru": "🚨 <b>Новый заказ назначен вам!</b>\n\n<b>ID:</b> <code>{id}</code>\n<b>Тип авто:</b> {vtype}\n<b>Сумма:</b> {total} sum\n\n📝 <b>Перейдите в меню 'Мои заказы', чтобы взять в работу.</b>",
        "uz": "🚨 <b>Sizga yangi buyurtma tayinlandi!</b>\n\n<b>ID:</b> <code>{id}</code>\n<b>Avto turi:</b> {vtype}\n<b>Summa:</b> {total} sum\n\n📝 <b>Ishni boshlash uchun 'Kutilayotganlar' menyusiga o'ting.</b>"
    },
    "notify_order_completed": {
        "ru": "✅ <b>Заказ #{id} завершен!</b>\n\n<b>Сотрудник:</b> {emp}\n<b>Сумма:</b> {total} sum\n<b>Начат:</b> {started}\n<b>Завершен:</b> {completed}",
        "uz": "✅ <b>#{id}-buyurtma bajarildi!</b>\n\n<b>Xodim:</b> {emp}\n<b>Summa:</b> {total} sum\n<b>Boshlandi:</b> {started}\n<b>Yakunlandi:</b> {completed}"
    },

    # ── Employee Orders Flow
    "ord_no_orders": {
        "ru": "📋 {title}: Нет заказов.",
        "uz": "📋 {title}: Buyurtmalar yo'q."
    },
    "ord_title_pending": {
        "ru": "ОЖИДАЮТ ВЫПОЛНЕНИЯ",
        "uz": "KUTILAYOTGAN BUYURTMALAR"
    },
    "ord_title_progress": {
        "ru": "В РАБОТЕ",
        "uz": "BAJARILAYOTGANLAR"
    },
    "ord_card_summary": {
        "ru": "🎯 <b>РАБОЧИЙ ЗАКАЗ #{id}</b>\n\n<b>Статус:</b> {status}\n<b>Авто:</b> {vtype} (Номер: {car})\n<b>Оплата:</b> {ptype}\n<b>Сумма:</b> {total}\n\n<b>Услуги:</b>\n{srvs}",
        "uz": "🎯 <b>ISHDAGI BUYURTMA #{id}</b>\n\n<b>Holati:</b> {status}\n<b>Avto:</b> {vtype} (Raqam: {car})\n<b>To'lov:</b> {ptype}\n<b>Summa:</b> {total}\n\n<b>Xizmatlar:</b>\n{srvs}"
    },
    "btn_take_job": {
        "ru": "▶ Взять в работу",
        "uz": "▶ Ishni boshlash"
    },
    "btn_finish_job": {
        "ru": "✅ Завершить",
        "uz": "✅ Tugatish"
    },
    "completed_summary": {
        "ru": "✅ <b>Завершенные заказы</b>\n\nВы успешно выполнили {count} заказов.",
        "uz": "✅ <b>Bajarilgan buyurtmalar</b>\n\nSiz jami {count} ta buyurtma muvaffaqiyatli yakunladingiz."
    },
    "alert_taken": {
        "ru": "⚙️ Заказ взят в работу!",
        "uz": "⚙️ Buyurtma ish jarayoniga olindi!"
    },
    "alert_completed": {
        "ru": "✅ Заказ успешно завершен!",
        "uz": "✅ Buyurtma muvaffaqiyatli yakunlandi!"
    },

    # ── Report Generation
    "report_loading": {
        "ru": "⏳ Создаю отчет... Это может занять пару секунд.",
        "uz": "⏳ Hisobot yaratilmoqda... Bu bir necha soniya vaqt olishi mumkin."
    },
    "report_caption": {
        "ru": "📊 Полный отчет по сменам, заказам и сотрудникам.",
        "uz": "📊 Smenalar, buyurtmalar va xodimlar bo'yicha to'liq hisobot."
    },
    "report_error": {
        "ru": "❌ Ошибка генерации: {err}",
        "uz": "❌ Yaratishda xatolik: {err}"
    },

    # ── Manager Management (HEAD only)
    "managers_empty": {
        "ru": "<b>Нет менеджеров.</b>",
        "uz": "<b>Menejerlar yo'q.</b>"
    },
    "managers_list": {
        "ru": "👔 <b>МЕНЕДЖЕРЫ</b>\n\n<b>Выберите действие ниже. Для выбора менеджера вводите номер или имя.</b>",
        "uz": "👔 <b>MENEJERLAR</b>\n\n<b>Quyidagi amalni tanlang. Menejerni tanlash uchun raqam yoki ism kiriting.</b>"
    },
    "btn_add_manager": {
        "ru": "➕ Добавить менеджера",
        "uz": "➕ Menejer qo'shish"
    },
    "select_manager_for_rename": {
        "ru": "✏️ Введите номер или имя менеджера, которому нужно изменить имя:",
        "uz": "✏️ Ism o'zgartiradigan menejer raqami yoki ismini kiriting:"
    },
    "select_manager_for_password": {
        "ru": "🔑 Введите номер или имя менеджера, которому нужно сменить пароль:",
        "uz": "🔑 Parolni o'zgartiradigan menejer raqami yoki ismini kiriting:"
    },
    "select_manager_for_delete": {
        "ru": "❌ Введите номер или имя менеджера, которого нужно удалить:",
        "uz": "❌ O'chiriladigan menejer raqami yoki ismini kiriting:"
    },
    "manager_exists": {
        "ru": "❌ Менеджер с таким именем уже существует.",
        "uz": "❌ Bunday ismli menejer allaqachon mavjud."
    },
    "manager_not_found": {
        "ru": "❌ Менеджер не найден. Введите номер или имя из списка.",
        "uz": "❌ Menejer topilmadi. Ro'yxatdan raqam yoki ism kiriting."
    },
    "manager_action_cancelled": {
        "ru": "❌ Действие отменено.",
        "uz": "❌ Amal bekor qilindi."
    },
    "expenses_menu_title": {
        "ru": "💸 <b>Расходы</b>\n\nВыберите действие:",
        "uz": "💸 <b>Xarajatlar</b>\n\nAmalni tanlang:"
    },
    "expenses_add": {
        "ru": "➕ Добавить расход",
        "uz": "➕ Xarajat qo'shish"
    },
    "expenses_list": {
        "ru": "📋 Список расходов",
        "uz": "📋 Xarajatlar ro'yxati"
    },
    "expenses_list_title": {
        "ru": "📋 <b>Список расходов</b>",
        "uz": "📋 <b>Xarajatlar ro'yxati</b>"
    },
    "expenses_empty": {
        "ru": "Расходов пока нет.",
        "uz": "Hozircha xarajatlar yo'q."
    },
    "ask_exp_description": {
        "ru": "📝 Опишите, что случилось или на что потратили деньги:",
        "uz": "📝 Nima bo'lganini yoki pul nimaga sarflanganini yozing:"
    },
    "ask_exp_amount": {
        "ru": "💰 Введите сумму расхода:",
        "uz": "💰 Xarajat summasini kiriting:"
    },
    "invalid_amount": {
        "ru": "❌ Введите сумму числом. Например: 207000",
        "uz": "❌ Summani raqam bilan kiriting. Masalan: 207000"
    },
    "expense_created": {
        "ru": "✅ Расход сохранён.",
        "uz": "✅ Xarajat saqlandi."
    },
    "created_by": {
        "ru": "Создал",
        "uz": "Yaratdi"
    },
    "att_action_in": {
        "ru": "✅ Пришёл",
        "uz": "✅ Keldi"
    },
    "att_action_out": {
        "ru": "🚪 Ушёл",
        "uz": "🚪 Ketdi"
    },
    "att_action_absent": {
        "ru": "❌ Не пришёл",
        "uz": "❌ Kelmadi"
    },
    "att_action_edit": {
        "ru": "✏️ Править отметку",
        "uz": "✏️ Belgini o'zgartirish"
    },
    "attendance_edit_employee": {
        "ru": "✏️ Выберите сотрудника для правки:",
        "uz": "✏️ O'zgartirish uchun xodimni tanlang:"
    },
    "attendance_edit_current": {
        "ru": "👤 <b>{name}</b>\nТекущий статус: {status}\n\nВыберите новый статус:",
        "uz": "👤 <b>{name}</b>\nJoriy holat: {status}\n\nYangi holatni tanlang:"
    },
    "attendance_edit_done": {
        "ru": "✅ Статус {name} изменён на: {status}",
        "uz": "✅ {name} holati o'zgartirildi: {status}"
    },
    "attendance_shift_required": {
        "ru": "🔴 Сначала откройте смену. Посещаемость ведётся отдельно для каждой смены.",
        "uz": "🔴 Avval smenani oching. Davomat har bir smena uchun alohida yuritiladi."
    },
    "attendance_shift_title": {
        "ru": "📊 <b>Посещаемость смены #{shift_id}</b>",
        "uz": "📊 <b>#{shift_id}-smena davomati</b>"
    },
    "attendance_shift_stats": {
        "ru": "✅ На работе: {present} | 🏁 Ушли: {left} | ❌ Не пришли: {absent} | ⚪ Не отмечены: {unknown}",
        "uz": "✅ Ishda: {present} | 🏁 Ketdi: {left} | ❌ Kelmadi: {absent} | ⚪ Belgilanmagan: {unknown}"
    },
    "attendance_select_in": {
        "ru": "Кто пришёл на работу?",
        "uz": "Kim ishga keldi?"
    },
    "attendance_select_out": {
        "ru": "Кто ушёл с работы?",
        "uz": "Kim ishdan ketdi?"
    },
    "attendance_select_absent": {
        "ru": "Кто не пришёл?",
        "uz": "Kim kelmadi?"
    },
    "attendance_marked": {
        "ru": "✅ Отметка сохранена: {name}",
        "uz": "✅ Belgi saqlandi: {name}"
    },
    "attendance_not_at_work": {
        "ru": "❌ {name} не на работе (отсутствует или уже ушёл)",
        "uz": "❌ {name} ishda emas (kelmagan yoki ketgan)"
    },
    "attendance_no_eligible_employees": {
        "ru": "❌ Нет сотрудников на работе. Сначала отметьте посещаемость.",
        "uz": "❌ Ishda xodimlar yo'q. Avval davomatni belgilang."
    },
    "attendance_undo_done": {
        "ru": "↩️ Последняя отметка отменена.",
        "uz": "↩️ Oxirgi belgi bekor qilindi."
    },
    "att_status_unknown": {
        "ru": "⚪ не отмечен",
        "uz": "⚪ belgilanmagan"
    },
    "att_status_absent": {
        "ru": "❌ не пришёл",
        "uz": "❌ kelmadi"
    },
    "att_status_present": {
        "ru": "✅ пришёл в {time}",
        "uz": "✅ {time} da keldi"
    },
    "att_status_left": {
        "ru": "🏁 ушёл в {time}",
        "uz": "🏁 {time} da ketdi"
    },
    "manager_delete_confirm": {
        "ru": "Удалить менеджера <b>{username}</b>? Это действие нельзя отменить.",
        "uz": "<b>{username}</b> menejeri o'chirilsinmi? Bu amalni qaytarib bo'lmaydi."
    },
    "btn_confirm_delete": {
        "ru": "✅ Да, удалить",
        "uz": "✅ Ha, o'chirish"
    },
    "mgr_rename": {
        "ru": "✏️ Переименовать",
        "uz": "✏️ Nomini o'zgartirish"
    },
    "mgr_change_password": {
        "ru": "🔑 Сменить пароль",
        "uz": "🔑 Parolni o'zgartirish"
    },
    "mgr_delete": {
        "ru": "❌ Удалить",
        "uz": "❌ O'chirish"
    },
    "ask_manager_username": {
        "ru": "➕ Введите имя нового менеджера:",
        "uz": "➕ Yangi menejer ismini kiriting:"
    },
    "ask_manager_password": {
        "ru": "🔑 Введите пароль для менеджера:",
        "uz": "🔑 Menejer parolini kiriting:"
    },
    "ask_new_name": {
        "ru": "✍️ Введите новое имя:",
        "uz": "✍️ Yangi nom kiriting:"
    },
    "ask_new_password": {
        "ru": "🔑 Введите новый пароль:",
        "uz": "🔑 Yangi parol kiriting:"
    },
    "invalid_username": {
        "ru": "❌ Имя должно быть от 2 до 64 символов.",
        "uz": "❌ Ism 2 dan 64 gacha belgidan iborat bo'lishi kerak."
    },
    "select_manager_account": {
        "ru": "👔 <b>ВЫБЕРИТЕ СВОЁ ИМЯ</b>\n\n<b>Нажмите на своё имя:</b>",
        "uz": "👔 <b>ISMINGIZNI TANLANG</b>\n\n<b>O'z ismingizni bosing:</b>"
    },
    "no_managers_for_login": {
        "ru": "❌ Пока нет добавленных менеджеров. Обратитесь к главе.",
        "uz": "❌ Hali menejerlar qo'shilmagan. Rahbarga murojaat qiling."
    },
    "invalid_name": {
        "ru": "❌ Имя не может быть пустым",
        "uz": "❌ Nom bo'sh bo'lishi mumkin emas"
    },
    "password_too_short": {
        "ru": "❌ Пароль должен быть минимум 4 символа",
        "uz": "❌ Parol kamida 4 ta belgidan iborat bo'lishi kerak"
    },

    "manager_details": {
        "ru": "👔 <b>Управление менеджером</b>\n\nИмя: <code>{username}</code>",
        "uz": "👔 <b>Menejer boshqaruvi</b>\n\nIsm: <code>{username}</code>"
    },
    "manager_added": {
        "ru": "✅ Менеджер <b>{username}</b> успешно добавлен!",
        "uz": "✅ <b>{username}</b> menejeri muvaffaqiyatli qo'shildi!"
    },
    "manager_renamed": {
        "ru": "✅ Имя менеджера <b>{username}</b> изменено на <b>{new_name}</b>!",
        "uz": "✅ <b>{username}</b> menejeri nomi <b>{new_name}</b> ga o'zgartirildi!"
    },
    "password_changed": {
        "ru": "✅ Пароль менеджера <b>{username}</b> успешно изменен!",
        "uz": "✅ <b>{username}</b> menejeri paroli muvaffaqiyatli o'zgartirildi!"
    },
    "manager_invite_link_title": {
        "ru": "🔗 Ссылка для менеджера (на 5 часов):",
        "uz": "🔗 Menejer uchun havola (5 soatga):"
    },
    "manager_invite_link_hint": {
        "ru": "Отправьте эту ссылку менеджеру в Telegram.\nОн нажмёт на неё → выберет роль «Менеджер» → войдёт под своим именем и паролем.",
        "uz": "Bu havolani menejerga Telegram orqali yuboring.\nU havolani bosadi → «Menejer» rolini tanlaydi → o'z ismi va paroli bilan kiradi."
    },
    "manager_deleted": {
        "ru": "✅ Менеджер {username} удален",
        "uz": "✅ {username} menejeri o'chirildi"
    },
    "btn_try_again": {
        "ru": "🔄 Попробовать еще",
        "uz": "🔄 Yana urinish"
    },
    "login_cancelled": {
        "ru": "❌ Вход отменен. Выберите роль:",
        "uz": "❌ Kirish bekor qilindi. Rolni tanlang:"
    },

    # ── Attendance / Посещаемость
    "attendance_title": {
        "ru": "Посещаемость сотрудников",
        "uz": "Xodimlar davomati"
    },
    "attendance_summary": {
        "ru": "Всего: {total} | Пришло: {checked_in} | Ушло: {checked_out} | Не пришло: {not_arrived}",
        "uz": "Jami: {total} | Keldi: {checked_in} | Ketdi: {checked_out} | Kelmadi: {not_arrived}"
    },
    "attendance_stats": {
        "ru": "Присутствовало: {present} | Отсутствовало: {absent} | Приход: {checked_in} | Уход: {checked_out}",
        "uz": "Hozir: {present} | Kelmagan: {absent} | Keldi: {checked_in} | Ketdi: {checked_out}"
    },
    "attendance_history": {
        "ru": "История посещаемости",
        "uz": "Davomat tarixi"
    },
    "employee_list": {
        "ru": "Список сотрудников",
        "uz": "Xodimlar ro'yxati"
    },
    "recent_records": {
        "ru": "Последние записи",
        "uz": "So'nggi yozuvlar"
    },
    "no_records": {
        "ru": "Нет записей за выбранный период",
        "uz": "Bu davr uchun yozuvlar yo'q"
    },
    "checked_in": {
        "ru": "Пришел",
        "uz": "Keldi"
    },
    "checked_out": {
        "ru": "Ушел",
        "uz": "Ketdi"
    },
    "not_arrived": {
        "ru": "Не пришел",
        "uz": "Kelmadi"
    },
    "btn_check_in": {
        "ru": "🟢 Отметить приход",
        "uz": "🟢 Kelishni belgilash"
    },
    "btn_check_out": {
        "ru": "✅ Отметить уход",
        "uz": "✅ Ketishni belgilash"
    },
    "btn_view_history": {
        "ru": "📈 История",
        "uz": "📈 Tarix"
    },
    "btn_mark_absent": {
        "ru": "❌ Отметить отсутствие",
        "uz": "❌ Kelmagan deb belgilash"
    },
    "select_employee_checkin": {
        "ru": "Выберите сотрудника для отметки прихода",
        "uz": "Kelishni belgilash uchun xodimni tanlang"
    },
    "select_employee_checkout": {
        "ru": "Выберите сотрудника для отметки ухода",
        "uz": "Ketishni belgilash uchun xodimni tanlang"
    },
    "select_employee_absent": {
        "ru": "Выберите сотрудника для отметки отсутствия",
        "uz": "Kelmagan deb belgilash uchun xodimni tanlang"
    },
    "all_checked_in": {
        "ru": "Все сотрудники уже отмечены",
        "uz": "Barcha xodimlar allaqachon belgilangan"
    },
    "all_processed": {
        "ru": "Все сотрудники уже обработаны",
        "uz": "Barcha xodimlar allaqachon qayta ishlangan"
    },
    "no_one_to_checkout": {
        "ru": "Нет сотрудников для отметки ухода",
        "uz": "Ketishni belgilash uchun xodimlar yo'q"
    },
    "checkin_success": {
        "ru": "✅ {name} отмечен как пришедший",
        "uz": "✅ {name} keldi deb belgilandi"
    },
    "checkout_success": {
        "ru": "✅ {name} отмечен как ушедший",
        "uz": "✅ {name} ketdi deb belgilandi"
    },
    "checkout_error": {
        "ru": "❌ Нельзя отметить уход без прихода",
        "uz": "❌ Kirmasdan ketishni belgilash mumkin emas"
    },
    "absent_marked": {
        "ru": "❌ {name} отмечен как отсутствующий",
        "uz": "❌ {name} kelmagan deb belgilandi"
    },
    "head_only": {
        "ru": "Только Глава может выполнять это действие",
        "uz": "Bu amalni faqat Rahbar bajarishi mumkin"
    },
    "employee_not_found": {
        "ru": "Сотрудник не найден",
        "uz": "Xodim topilmadi"
    },

    # ── Simplified Attendance
    "tap_to_mark": {
        "ru": "Нажмите для отметки",
        "uz": "Belgilash uchun bosing"
    },
    "btn_history_short": {
        "ru": "📈 История",
        "uz": "📈 Tarix"
    },

    # ── Vehicle & Payment Types
    "vtype_sedan": {
        "ru": "Седан",
        "uz": "Sedan"
    },
    "vtype_suv": {
        "ru": "Джип/SUV",
        "uz": "Jeep/SUV"
    },
    "vtype_minivan": {
        "ru": "Минивэн",
        "uz": "Miniven"
    },
    "ptype_cash": {
        "ru": "Наличные",
        "uz": "Naqd"
    },
    "ptype_card": {
        "ru": "Карта",
        "uz": "Karta"
    },
    "ptype_transfer": {
        "ru": "Перевод",
        "uz": "O'tkazma"
    },
    "btn_refresh": {
        "ru": "🔄 Обновить",
        "uz": "🔄 Yangilash"
    },
    "btn_delete": {
        "ru": "🗑️ Удалить",
        "uz": "🗑️ O'chirish"
    },
    "btn_add_employee": {
        "ru": "➕ Добавить сотрудника",
        "uz": "➕ Xodim qo'shish"
    },
    "report_today": {
        "ru": "📅 Сегодня",
        "uz": "📅 Bugun"
    },
    "report_yesterday": {
        "ru": "📅 Вчера",
        "uz": "📅 Kecha"
    },
    "report_week": {
        "ru": "📊 Неделя",
        "uz": "📊 Hafta"
    },
    "report_month": {
        "ru": "📈 Месяц",
        "uz": "📈 Oy"
    },
    "report_custom": {
        "ru": "📆 Свой период",
        "uz": "📆 Boshqa davr"
    },
    "ask_start_date": {
        "ru": "📅 Введите начальную дату (ДД.ММ.ГГГГ):",
        "uz": "📅 Boshlanish sanasini kiriting (KK.OO.YYYY):"
    },
    "ask_end_date": {
        "ru": "📅 Введите конечную дату (ДД.ММ.ГГГГ):",
        "uz": "📅 Tugash sanasini kiriting (KK.OO.YYYY):"
    },
    "invalid_date": {
        "ru": "❌ Неверный формат даты. Используйте ДД.ММ.ГГГГ",
        "uz": "❌ Noto'g'ri sana formati. KK.OO.YYYY formatidan foydalaning"
    },
    "report_generating": {
        "ru": "⏳ Создаю отчет... Это может занять несколько секунд.",
        "uz": "⏳ Hisobot yaratilmoqda... Bu bir necha soniya olishi mumkin."
    },
    "report_ready": {
        "ru": "✅ Отчет готов!",
        "uz": "✅ Hisobot tayyor!"
    },
    "no_data_for_period": {
        "ru": "📊 Нет данных за выбранный период",
        "uz": "📊 Tanlangan davr uchun ma'lumot yo'q"
    },
    "select_date_range": {
        "ru": "📊 Выберите период для отчета:",
        "uz": "📊 Hisobot uchun davr tanlang:"
    },
    "order_created_success": {
        "ru": "✅ <b>Заказ #{order_id} создан!</b>\n\n🚗 {vtype}\n👤 {emp_name}\n💰 {total}",
        "uz": "✅ <b>#{order_id}-buyurtma yaratildi!</b>\n\n🚗 {vtype}\n👤 {emp_name}\n💰 {total}"
    },
    "select_services_prompt": {
        "ru": "🧽 <b>Выберите услуги:</b>",
        "uz": "🧽 <b>Xizmatlarni tanlang:</b>"
    },
    "select_at_least_one_service": {
        "ru": "⚠️ Выберите хотя бы одну услугу",
        "uz": "⚠️ Kamida bitta xizmatni tanlang"
    },
    "active_orders_title": {
        "ru": "Активные заказы",
        "uz": "Faol buyurtmalar"
    },
    "tap_to_complete": {
        "ru": "👇 Нажмите на номер заказа для завершения",
        "uz": "👇 Tugatish uchun buyurtma raqamini bosing"
    },

    # ── Managing Services
    "services_list": {
        "ru": "💰 <b>УСЛУГИ И ЦЕНЫ</b>\n\n{list}",
        "uz": "💰 <b>XIZMATLAR VA NARXLAR</b>\n\n{list}"
    },
    "services_empty": {
        "ru": "<b>Список пуст.</b>",
        "uz": "<b>Ro'yxat bo'sh.</b>"
    },
    "btn_add_service": {
        "ru": "➕ Добавить услугу",
        "uz": "➕ Xizmat qo'shish"
    },
    "del_service": {
        "ru": "Услуга удалена (скрыта).",
        "uz": "Xizmat o'chirildi (yashirildi)."
    },
    "service_delete_confirm": {
        "ru": "Удалить услугу <b>{name}</b>?\n\n⚠️ Это действие нельзя отменить.",
        "uz": "<b>{name}</b> xizmatini o'chirish?\n\n⚠️ Bu amalni qaytarib bo'lmaydi."
    },
    "ask_service_name": {
        "ru": "✍️ Введите название услуги (напр. 'Комплекс'):",
        "uz": "✍️ Xizmat nomini kiriting (masalan, 'Kompleks'):"
    },
    "ask_price_sedan": {
        "ru": "🪙 Введите цену для <b>Седанов</b> (число):",
        "uz": "🪙 <b>Sedanlar</b> uchun narxni kiriting (raqamda):"
    },
    "ask_price_suv": {
        "ru": "🪙 Введите цену для <b>Внедорожников (SUV)</b>:",
        "uz": "🪙 <b>Yo'ltanlamaslar (SUV)</b> uchun narxni kiriting:"
    },
    "ask_price_minivan": {
        "ru": "🪙 Введите цену для <b>Минивэнов</b>:",
        "uz": "🪙 <b>Minivenlar</b> uchun narxni kiriting:"
    },
    "error_nan": {
        "ru": "❌ Введите только число! Можно использовать пробелы, например 50 000.",
        "uz": "❌ Faqat raqam kiriting! Bo'shliqlardan foydalanish mumkin, masalan 50 000."
    },
    "service_added": {
        "ru": "✅ Услуга <b>{name}</b> успешно добавлена!",
        "uz": "✅ <b>{name}</b> xizmati muvaffaqiyatli qo'shildi!"
    },
    "service_cmds": {
        "ru": "\nКоманды:\n+ус Название — добавить\n-ус ID — удалить",
        "uz": "\nBuyruqlar:\n+ус Nomi — qo'shish\n-ус ID — o'chirish"
    },

    # ── Employees Management
    "employees_empty": {
        "ru": "👥 Нет активных сотрудников.",
        "uz": "👥 Faol xodimlar mavjud emas."
    },
    "employees_list": {
        "ru": "👥 <b>Список сотрудников:</b>\n\n{list}",
        "uz": "👥 <b>Xodimlar ro'yxati:</b>\n\n{list}"
    },
    "emp_info": {
        "ru": "👤 <b>{name}</b>\n┣ 📊 Выполнено: {orders}\n┣ 💰 Выручка: {revenue} sum\n┣ ⏱ Ср. время: {dur} мин.\n┗ 🏎 Статус: {status}\n\n",
        "uz": "👤 <b>{name}</b>\n┣ 📊 Bajarildi: {orders}\n┣ 💰 Tushum: {revenue} sum\n┣ ⏱ O'rtacha vaqt: {dur} daq.\n┗ 🏎 Holat: {status}\n\n"
    },
    "emp_free": {
        "ru": "🟢 Свободен",
        "uz": "🟢 Bo'sh"
    },
    "emp_busy": {
        "ru": "🔴 В работе: {cnt}",
        "uz": "🔴 Ishda: {cnt}"
    },
    "emp_add_error": {
        "ru": "❌ Ошибка добавления сотрудника. Попробуйте еще раз.",
        "uz": "❌ Xodim qo'shishda xatolik. Yana urinib ko'ring."
    },
    "ask_emp_name": {
        "ru": "✍️ Введите Имя сотрудника (будет видно клиентам и в отчетах):",
        "uz": "✍️ Xodimning ismini kiriting (mijozlarga va hisobotlarda ko'rinadi):"
    },
    "emp_exists": {
        "ru": "❌ Сотрудник с ID {id} уже существует.",
        "uz": "❌ {id} ID-li xodim allaqachon mavjud."
    },
    "emp_deleted": {
        "ru": "✅ Сотрудник удален (деактивирован).",
        "uz": "✅ Xodim o'chirildi (faolsizlantirildi)."
    },
    "emp_delete_confirm": {
        "ru": "Удалить сотрудника <b>{name}</b>?\n\n⚠️ Это действие нельзя отменить.",
        "uz": "<b>{name}</b> xodimini o'chirish?\n\n⚠️ Bu amalni qaytarib bo'lmaydi."
    },
    "emp_cmds": {
        "ru": "\nКоманды:\n+ Имя — добавить\n-ID — удалить",
        "uz": "\nBuyruqlar:\n+ Ism — qo'shish\n-ID — o'chirish"
    },
    "menu_emp_list": {
        "ru": "📋 Список",
        "uz": "📋 Ro'yxat"
    },
    "menu_emp_add": {
        "ru": "➕ Добавить",
        "uz": "➕ Qo'shish"
    },
    "menu_emp_rename": {
        "ru": "✏️ Изменить имя",
        "uz": "✏️ Ism o'zgartirish"
    },
    "menu_emp_delete": {
        "ru": "🗑 Удалить",
        "uz": "🗑 O'chirish"
    },
    "menu_emp_back": {
        "ru": "⬅️ Назад",
        "uz": "⬅️ Orqaga"
    },
    "emp_submenu_title": {
        "ru": "👥 <b>УПРАВЛЕНИЕ СОТРУДНИКАМИ</b>\n\nВыберите действие:",
        "uz": "👥 <b>XODIMLAR BOSHQARUVI</b>\n\nAmalni tanlang:"
    },

    # ── Buttons Common
    "btn_yes": {
        "ru": "✅ Да",
        "uz": "✅ Ha"
    },
    "btn_no": {
        "ru": "❌ Нет",
        "uz": "❌ Yo'q"
    },
    "emp_confirm_add": {
        "ru": "👤 <b>Добавить сотрудника?</b>\n\nИмя: <b>{name}</b>\n\nПодтвердите:",
        "uz": "👤 <b>Xodim qo'shish?</b>\n\nIsm: <b>{name}</b>\n\nTasdiqlang:"
    },
    "emp_added": {
        "ru": "✅ Сотрудник <b>{name}</b> добавлен!",
        "uz": "✅ <b>{name}</b> muvaffaqiyatli qo'shildi!"
    },
    "emp_add_cancelled": {
        "ru": "❌ Добавление отменено.",
        "uz": "❌ Qo'shish bekor qilindi."
    },
    "invalid_choice": {
        "ru": "❌ Неверный выбор. Попробуйте еще раз.",
        "uz": "❌ Noto'g'ri tanlov. Qayta urinib ko'ring."
    },
    "ask_emp_select_rename": {
        "ru": "✏️ Выберите сотрудника для переименования:",
        "uz": "✏️ Ism o'zgartirish uchun xodimni tanlang:"
    },
    "ask_emp_select_delete": {
        "ru": "🗑 Выберите сотрудника для удаления:",
        "uz": "🗑 O'chirish uchun xodimni tanlang:"
    },
    "ask_emp_new_name": {
        "ru": "✍️ Текущее имя: <b>{current}</b>\n\nВведите новое имя:",
        "uz": "✍️ Joriy ism: <b>{current}</b>\n\nYangi ism kiriting:"
    },
    "emp_renamed": {
        "ru": "✅ Имя сотрудника изменено на <b>{name}</b>!",
        "uz": "✅ Xodim ismi <b>{name}</b> ga o'zgartirildi!"
    },
    "emp_not_found": {
        "ru": "❌ Сотрудник не найден.",
        "uz": "❌ Xodim topilmadi."
    },

    # ── Notification alerts
    "notify_new_order": {
        "ru": "🚨 <b>Новый заказ назначен вам!</b>\n\n<b>ID:</b> <code>{id}</code>\n<b>Тип авто:</b> {vtype}\n<b>Сумма:</b> {total} sum\n\n📝 <b>Перейдите в меню 'Мои заказы', чтобы взять в работу.</b>",
        "uz": "🚨 <b>Sizga yangi buyurtma tayinlandi!</b>\n\n<b>ID:</b> <code>{id}</code>\n<b>Avto turi:</b> {vtype}\n<b>Summa:</b> {total} sum\n\n📝 <b>Ishni boshlash uchun 'Kutilayotganlar' menyusiga o'ting.</b>"
    },
    "notify_order_completed": {
        "ru": "✅ <b>Заказ #{id} завершен!</b>\n\n<b>Сотрудник:</b> {emp}\n<b>Сумма:</b> {total} sum\n<b>Начат:</b> {started}\n<b>Завершен:</b> {completed}",
        "uz": "✅ <b>#{id}-buyurtma bajarildi!</b>\n\n<b>Xodim:</b> {emp}\n<b>Summa:</b> {total} sum\n<b>Boshlandi:</b> {started}\n<b>Yakunlandi:</b> {completed}"
    },

    # ── Employee Orders Flow
    "ord_no_orders": {
        "ru": "📋 {title}: Нет заказов.",
        "uz": "📋 {title}: Buyurtmalar yo'q."
    },
    "ord_title_pending": {
        "ru": "ОЖИДАЮТ ВЫПОЛНЕНИЯ",
        "uz": "KUTILAYOTGAN BUYURTMALAR"
    },
    "ord_title_progress": {
        "ru": "В РАБОТЕ",
        "uz": "BAJARILAYOTGANLAR"
    },
    "ord_card_summary": {
        "ru": "🎯 <b>РАБОЧИЙ ЗАКАЗ #{id}</b>\n\n<b>Статус:</b> {status}\n<b>Авто:</b> {vtype} (Номер: {car})\n<b>Оплата:</b> {ptype}\n<b>Сумма:</b> {total}\n\n<b>Услуги:</b>\n{srvs}",
        "uz": "🎯 <b>ISHDAGI BUYURTMA #{id}</b>\n\n<b>Holati:</b> {status}\n<b>Avto:</b> {vtype} (Raqam: {car})\n<b>To'lov:</b> {ptype}\n<b>Summa:</b> {total}\n\n<b>Xizmatlar:</b>\n{srvs}"
    },
    "btn_take_job": {
        "ru": "▶ Взять в работу",
        "uz": "▶ Ishni boshlash"
    },
    "btn_finish_job": {
        "ru": "✅ Завершить",
        "uz": "✅ Tugatish"
    },
    "completed_summary": {
        "ru": "✅ <b>Завершенные заказы</b>\n\nВы успешно выполнили {count} заказов.",
        "uz": "✅ <b>Bajarilgan buyurtmalar</b>\n\nSiz jami {count} ta buyurtma muvaffaqiyatli yakunladingiz."
    },
    "alert_taken": {
        "ru": "⚙️ Заказ взят в работу!",
        "uz": "⚙️ Buyurtma ish jarayoniga olindi!"
    },
    "alert_completed": {
        "ru": "✅ Заказ успешно завершен!",
        "uz": "✅ Buyurtma muvaffaqiyatli yakunlandi!"
    },

    # ── Report Generation
    "report_loading": {
        "ru": "⏳ Создаю отчет... Это может занять пару секунд.",
        "uz": "⏳ Hisobot yaratilmoqda... Bu bir necha soniya olishi mumkin."
    },
    "report_caption": {
        "ru": "📊 Полный отчет по сменам, заказам и сотрудникам.",
        "uz": "📊 Smenalar, buyurtmalar va xodimlar bo'yicha to'liq hisobot."
    },
    "report_error": {
        "ru": "❌ Ошибка генерации: {err}",
        "uz": "❌ Yaratishda xatolik: {err}"
    },

    # ── Manager Management (HEAD only)
    "managers_empty": {
        "ru": "<b>Нет менеджеров.</b>",
        "uz": "<b>Menejerlar yo'q.</b>"
    },
    "managers_list": {
        "ru": "👔 <b>МЕНЕДЖЕРЫ</b>\n\n<b>Выберите действие ниже. Для выбора менеджера вводите номер или имя.</b>",
        "uz": "👔 <b>MENEJERLAR</b>\n\n<b>Quyidagi amalni tanlang. Menejerni tanlash uchun raqam yoki ism kiriting.</b>"
    },
    "btn_add_manager": {
        "ru": "➕ Добавить менеджера",
        "uz": "➕ Menejer qo'shish"
    },
    "select_manager_for_rename": {
        "ru": "✏️ Введите номер или имя менеджера, которому нужно изменить имя:",
        "uz": "✏️ Ism o'zgartiradigan menejer raqami yoki ismini kiriting:"
    },
    "select_manager_for_password": {
        "ru": "🔑 Введите номер или имя менеджера, которому нужно сменить пароль:",
        "uz": "🔑 Parolni o'zgartiradigan menejer raqami yoki ismini kiriting:"
    },
    "select_manager_for_delete": {
        "ru": "❌ Введите номер или имя менеджера, которого нужно удалить:",
        "uz": "❌ O'chiriladigan menejer raqami yoki ismini kiriting:"
    },
    "manager_exists": {
        "ru": "❌ Менеджер с таким именем уже существует.",
        "uz": "❌ Bunday ismli menejer allaqachon mavjud."
    },
    "manager_not_found": {
        "ru": "❌ Менеджер не найден. Введите номер или имя из списка.",
        "uz": "❌ Menejer topilmadi. Ro'yxatdan raqam yoki ism kiriting."
    },
    "manager_action_cancelled": {
        "ru": "❌ Действие отменено.",
        "uz": "❌ Amal bekor qilindi."
    },
    "manager_delete_confirm": {
        "ru": "Удалить менеджера <b>{username}</b>? Это действие нельзя отменить.",
        "uz": "<b>{username}</b> menejeri o'chirilsinmi? Bu amalni qaytarib bo'lmaydi."
    },
    "btn_confirm_delete": {
        "ru": "✅ Да, удалить",
        "uz": "✅ Ha, o'chirish"
    },
    "mgr_rename": {
        "ru": "✏️ Переименовать",
        "uz": "✏️ Nomini o'zgartirish"
    },
    "mgr_change_password": {
        "ru": "🔑 Сменить пароль",
        "uz": "🔑 Parolni o'zgartirish"
    },
    "mgr_delete": {
        "ru": "❌ Удалить",
        "uz": "❌ O'chirish"
    },
    "ask_manager_username": {
        "ru": "➕ Введите имя нового менеджера:",
        "uz": "➕ Yangi menejer ismini kiriting:"
    },
    "ask_manager_password": {
        "ru": "🔑 Введите пароль для менеджера:",
        "uz": "🔑 Menejer parolini kiriting:"
    },
    "ask_new_name": {
        "ru": "✍️ Введите новое имя:",
        "uz": "✍️ Yangi nom kiriting:"
    },
    "ask_new_password": {
        "ru": "🔑 Введите новый пароль:",
        "uz": "🔑 Yangi parol kiriting:"
    },
    "invalid_username": {
        "ru": "❌ Имя должно быть от 2 до 64 символов.",
        "uz": "❌ Ism 2 dan 64 gacha belgidan iborat bo'lishi kerak."
    },
    "select_manager_account": {
        "ru": "👔 <b>ВЫБЕРИТЕ СВОЁ ИМЯ</b>\n\n<b>Нажмите на своё имя:</b>",
        "uz": "👔 <b>ISMINGIZNI TANLANG</b>\n\n<b>O'z ismingizni bosing:</b>"
    },
    "no_managers_for_login": {
        "ru": "❌ Пока нет добавленных менеджеров. Обратитесь к главе.",
        "uz": "❌ Hali menejerlar qo'shilmagan. Rahbarga murojaat qiling."
    },
    "invalid_name": {
        "ru": "❌ Имя не может быть пустым",
        "uz": "❌ Nom bo'sh bo'lishi mumkin emas"
    },
    "password_too_short": {
        "ru": "❌ Пароль должен быть минимум 4 символа",
        "uz": "❌ Parol kamida 4 ta belgidan iborat bo'lishi kerak"
    },

    "manager_details": {
        "ru": "👔 <b>Управление менеджером</b>\n\nИмя: <code>{username}</code>",
        "uz": "👔 <b>Menejer boshqaruvi</b>\n\nIsm: <code>{username}</code>"
    },
    "manager_added": {
        "ru": "✅ Менеджер <b>{username}</b> успешно добавлен!",
        "uz": "✅ <b>{username}</b> menejeri muvaffaqiyatli qo'shildi!"
    },
    "manager_renamed": {
        "ru": "✅ Имя менеджера <b>{username}</b> изменено на <b>{new_name}</b>!",
        "uz": "✅ <b>{username}</b> menejeri nomi <b>{new_name}</b> ga o'zgartirildi!"
    },
    "password_changed": {
        "ru": "✅ Пароль менеджера <b>{username}</b> успешно изменен!",
        "uz": "✅ <b>{username}</b> menejeri paroli muvaffaqiyatli o'zgartirildi!"
    },
    "manager_deleted": {
        "ru": "✅ Менеджер {username} удален",
        "uz": "✅ {username} menejeri o'chirildi"
    },
    "btn_try_again": {
        "ru": "🔄 Попробовать еще",
        "uz": "🔄 Yana urinish"
    },
    "login_cancelled": {
        "ru": "❌ Вход отменен. Выберите роль:",
        "uz": "❌ Kirish bekor qilindi. Rolni tanlang:"
    },

    # ── Attendance / Посещаемость
    "attendance_title": {
        "ru": "Посещаемость сотрудников",
        "uz": "Xodimlar davomati"
    },
    "attendance_summary": {
        "ru": "Всего: {total} | Пришло: {checked_in} | Ушло: {checked_out} | Не пришло: {not_arrived}",
        "uz": "Jami: {total} | Keldi: {checked_in} | Ketdi: {checked_out} | Kelmadi: {not_arrived}"
    },
    "attendance_stats": {
        "ru": "Присутствовало: {present} | Отсутствовало: {absent} | Приход: {checked_in} | Уход: {checked_out}",
        "uz": "Hozir: {present} | Kelmagan: {absent} | Keldi: {checked_in} | Ketdi: {checked_out}"
    },
    "attendance_history": {
        "ru": "История посещаемости",
        "uz": "Davomat tarixi"
    },
    "employee_list": {
        "ru": "Список сотрудников",
        "uz": "Xodimlar ro'yxati"
    },
    "recent_records": {
        "ru": "Последние записи",
        "uz": "So'nggi yozuvlar"
    },
    "no_records": {
        "ru": "Нет записей за выбранный период",
        "uz": "Bu davr uchun yozuvlar yo'q"
    },
    "checked_in": {
        "ru": "Пришел",
        "uz": "Keldi"
    },
    "checked_out": {
        "ru": "Ушел",
        "uz": "Ketdi"
    },
    "not_arrived": {
        "ru": "Не пришел",
        "uz": "Kelmadi"
    },
    "btn_check_in": {
        "ru": "🟢 Отметить приход",
        "uz": "🟢 Kelishni belgilash"
    },
    "btn_check_out": {
        "ru": "✅ Отметить уход",
        "uz": "✅ Ketishni belgilash"
    },
    "btn_view_history": {
        "ru": "📈 История",
        "uz": "📈 Tarix"
    },
    "btn_mark_absent": {
        "ru": "❌ Отметить отсутствие",
        "uz": "❌ Kelmagan deb belgilash"
    },
    "select_employee_checkin": {
        "ru": "Выберите сотрудника для отметки прихода",
        "uz": "Kelishni belgilash uchun xodimni tanlang"
    },
    "select_employee_checkout": {
        "ru": "Выберите сотрудника для отметки ухода",
        "uz": "Ketishni belgilash uchun xodimni tanlang"
    },
    "select_employee_absent": {
        "ru": "Выберите сотрудника для отметки отсутствия",
        "uz": "Kelmagan deb belgilash uchun xodimni tanlang"
    },
    "all_checked_in": {
        "ru": "Все сотрудники уже отмечены",
        "uz": "Barcha xodimlar allaqachon belgilangan"
    },
    "all_processed": {
        "ru": "Все сотрудники уже обработаны",
        "uz": "Barcha xodimlar allaqachon qayta ishlangan"
    },
    "no_one_to_checkout": {
        "ru": "Нет сотрудников для отметки ухода",
        "uz": "Ketishni belgilash uchun xodimlar yo'q"
    },
    "checkin_success": {
        "ru": "✅ {name} отмечен как пришедший",
        "uz": "✅ {name} keldi deb belgilandi"
    },
    "checkout_success": {
        "ru": "✅ {name} отмечен как ушедший",
        "uz": "✅ {name} ketdi deb belgilandi"
    },
    "checkout_error": {
        "ru": "❌ Нельзя отметить уход без прихода",
        "uz": "❌ Kirmasdan ketishni belgilash mumkin emas"
    },
    "absent_marked": {
        "ru": "❌ {name} отмечен как отсутствующий",
        "uz": "❌ {name} kelmagan deb belgilandi"
    },
    "head_only": {
        "ru": "Только Глава может выполнять это действие",
        "uz": "Bu amalni faqat Rahbar bajarishi mumkin"
    },
    "employee_not_found": {
        "ru": "Сотрудник не найден",
        "uz": "Xodim topilmadi"
    },

    # ── Simplified Attendance
    "tap_to_mark": {
        "ru": "Нажмите для отметки",
        "uz": "Belgilash uchun bosing"
    },
    "btn_history_short": {
        "ru": "📈 История",
        "uz": "📈 Tarix"
    },

    # ── Vehicle & Payment Types
    "vtype_sedan": {
        "ru": "Седан",
        "uz": "Sedan"
    },
    "vtype_suv": {
        "ru": "Джип/SUV",
        "uz": "Jeep/SUV"
    },
    "vtype_minivan": {
        "ru": "Минивэн",
        "uz": "Miniven"
    },
    "ptype_cash": {
        "ru": "Наличные",
        "uz": "Naqd"
    },
    "ptype_card": {
        "ru": "Карта",
        "uz": "Karta"
    },
    "ptype_transfer": {
        "ru": "Перевод",
        "uz": "O'tkazma"
    },
    "btn_refresh": {
        "ru": "🔄 Обновить",
        "uz": "🔄 Yangilash"
    },
    "btn_delete": {
        "ru": "🗑️ Удалить",
        "uz": "🗑️ O'chirish"
    },
    "btn_add_employee": {
        "ru": "➕ Добавить сотрудника",
        "uz": "➕ Xodim qo'shish"
    },
    "report_today": {
        "ru": "📅 Сегодня",
        "uz": "📅 Bugun"
    },
    "report_yesterday": {
        "ru": "📅 Вчера",
        "uz": "📅 Kecha"
    },
    "report_week": {
        "ru": "📊 Неделя",
        "uz": "📊 Hafta"
    },
    "report_month": {
        "ru": "📈 Месяц",
        "uz": "📈 Oy"
    },
    "report_custom": {
        "ru": "📆 Свой период",
        "uz": "📆 Boshqa davr"
    },
    "ask_start_date": {
        "ru": "📅 Введите начальную дату (ДД.ММ.ГГГГ):",
        "uz": "📅 Boshlanish sanasini kiriting (KK.OO.YYYY):"
    },
    "ask_end_date": {
        "ru": "📅 Введите конечную дату (ДД.ММ.ГГГГ):",
        "uz": "📅 Tugash sanasini kiriting (KK.OO.YYYY):"
    },
    "invalid_date": {
        "ru": "❌ Неверный формат даты. Используйте ДД.ММ.ГГГГ",
        "uz": "❌ Noto'g'ri sana formati. KK.OO.YYYY formatidan foydalaning"
    },
    "report_generating": {
        "ru": "⏳ Создаю отчет... Это может занять несколько секунд.",
        "uz": "⏳ Hisobot yaratilmoqda... Bu bir necha soniya olishi mumkin."
    },
    "report_ready": {
        "ru": "✅ Отчет готов!",
        "uz": "✅ Hisobot tayyor!"
    },
    "no_data_for_period": {
        "ru": "📊 Нет данных за выбранный период",
        "uz": "📊 Tanlangan davr uchun ma'lumot yo'q"
    },
    "select_date_range": {
        "ru": "📊 Выберите период для отчета:",
        "uz": "📊 Hisobot uchun davr tanlang:"
    },
    "order_created_success": {
        "ru": "✅ <b>Заказ #{order_id} создан!</b>\n\n🚗 {vtype}\n👤 {emp_name}\n💰 {total}",
        "uz": "✅ <b>#{order_id}-buyurtma yaratildi!</b>\n\n🚗 {vtype}\n👤 {emp_name}\n💰 {total}"
    },
    "select_services_prompt": {
        "ru": "🧽 <b>Выберите услуги:</b>\n\nНажимайте на услуги, затем 'Далее'",
        "uz": "🧽 <b>Xizmatlarni tanlang:</b>\n\nXizmatlarga bosing, keyin 'Keyingi'"
    },
    "ask_discount": {
        "ru": "💸 <b>Скидка для заказа</b>\n\n<b>Услуг:</b> {count}\n<b>Предварительная сумма:</b> {total}\n\nВыберите размер скидки кнопкой ниже.\nДля заказа без скидки нажмите <b>Без скидки</b>.",
        "uz": "💸 <b>Buyurtma uchun chegirma</b>\n\n<b>Xizmatlar:</b> {count}\n<b>Dastlabki summa:</b> {total}\n\nQuyidagi tugma orqali chegirma miqdorini tanlang.\nChegirmasiz davom etish uchun <b>Chegirmasiz</b> tugmasini bosing."
    },
    "discount_skip": {
        "ru": "Без скидки",
        "uz": "Chegirmasiz"
    },
    "order_created_with_discount": {
        "ru": "🎉 <b>Заказ #{order_id} создан со скидкой</b>\n\n👤 <b>Сотрудник:</b> {employee_name}\n🚗 <b>Номер авто:</b> {car_number}\n🏷️ <b>Тип:</b> {vehicle_type}\n\n📋 <b>Услуги:</b>\n{services}\n\n💸 <b>Скидка:</b> {discount}%\n✅ <b>Экономия:</b> {saved}\n💰 <b>Итого к оплате:</b> {total}",
        "uz": "🎉 <b>#{order_id}-buyurtma chegirma bilan yaratildi</b>\n\n👤 <b>Xodim:</b> {employee_name}\n🚗 <b>Avto raqami:</b> {car_number}\n🏷️ <b>Turi:</b> {vehicle_type}\n\n📋 <b>Xizmatlar:</b>\n{services}\n\n💸 <b>Chegirma:</b> {discount}%\n✅ <b>Tejaldi:</b> {saved}\n💰 <b>To'lov jami:</b> {total}"
    },
    "select_at_least_one_service": {
        "ru": "⚠️ Выберите хотя бы одну услугу",
        "uz": "⚠️ Kamida bitta xizmatni tanlang"
    },
    "active_orders_title": {
        "ru": "Активные заказы",
        "uz": "Faol buyurtmalar"
    },
    "tap_to_complete": {
        "ru": "👇 Нажмите на номер заказа для завершения",
        "uz": "👇 Tugatish uchun buyurtma raqamini bosing"
    },

    # ── Managing Services
    "services_list": {
        "ru": "💰 <b>УСЛУГИ И ЦЕНЫ</b>\n\n{list}",
        "uz": "💰 <b>XIZMATLAR VA NARXLAR</b>\n\n{list}"
    },
    "services_empty": {
        "ru": "<b>Список пуст.</b>",
        "uz": "<b>Ro'yxat bo'sh.</b>"
    },
    "btn_add_service": {
        "ru": "➕ Добавить услугу",
        "uz": "➕ Xizmat qo'shish"
    },
    "del_service": {
        "ru": "Услуга удалена (скрыта).",
        "uz": "Xizmat o'chirildi (yashirildi)."
    },
    "service_delete_confirm": {
        "ru": "Удалить услугу <b>{name}</b>?\n\n⚠️ Это действие нельзя отменить.",
        "uz": "<b>{name}</b> xizmatini o'chirish?\n\n⚠️ Bu amalni qaytarib bo'lmaydi."
    },
    "ask_service_name": {
        "ru": "✍️ Введите название услуги (напр. 'Комплекс'):",
        "uz": "✍️ Xizmat nomini kiriting (masalan, 'Kompleks'):"
    },
    "ask_price_sedan": {
        "ru": "🪙 Введите цену для <b>Седанов</b> (число):",
        "uz": "🪙 <b>Sedanlar</b> uchun narxni kiriting (raqamda):"
    },
    "ask_price_suv": {
        "ru": "🪙 Введите цену для <b>Внедорожников (SUV)</b>:",
        "uz": "🪙 <b>Yo'ltanlamaslar (SUV)</b> uchun narxni kiriting:"
    },
    "ask_price_minivan": {
        "ru": "🪙 Введите цену для <b>Минивэнов</b>:",
        "uz": "🪙 <b>Minivenlar</b> uchun narxni kiriting:"
    },
    "error_nan": {
        "ru": "❌ Введите только число! Можно использовать пробелы, например 50 000.",
        "uz": "❌ Faqat raqam kiriting! Bo'shliqlardan foydalanish mumkin, masalan 50 000."
    },
    "service_added": {
        "ru": "✅ Услуга <b>{name}</b> успешно добавлена!",
        "uz": "✅ <b>{name}</b> xizmati muvaffaqiyatli qo'shildi!"
    },
    "service_cmds": {
        "ru": "\nКоманды:\n+ус Название — добавить\n-ус ID — удалить",
        "uz": "\nBuyruqlar:\n+ус Nomi — qo'shish\n-ус ID — o'chirish"
    },

    # ── Employees Management
    "employees_empty": {
        "ru": "👥 Нет активных сотрудников.",
        "uz": "👥 Faol xodimlar mavjud emas."
    },
    "employees_list": {
        "ru": "👥 <b>Список сотрудников:</b>\n\n{list}",
        "uz": "👥 <b>Xodimlar ro'yxati:</b>\n\n{list}"
    },
    "emp_info": {
        "ru": "👤 <b>{name}</b>\n┣ 📊 Выполнено: {orders}\n┣ 💰 Выручка: {revenue} sum\n┣ ⏱ Ср. время: {dur} мин.\n┗ 🏎 Статус: {status}\n\n",
        "uz": "👤 <b>{name}</b>\n┣ 📊 Bajarildi: {orders}\n┣ 💰 Tushum: {revenue} sum\n┣ ⏱ O'rtacha vaqt: {dur} daq.\n┗ 🏎 Holat: {status}\n\n"
    },
    "emp_free": {
        "ru": "🟢 Свободен",
        "uz": "🟢 Bo'sh"
    },
    "emp_busy": {
        "ru": "🔴 В работе: {cnt}",
        "uz": "🔴 Ishda: {cnt}"
    },
    "emp_add_error": {
        "ru": "❌ Ошибка добавления сотрудника. Попробуйте еще раз.",
        "uz": "❌ Xodim qo'shishda xatolik. Yana urinib ko'ring."
    },
    "ask_emp_name": {
        "ru": "✍️ Введите Имя сотрудника (будет видно клиентам и в отчетах):",
        "uz": "✍️ Xodimning ismini kiriting (mijozlarga va hisobotlarda ko'rinadi):"
    },
    "emp_exists": {
        "ru": "❌ Сотрудник с ID {id} уже существует.",
        "uz": "❌ {id} ID-li xodim allaqachon mavjud."
    },
    "emp_deleted": {
        "ru": "✅ Сотрудник удален (деактивирован).",
        "uz": "✅ Xodim o'chirildi (faolsizlantirildi)."
    },
    "emp_delete_confirm": {
        "ru": "Удалить сотрудника <b>{name}</b>?\n\n⚠️ Это действие нельзя отменить.",
        "uz": "<b>{name}</b> xodimini o'chirish?\n\n⚠️ Bu amalni qaytarib bo'lmaydi."
    },
    "emp_cmds": {
        "ru": "\nКоманды:\n+ Имя — добавить\n-ID — удалить",
        "uz": "\nBuyruqlar:\n+ Ism — qo'shish\n-ID — o'chirish"
    },
    "menu_emp_list": {
        "ru": "📋 Список",
        "uz": "📋 Ro'yxat"
    },
    "menu_emp_add": {
        "ru": "➕ Добавить",
        "uz": "➕ Qo'shish"
    },
    "menu_emp_rename": {
        "ru": "✏️ Изменить имя",
        "uz": "✏️ Ism o'zgartirish"
    },
    "menu_emp_delete": {
        "ru": "🗑 Удалить",
        "uz": "🗑 O'chirish"
    },
    "menu_emp_back": {
        "ru": "⬅️ Назад",
        "uz": "⬅️ Orqaga"
    },
    "emp_submenu_title": {
        "ru": "👥 <b>УПРАВЛЕНИЕ СОТРУДНИКАМИ</b>\n\nВыберите действие:",
        "uz": "👥 <b>XODIMLAR BOSHQARUVI</b>\n\nAmalni tanlang:"
    },

    # ── Buttons Common
    "btn_yes": {
        "ru": "✅ Да",
        "uz": "✅ Ha"
    },
    "btn_no": {
        "ru": "❌ Нет",
        "uz": "❌ Yo'q"
    },
    "emp_confirm_add": {
        "ru": "👤 <b>Добавить сотрудника?</b>\n\nИмя: <b>{name}</b>\n\nПодтвердите:",
        "uz": "👤 <b>Xodim qo'shish?</b>\n\nIsm: <b>{name}</b>\n\nTasdiqlang:"
    },
    "emp_added": {
        "ru": "✅ Сотрудник <b>{name}</b> добавлен!",
        "uz": "✅ <b>{name}</b> muvaffaqiyatli qo'shildi!"
    },
    "emp_add_cancelled": {
        "ru": "❌ Добавление отменено.",
        "uz": "❌ Qo'shish bekor qilindi."
    },
    "invalid_choice": {
        "ru": "❌ Неверный выбор. Попробуйте еще раз.",
        "uz": "❌ Noto'g'ri tanlov. Qayta urinib ko'ring."
    },
    "ask_emp_select_rename": {
        "ru": "✏️ Выберите сотрудника для переименования:",
        "uz": "✏️ Ism o'zgartirish uchun xodimni tanlang:"
    },
    "ask_emp_select_delete": {
        "ru": "🗑 Выберите сотрудника для удаления:",
        "uz": "🗑 O'chirish uchun xodimni tanlang:"
    },
    "ask_emp_new_name": {
        "ru": "✍️ Текущее имя: <b>{current}</b>\n\nВведите новое имя:",
        "uz": "✍️ Joriy ism: <b>{current}</b>\n\nYangi ism kiriting:"
    },
    "emp_renamed": {
        "ru": "✅ Имя сотрудника изменено на <b>{name}</b>!",
        "uz": "✅ Xodim ismi <b>{name}</b> ga o'zgartirildi!"
    },
    "emp_not_found": {
        "ru": "❌ Сотрудник не найден.",
        "uz": "❌ Xodim topilmadi."
    },

    # ── Notification alerts
    "notify_new_order": {
        "ru": "🚨 <b>Новый заказ назначен вам!</b>\n\n<b>ID:</b> <code>{id}</code>\n<b>Тип авто:</b> {vtype}\n<b>Сумма:</b> {total} sum\n\n📝 <b>Перейдите в меню 'Мои заказы', чтобы взять в работу.</b>",
        "uz": "🚨 <b>Sizga yangi buyurtma tayinlandi!</b>\n\n<b>ID:</b> <code>{id}</code>\n<b>Avto turi:</b> {vtype}\n<b>Summa:</b> {total} sum\n\n📝 <b>Ishni boshlash uchun 'Kutilayotganlar' menyusiga o'ting.</b>"
    },
    "notify_order_completed": {
        "ru": "✅ <b>Заказ #{id} завершен!</b>\n\n<b>Сотрудник:</b> {emp}\n<b>Сумма:</b> {total} sum\n<b>Начат:</b> {started}\n<b>Завершен:</b> {completed}",
        "uz": "✅ <b>#{id}-buyurtma bajarildi!</b>\n\n<b>Xodim:</b> {emp}\n<b>Summa:</b> {total} sum\n<b>Boshlandi:</b> {started}\n<b>Yakunlandi:</b> {completed}"
    },

    # ── Employee Orders Flow
    "ord_no_orders": {
        "ru": "📋 {title}: Нет заказов.",
        "uz": "📋 {title}: Buyurtmalar yo'q."
    },
    "ord_title_pending": {
        "ru": "ОЖИДАЮТ ВЫПОЛНЕНИЯ",
        "uz": "KUTILAYOTGAN BUYURTMALAR"
    },
    "ord_title_progress": {
        "ru": "В РАБОТЕ",
        "uz": "BAJARILAYOTGANLAR"
    },
    "ord_card_summary": {
        "ru": "🎯 <b>РАБОЧИЙ ЗАКАЗ #{id}</b>\n\n<b>Статус:</b> {status}\n<b>Авто:</b> {vtype} (Raqam: {car})\n<b>Оплата:</b> {ptype}\n<b>Сумма:</b> {total}\n\n<b>Услуги:</b>\n{srvs}",
        "uz": "🎯 <b>ISHDAGI BUYURTMA #{id}</b>\n\n<b>Holati:</b> {status}\n<b>Avto:</b> {vtype} (Raqam: {car})\n<b>To'lov:</b> {ptype}\n<b>Summa:</b> {total}\n\n<b>Xizmatlar:</b>\n{srvs}"
    },
    "btn_take_job": {
        "ru": "▶ Взять в работу",
        "uz": "▶ Ishni boshlash"
    },
    "btn_finish_job": {
        "ru": "✅ Завершить",
        "uz": "✅ Tugatish"
    },
    "completed_summary": {
        "ru": "✅ <b>Завершенные заказы</b>\n\nВы успешно выполнили {count} заказов.",
        "uz": "✅ <b>Bajarilgan buyurtmalar</b>\n\nSiz jami {count} ta buyurtma muvaffaqiyatli yakunladingiz."
    },
    "alert_taken": {
        "ru": "⚙️ Заказ взят в работу!",
        "uz": "⚙️ Buyurtma ish jarayoniga olindi!"
    },
    "alert_completed": {
        "ru": "✅ Заказ успешно завершен!",
        "uz": "✅ Buyurtma muvaffaqiyatli yakunlandi!"
    },

    # ── Report Generation
    "report_loading": {
        "ru": "⏳ Создаю отчет... Это может занять пару секунд.",
        "uz": "⏳ Hisobot yaratilmoqda... Bu bir necha soniya olishi mumkin."
    },
    "report_caption": {
        "ru": "📊 Полный отчет по сменам, заказам и сотрудникам.",
        "uz": "📊 Smenalar, buyurtmalar va xodimlar bo'yicha to'liq hisobot."
    },
    "report_error": {
        "ru": "❌ Ошибка генерации: {err}",
        "uz": "❌ Yaratishda xatolik: {err}"
    },

    # ── Manager Management (HEAD only)
    "managers_empty": {
        "ru": "<b>Нет менеджеров.</b>",
        "uz": "<b>Menejerlar yo'q.</b>"
    },
    "managers_list": {
        "ru": "👔 <b>МЕНЕДЖЕРЫ</b>\n\n<b>Выберите действие ниже. Для выбора менеджера вводите номер или имя.</b>",
        "uz": "👔 <b>MENEJERLAR</b>\n\n<b>Quyidagi amalni tanlang. Menejerni tanlash uchun raqam yoki ism kiriting.</b>"
    },
    "btn_add_manager": {
        "ru": "➕ Добавить менеджера",
        "uz": "➕ Menejer qo'shish"
    },
    "select_manager_for_rename": {
        "ru": "✏️ Введите номер или имя менеджера, которому нужно изменить имя:",
        "uz": "✏️ Ism o'zgartiradigan menejer raqami yoki ismini kiriting:"
    },
    "select_manager_for_password": {
        "ru": "🔑 Введите номер или имя менеджера, которому нужно сменить пароль:",
        "uz": "🔑 Parolni o'zgartiradigan menejer raqami yoki ismini kiriting:"
    },
    "select_manager_for_delete": {
        "ru": "❌ Введите номер или имя менеджера, которого нужно удалить:",
        "uz": "❌ O'chiriladigan menejer raqami yoki ismini kiriting:"
    },
    "manager_exists": {
        "ru": "❌ Менеджер с таким именем уже существует.",
        "uz": "❌ Bunday ismli menejer allaqachon mavjud."
    },
    "manager_not_found": {
        "ru": "❌ Менеджер не найден. Введите номер или имя из списка.",
        "uz": "❌ Menejer topilmadi. Ro'yxatdan raqam yoki ism kiriting."
    },
    "manager_action_cancelled": {
        "ru": "❌ Действие отменено.",
        "uz": "❌ Amal bekor qilindi."
    },
    "manager_delete_confirm": {
        "ru": "Удалить менеджера <b>{username}</b>? Это действие нельзя отменить.",
        "uz": "<b>{username}</b> menejeri o'chirilsinmi? Bu amalni qaytarib bo'lmaydi."
    },
    "btn_confirm_delete": {
        "ru": "✅ Да, удалить",
        "uz": "✅ Ha, o'chirish"
    },
    "mgr_rename": {
        "ru": "✏️ Переименовать",
        "uz": "✏️ Nomini o'zgartirish"
    },
    "mgr_change_password": {
        "ru": "🔑 Сменить пароль",
        "uz": "🔑 Parolni o'zgartirish"
    },
    "mgr_delete": {
        "ru": "❌ Удалить",
        "uz": "❌ O'chirish"
    },
    "ask_manager_username": {
        "ru": "➕ Введите имя нового менеджера:",
        "uz": "➕ Yangi menejer ismini kiriting:"
    },
    "ask_manager_password": {
        "ru": "🔑 Введите пароль для менеджера:",
        "uz": "🔑 Menejer parolini kiriting:"
    },
    "ask_new_name": {
        "ru": "✍️ Введите новое имя:",
        "uz": "✍️ Yangi nom kiriting:"
    },
    "ask_new_password": {
        "ru": "🔑 Введите новый пароль:",
        "uz": "🔑 Yangi parol kiriting:"
    },
    "invalid_username": {
        "ru": "❌ Имя должно быть от 2 до 64 символов.",
        "uz": "❌ Ism 2 dan 64 gacha belgidan iborat bo'lishi kerak."
    },
    "select_manager_account": {
        "ru": "👔 <b>ВЫБЕРИТЕ СВОЁ ИМЯ</b>\n\n<b>Нажмите на своё имя:</b>",
        "uz": "👔 <b>ISMINGIZNI TANLANG</b>\n\n<b>O'z ismingizni bosing:</b>"
    },
    "no_managers_for_login": {
        "ru": "❌ Пока нет добавленных менеджеров. Обратитесь к главе.",
        "uz": "❌ Hali menejerlar qo'shilmagan. Rahbarga murojaat qiling."
    },
    "invalid_name": {
        "ru": "❌ Имя не может быть пустым",
        "uz": "❌ Nom bo'sh bo'lishi mumkin emas"
    },
    "password_too_short": {
        "ru": "❌ Пароль должен быть минимум 4 символа",
        "uz": "❌ Parol kamida 4 ta belgidan iborat bo'lishi kerak"
    },

    "manager_details": {
        "ru": "👔 <b>Управление менеджером</b>\n\nИмя: <code>{username}</code>",
        "uz": "👔 <b>Menejer boshqaruvi</b>\n\nIsm: <code>{username}</code>"
    },
    "manager_added": {
        "ru": "✅ Менеджер <b>{username}</b> успешно добавлен!",
        "uz": "✅ <b>{username}</b> menejeri muvaffaqiyatli qo'shildi!"
    },
    "manager_renamed": {
        "ru": "✅ Имя менеджера <b>{username}</b> изменено на <b>{new_name}</b>!",
        "uz": "✅ <b>{username}</b> menejeri nomi <b>{new_name}</b> ga o'zgartirildi!"
    },
    "password_changed": {
        "ru": "✅ Пароль менеджера <b>{username}</b> успешно изменен!",
        "uz": "✅ <b>{username}</b> menejeri paroli muvaffaqiyatli o'zgartirildi!"
    },
    "manager_deleted": {
        "ru": "✅ Менеджер {username} удален",
        "uz": "✅ {username} menejeri o'chirildi"
    },
    "btn_try_again": {
        "ru": "🔄 Попробовать еще",
        "uz": "🔄 Yana urinish"
    },
    "login_cancelled": {
        "ru": "❌ Вход отменен. Выберите роль:",
        "uz": "❌ Kirish bekor qilindi. Rolni tanlang:"
    },

    # ── Attendance / Посещаемость
    "attendance_title": {
        "ru": "Посещаемость сотрудников",
        "uz": "Xodimlar davomati"
    },
    "attendance_summary": {
        "ru": "Всего: {total} | Пришло: {checked_in} | Ушло: {checked_out} | Не пришло: {not_arrived}",
        "uz": "Jami: {total} | Keldi: {checked_in} | Ketdi: {checked_out} | Kelmadi: {not_arrived}"
    },
    "attendance_stats": {
        "ru": "Присутствовало: {present} | Отсутствовало: {absent} | Приход: {checked_in} | Уход: {checked_out}",
        "uz": "Hozir: {present} | Kelmagan: {absent} | Keldi: {checked_in} | Ketdi: {checked_out}"
    },
    "attendance_history": {
        "ru": "История посещаемости",
        "uz": "Davomat tarixi"
    },
    "employee_list": {
        "ru": "Список сотрудников",
        "uz": "Xodimlar ro'yxati"
    },
    "recent_records": {
        "ru": "Последние записи",
        "uz": "So'nggi yozuvlar"
    },
    "no_records": {
        "ru": "Нет записей за выбранный период",
        "uz": "Bu davr uchun yozuvlar yo'q"
    },
    "checked_in": {
        "ru": "Пришел",
        "uz": "Keldi"
    },
    "checked_out": {
        "ru": "Ушел",
        "uz": "Ketdi"
    },
    "not_arrived": {
        "ru": "Не пришел",
        "uz": "Kelmadi"
    },
    "btn_check_in": {
        "ru": "🟢 Отметить приход",
        "uz": "🟢 Kelishni belgilash"
    },
    "btn_check_out": {
        "ru": "✅ Отметить уход",
        "uz": "✅ Ketishni belgilash"
    },
    "btn_view_history": {
        "ru": "📈 История",
        "uz": "📈 Tarix"
    },
    "btn_mark_absent": {
        "ru": "❌ Отметить отсутствие",
        "uz": "❌ Kelmagan deb belgilash"
    },
    "select_employee_checkin": {
        "ru": "Выберите сотрудника для отметки прихода",
        "uz": "Kelishni belgilash uchun xodimni tanlang"
    },
    "select_employee_checkout": {
        "ru": "Выберите сотрудника для отметки ухода",
        "uz": "Ketishni belgilash uchun xodimni tanlang"
    },
    "select_employee_absent": {
        "ru": "Выберите сотрудника для отметки отсутствия",
        "uz": "Kelmagan deb belgilash uchun xodimni tanlang"
    },
    "all_checked_in": {
        "ru": "Все сотрудники уже отмечены",
        "uz": "Barcha xodimlar allaqachon belgilangan"
    },
    "all_processed": {
        "ru": "Все сотрудники уже обработаны",
        "uz": "Barcha xodimlar allaqachon qayta ishlangan"
    },
    "no_one_to_checkout": {
        "ru": "Нет сотрудников для отметки ухода",
        "uz": "Ketishni belgilash uchun xodimlar yo'q"
    },
    "checkin_success": {
        "ru": "✅ {name} отмечен как пришедший",
        "uz": "✅ {name} keldi deb belgilandi"
    },
    "checkout_success": {
        "ru": "✅ {name} отмечен как ушедший",
        "uz": "✅ {name} ketdi deb belgilandi"
    },
    "checkout_error": {
        "ru": "❌ Нельзя отметить уход без прихода",
        "uz": "❌ Kirmasdan ketishni belgilash mumkin emas"
    },
    "absent_marked": {
        "ru": "❌ {name} отмечен как отсутствующий",
        "uz": "❌ {name} kelmagan deb belgilandi"
    },
    "head_only": {
        "ru": "Только Глава может выполнять это действие",
        "uz": "Bu amalni faqat Rahbar bajarishi mumkin"
    },
    "employee_not_found": {
        "ru": "Сотрудник не найден",
        "uz": "Xodim topilmadi"
    },

    # ── Simplified Attendance
    "tap_to_mark": {
        "ru": "Нажмите для отметки",
        "uz": "Belgilash uchun bosing"
    },
    "btn_history_short": {
        "ru": "📈 История",
        "uz": "📈 Tarix"
    },

    # ── Vehicle & Payment Types
    "vtype_sedan": {
        "ru": "Седан",
        "uz": "Sedan"
    },
    "vtype_suv": {
        "ru": "Джип/SUV",
        "uz": "Jeep/SUV"
    },
    "vtype_minivan": {
        "ru": "Минивэн",
        "uz": "Miniven"
    },
    "ptype_cash": {
        "ru": "Наличные",
        "uz": "Naqd"
    },
    "ptype_card": {
        "ru": "Карта",
        "uz": "Karta"
    },
    "ptype_transfer": {
        "ru": "Перевод",
        "uz": "O'tkazma"
    },
    "btn_refresh": {
        "ru": "🔄 Обновить",
        "uz": "🔄 Yangilash"
    },
    "btn_delete": {
        "ru": "🗑️ Удалить",
        "uz": "🗑️ O'chirish"
    },
    "btn_add_employee": {
        "ru": "➕ Добавить сотрудника",
        "uz": "➕ Xodim qo'shish"
    },
    "report_today": {
        "ru": "📅 Сегодня",
        "uz": "📅 Bugun"
    },
    "report_yesterday": {
        "ru": "📅 Вчера",
        "uz": "📅 Kecha"
    },
    "report_week": {
        "ru": "📊 Неделя",
        "uz": "📊 Hafta"
    },
    "report_month": {
        "ru": "📈 Месяц",
        "uz": "📈 Oy"
    },
    "report_custom": {
        "ru": "📆 Свой период",
        "uz": "📆 Boshqa davr"
    },
    "ask_start_date": {
        "ru": "📅 Введите начальную дату (ДД.ММ.ГГГГ):",
        "uz": "📅 Boshlanish sanasini kiriting (KK.OO.YYYY):"
    },
    "ask_end_date": {
        "ru": "📅 Введите конечную дату (ДД.ММ.ГГГГ):",
        "uz": "📅 Tugash sanasini kiriting (KK.OO.YYYY):"
    },
    "invalid_date": {
        "ru": "❌ Неверный формат даты. Используйте ДД.ММ.ГГГГ",
        "uz": "❌ Noto'g'ri sana formati. KK.OO.YYYY formatidan foydalaning"
    },
    "report_generating": {
        "ru": "⏳ Создаю отчет... Это может занять несколько секунд.",
        "uz": "⏳ Hisobot yaratilmoqda... Bu bir necha soniya olishi mumkin."
    },
    "report_ready": {
        "ru": "✅ Отчет готов!",
        "uz": "✅ Hisobot tayyor!"
    },
    "no_data_for_period": {
        "ru": "📊 Нет данных за выбранный период",
        "uz": "📊 Tanlangan davr uchun ma'lumot yo'q"
    },
    "select_date_range": {
        "ru": "📊 Выберите период для отчета:",
        "uz": "📊 Hisobot uchun davr tanlang:"
    },
    "order_created_success": {
        "ru": "✅ <b>Заказ #{order_id} создан!</b>\n\n🚗 {vtype}\n👤 {emp_name}\n💰 {total}",
        "uz": "✅ <b>#{order_id}-buyurtma yaratildi!</b>\n\n🚗 {vtype}\n👤 {emp_name}\n💰 {total}"
    },
    "select_services_prompt": {
        "ru": "🧽 <b>Выберите услуги:</b>\n\nНажимайте на услуги, затем 'Далее'",
        "uz": "🧽 <b>Xizmatlarni tanlang:</b>\n\nXizmatlarga bosing, keyin 'Keyingi'"
    },
    "select_at_least_one_service": {
        "ru": "⚠️ Выберите хотя бы одну услугу",
        "uz": "⚠️ Kamida bitta xizmatni tanlang"
    },
    "active_orders_title": {
        "ru": "Активные заказы",
        "uz": "Faol buyurtmalar"
    },
    "tap_to_complete": {
        "ru": "👇 Нажмите на номер заказа для завершения",
        "uz": "👇 Tugatish uchun buyurtma raqamini bosing"
    },

    # ── Managing Services
    "services_list": {
        "ru": "💰 <b>УСЛУГИ И ЦЕНЫ</b>\n\n{list}",
        "uz": "💰 <b>XIZMATLAR VA NARXLAR</b>\n\n{list}"
    },
    "services_empty": {
        "ru": "<b>Список пуст.</b>",
        "uz": "<b>Ro'yxat bo'sh.</b>"
    },
    "btn_add_service": {
        "ru": "➕ Добавить услугу",
        "uz": "➕ Xizmat qo'shish"
    },
    "del_service": {
        "ru": "Услуга удалена (скрыта).",
        "uz": "Xizmat o'chirildi (yashirildi)."
    },
    "service_delete_confirm": {
        "ru": "Удалить услугу <b>{name}</b>?\n\n⚠️ Это действие нельзя отменить.",
        "uz": "<b>{name}</b> xizmatini o'chirish?\n\n⚠️ Bu amalni qaytarib bo'lmaydi."
    },
    "ask_service_name": {
        "ru": "✍️ Введите название услуги (напр. 'Комплекс'):",
        "uz": "✍️ Xizmat nomini kiriting (masalan, 'Kompleks'):"
    },
    "ask_price_sedan": {
        "ru": "🪙 Введите цену для <b>Седанов</b> (число):",
        "uz": "🪙 <b>Sedanlar</b> uchun narxni kiriting (raqamda):"
    },
    "ask_price_suv": {
        "ru": "🪙 Введите цену для <b>Внедорожников (SUV)</b>:",
        "uz": "🪙 <b>Yo'ltanlamaslar (SUV)</b> uchun narxni kiriting:"
    },
    "ask_price_minivan": {
        "ru": "🪙 Введите цену для <b>Минивэнов</b>:",
        "uz": "🪙 <b>Minivenlar</b> uchun narxni kiriting:"
    },
    "error_nan": {
        "ru": "❌ Введите только число! Можно использовать пробелы, например 50 000.",
        "uz": "❌ Faqat raqam kiriting! Bo'shliqlardan foydalanish mumkin, masalan 50 000."
    },
    "service_added": {
        "ru": "✅ Услуга <b>{name}</b> успешно добавлена!",
        "uz": "✅ <b>{name}</b> xizmati muvaffaqiyatli qo'shildi!"
    },
    "service_cmds": {
        "ru": "\nКоманды:\n+ус Название — добавить\n-ус ID — удалить",
        "uz": "\nBuyruqlar:\n+ус Nomi — qo'shish\n-ус ID — o'chirish"
    },

    # ── Employees Management
    "employees_empty": {
        "ru": "👥 Нет активных сотрудников.",
        "uz": "👥 Faol xodimlar mavjud emas."
    },
    "employees_list": {
        "ru": "👥 <b>Список сотрудников:</b>\n\n{list}",
        "uz": "👥 <b>Xodimlar ro'yxati:</b>\n\n{list}"
    },
    "emp_info": {
        "ru": "👤 <b>{name}</b>\n┣ 📊 Выполнено: {orders}\n┣ 💰 Выручка: {revenue} sum\n┣ ⏱ Ср. время: {dur} мин.\n┗ 🏎 Статус: {status}\n\n",
        "uz": "👤 <b>{name}</b>\n┣ 📊 Bajarildi: {orders}\n┣ 💰 Tushum: {revenue} sum\n┣ ⏱ O'rtacha vaqt: {dur} daq.\n┗ 🏎 Holat: {status}\n\n"
    },
    "emp_free": {
        "ru": "🟢 Свободен",
        "uz": "🟢 Bo'sh"
    },
    "emp_busy": {
        "ru": "🔴 В работе: {cnt}",
        "uz": "🔴 Ishda: {cnt}"
    },
    "emp_add_error": {
        "ru": "❌ Ошибка добавления сотрудника. Попробуйте еще раз.",
        "uz": "❌ Xodim qo'shishda xatolik. Yana urinib ko'ring."
    },
    "ask_emp_name": {
        "ru": "✍️ Введите Имя сотрудника (будет видно клиентам и в отчетах):",
        "uz": "✍️ Xodimning ismini kiriting (mijozlarga va hisobotlarda ko'rinadi):"
    },
    "emp_exists": {
        "ru": "❌ Сотрудник с ID {id} уже существует.",
        "uz": "❌ {id} ID-li xodim allaqachon mavjud."
    },
    "emp_deleted": {
        "ru": "✅ Сотрудник удален (деактивирован).",
        "uz": "✅ Xodim o'chirildi (faolsizlantirildi)."
    },
    "emp_delete_confirm": {
        "ru": "Удалить сотрудника <b>{name}</b>?\n\n⚠️ Это действие нельзя отменить.",
        "uz": "<b>{name}</b> xodimini o'chirish?\n\n⚠️ Bu amalni qaytarib bo'lmaydi."
    },
    "emp_cmds": {
        "ru": "\nКоманды:\n+ Имя — добавить\n-ID — удалить",
        "uz": "\nBuyruqlar:\n+ Ism — qo'shish\n-ID — o'chirish"
    },
    "menu_emp_list": {
        "ru": "📋 Список",
        "uz": "📋 Ro'yxat"
    },
    "menu_emp_add": {
        "ru": "➕ Добавить",
        "uz": "➕ Qo'shish"
    },
    "menu_emp_rename": {
        "ru": "✏️ Изменить имя",
        "uz": "✏️ Ism o'zgartirish"
    },
    "menu_emp_delete": {
        "ru": "🗑 Удалить",
        "uz": "🗑 O'chirish"
    },
    "menu_emp_back": {
        "ru": "⬅️ Назад",
        "uz": "⬅️ Orqaga"
    },
    "emp_submenu_title": {
        "ru": "👥 <b>УПРАВЛЕНИЕ СОТРУДНИКАМИ</b>\n\nВыберите действие:",
        "uz": "👥 <b>XODIMLAR BOSHQARUVI</b>\n\nAmalni tanlang:"
    },

    # ── Buttons Common
    "btn_yes": {
        "ru": "✅ Да",
        "uz": "✅ Ha"
    },
    "btn_no": {
        "ru": "❌ Нет",
        "uz": "❌ Yo'q"
    },
    "emp_confirm_add": {
        "ru": "👤 <b>Добавить сотрудника?</b>\n\nИмя: <b>{name}</b>\n\nПодтвердите:",
        "uz": "👤 <b>Xodim qo'shish?</b>\n\nIsm: <b>{name}</b>\n\nTasdiqlang:"
    },
    "emp_added": {
        "ru": "✅ Сотрудник <b>{name}</b> добавлен!",
        "uz": "✅ <b>{name}</b> muvaffaqiyatli qo'shildi!"
    },
    "emp_add_cancelled": {
        "ru": "❌ Добавление отменено.",
        "uz": "❌ Qo'shish bekor qilindi."
    },
    "invalid_choice": {
        "ru": "❌ Неверный выбор. Попробуйте еще раз.",
        "uz": "❌ Noto'g'ri tanlov. Qayta urinib ko'ring."
    },
    "ask_emp_select_rename": {
        "ru": "✏️ Выберите сотрудника для переименования:",
        "uz": "✏️ Ism o'zgartirish uchun xodimni tanlang:"
    },
    "ask_emp_select_delete": {
        "ru": "🗑 Выберите сотрудника для удаления:",
        "uz": "🗑 O'chirish uchun xodimni tanlang:"
    },
    "ask_emp_new_name": {
        "ru": "✍️ Текущее имя: <b>{current}</b>\n\nВведите новое имя:",
        "uz": "✍️ Joriy ism: <b>{current}</b>\n\nYangi ism kiriting:"
    },
    "emp_renamed": {
        "ru": "✅ Имя сотрудника изменено на <b>{name}</b>!",
        "uz": "✅ Xodim ismi <b>{name}</b> ga o'zgartirildi!"
    },
    "emp_not_found": {
        "ru": "❌ Сотрудник не найден.",
        "uz": "❌ Xodim topilmadi."
    },

    # ── Notification alerts
    "notify_new_order": {
        "ru": "🚨 <b>Новый заказ назначен вам!</b>\n\n<b>ID:</b> <code>{id}</code>\n<b>Тип авто:</b> {vtype}\n<b>Сумма:</b> {total} sum\n\n📝 <b>Перейдите в меню 'Мои заказы', чтобы взять в работу.</b>",
        "uz": "🚨 <b>Sizga yangi buyurtma tayinlandi!</b>\n\n<b>ID:</b> <code>{id}</code>\n<b>Avto turi:</b> {vtype}\n<b>Summa:</b> {total} sum\n\n📝 <b>Ishni boshlash uchun 'Kutilayotganlar' menyusiga o'ting.</b>"
    },
    "notify_order_completed": {
        "ru": "✅ <b>Заказ #{id} завершен!</b>\n\n<b>Сотрудник:</b> {emp}\n<b>Сумма:</b> {total} sum\n<b>Начат:</b> {started}\n<b>Завершен:</b> {completed}",
        "uz": "✅ <b>#{id}-buyurtma bajarildi!</b>\n\n<b>Xodim:</b> {emp}\n<b>Summa:</b> {total} sum\n<b>Boshlandi:</b> {started}\n<b>Yakunlandi:</b> {completed}"
    },

    # ── Employee Orders Flow
    "ord_no_orders": {
        "ru": "📋 {title}: Нет заказов.",
        "uz": "📋 {title}: Buyurtmalar yo'q."
    },
    "ord_title_pending": {
        "ru": "ОЖИДАЮТ ВЫПОЛНЕНИЯ",
        "uz": "KUTILAYOTGAN BUYURTMALAR"
    },
    "ord_title_progress": {
        "ru": "В РАБОТЕ",
        "uz": "BAJARILAYOTGANLAR"
    },
    "ord_card_summary": {
        "ru": "🎯 <b>РАБОЧИЙ ЗАКАЗ #{id}</b>\n\n<b>Статус:</b> {status}\n<b>Авто:</b> {vtype} (Raqam: {car})\n<b>Оплата:</b> {ptype}\n<b>Сумма:</b> {total}\n\n<b>Услуги:</b>\n{srvs}",
        "uz": "🎯 <b>ISHDAGI BUYURTMA #{id}</b>\n\n<b>Holati:</b> {status}\n<b>Avto:</b> {vtype} (Raqam: {car})\n<b>To'lov:</b> {ptype}\n<b>Summa:</b> {total}\n\n<b>Xizmatlar:</b>\n{srvs}"
    },
    "btn_take_job": {
        "ru": "▶ Взять в работу",
        "uz": "▶ Ishni boshlash"
    },
    "btn_finish_job": {
        "ru": "✅ Завершить",
        "uz": "✅ Tugatish"
    },
    "completed_summary": {
        "ru": "✅ <b>Завершенные заказы</b>\n\nВы успешно выполнили {count} заказов.",
        "uz": "✅ <b>Bajarilgan buyurtmalar</b>\n\nSiz jami {count} ta buyurtma muvaffaqiyatli yakunladingiz."
    },
    "alert_taken": {
        "ru": "⚙️ Заказ взят в работу!",
        "uz": "⚙️ Buyurtma ish jarayoniga olindi!"
    },
    "alert_completed": {
        "ru": "✅ Заказ успешно завершен!",
        "uz": "✅ Buyurtma muvaffaqiyatli yakunlandi!"
    },

    # ── Report Generation
    "report_loading": {
        "ru": "⏳ Создаю отчет... Это может занять пару секунд.",
        "uz": "⏳ Hisobot yaratilmoqda... Bu bir necha soniya olishi mumkin."
    },
    "report_caption": {
        "ru": "📊 Полный отчет по сменам, заказам и сотрудникам.",
        "uz": "📊 Smenalar, buyurtmalar va xodimlar bo'yicha to'liq hisobot."
    },
    "report_error": {
        "ru": "❌ Ошибка генерации: {err}",
        "uz": "❌ Yaratishda xatolik: {err}"
    },

    # ── Manager Management (HEAD only)
    "managers_empty": {
        "ru": "<b>Нет менеджеров.</b>",
        "uz": "<b>Menejerlar yo'q.</b>"
    },
    "managers_list": {
        "ru": "👔 <b>МЕНЕДЖЕРЫ</b>\n\n<b>Выберите действие ниже. Для выбора менеджера вводите номер или имя.</b>",
        "uz": "👔 <b>MENEJERLAR</b>\n\n<b>Quyidagi amalni tanlang. Menejerni tanlash uchun raqam yoki ism kiriting.</b>"
    },
    "btn_add_manager": {
        "ru": "➕ Добавить менеджера",
        "uz": "➕ Menejer qo'shish"
    },
    "select_manager_for_rename": {
        "ru": "✏️ Введите номер или имя менеджера, которому нужно изменить имя:",
        "uz": "✏️ Ism o'zgartiradigan menejer raqami yoki ismini kiriting:"
    },
    "select_manager_for_password": {
        "ru": "🔑 Введите номер или имя менеджера, которому нужно сменить пароль:",
        "uz": "🔑 Parolni o'zgartiradigan menejer raqami yoki ismini kiriting:"
    },
    "select_manager_for_delete": {
        "ru": "❌ Введите номер или имя менеджера, которого нужно удалить:",
        "uz": "❌ O'chiriladigan menejer raqami yoki ismini kiriting:"
    },
    "manager_exists": {
        "ru": "❌ Менеджер с таким именем уже существует.",
        "uz": "❌ Bunday ismli menejer allaqachon mavjud."
    },
    "manager_not_found": {
        "ru": "❌ Менеджер не найден. Введите номер или имя из списка.",
        "uz": "❌ Menejer topilmadi. Ro'yxatdan raqam yoki ism kiriting."
    },
    "manager_action_cancelled": {
        "ru": "❌ Действие отменено.",
        "uz": "❌ Amal bekor qilindi."
    },
    "manager_delete_confirm": {
        "ru": "Удалить менеджера <b>{username}</b>? Это действие нельзя отменить.",
        "uz": "<b>{username}</b> menejeri o'chirilsinmi? Bu amalni qaytarib bo'lmaydi."
    },
    "btn_confirm_delete": {
        "ru": "✅ Да, удалить",
        "uz": "✅ Ha, o'chirish"
    },
    "mgr_rename": {
        "ru": "✏️ Переименовать",
        "uz": "✏️ Nomini o'zgartirish"
    },
    "mgr_change_password": {
        "ru": "🔑 Сменить пароль",
        "uz": "🔑 Parolni o'zgartirish"
    },
    "mgr_delete": {
        "ru": "❌ Удалить",
        "uz": "❌ O'chirish"
    },
    "ask_manager_username": {
        "ru": "➕ Введите имя нового менеджера:",
        "uz": "➕ Yangi menejer ismini kiriting:"
    },
    "ask_manager_password": {
        "ru": "🔑 Введите пароль для менеджера:",
        "uz": "🔑 Menejer parolini kiriting:"
    },
    "ask_new_name": {
        "ru": "✍️ Введите новое имя:",
        "uz": "✍️ Yangi nom kiriting:"
    },
    "ask_new_password": {
        "ru": "🔑 Введите новый пароль:",
        "uz": "🔑 Yangi parol kiriting:"
    },
    "invalid_username": {
        "ru": "❌ Имя должно быть от 2 до 64 символов.",
        "uz": "❌ Ism 2 dan 64 gacha belgidan iborat bo'lishi kerak."
    },
    "select_manager_account": {
        "ru": "👔 <b>ВЫБЕРИТЕ СВОЁ ИМЯ</b>\n\n<b>Нажмите на своё имя:</b>",
        "uz": "👔 <b>ISMINGIZNI TANLANG</b>\n\n<b>O'z ismingizni bosing:</b>"
    },
    "no_managers_for_login": {
        "ru": "❌ Пока нет добавленных менеджеров. Обратитесь к главе.",
        "uz": "❌ Hali menejerlar qo'shilmagan. Rahbarga murojaat qiling."
    },
    "invalid_name": {
        "ru": "❌ Имя не может быть пустым",
        "uz": "❌ Nom bo'sh bo'lishi mumkin emas"
    },
    "password_too_short": {
        "ru": "❌ Пароль должен быть минимум 4 символа",
        "uz": "❌ Parol kamida 4 ta belgidan iborat bo'lishi kerak"
    },

    "manager_details": {
        "ru": "👔 <b>Управление менеджером</b>\n\nИмя: <code>{username}</code>",
        "uz": "👔 <b>Menejer boshqaruvi</b>\n\nIsm: <code>{username}</code>"
    },
    "manager_added": {
        "ru": "✅ Менеджер <b>{username}</b> успешно добавлен!",
        "uz": "✅ <b>{username}</b> menejeri muvaffaqiyatli qo'shildi!"
    },
    "manager_renamed": {
        "ru": "✅ Имя менеджера <b>{username}</b> изменено на <b>{new_name}</b>!",
        "uz": "✅ <b>{username}</b> menejeri nomi <b>{new_name}</b> ga o'zgartirildi!"
    },
    "password_changed": {
        "ru": "✅ Пароль менеджера <b>{username}</b> успешно изменен!",
        "uz": "✅ <b>{username}</b> menejeri paroli muvaffaqiyatli o'zgartirildi!"
    },
    "manager_deleted": {
        "ru": "✅ Менеджер {username} удален",
        "uz": "✅ {username} menejeri o'chirildi"
    },
    "btn_try_again": {
        "ru": "🔄 Попробовать еще",
        "uz": "🔄 Yana urinish"
    },
    "login_cancelled": {
        "ru": "❌ Вход отменен. Выберите роль:",
        "uz": "❌ Kirish bekor qilindi. Rolni tanlang:"
    },

    # ── Attendance / Посещаемость
    "attendance_title": {
        "ru": "Посещаемость сотрудников",
        "uz": "Xodimlar davomati"
    },
    "attendance_summary": {
        "ru": "Всего: {total} | Пришло: {checked_in} | Ушло: {checked_out} | Не пришло: {not_arrived}",
        "uz": "Jami: {total} | Keldi: {checked_in} | Ketdi: {checked_out} | Kelmadi: {not_arrived}"
    },
    "attendance_stats": {
        "ru": "Присутствовало: {present} | Отсутствовало: {absent} | Приход: {checked_in} | Уход: {checked_out}",
        "uz": "Hozir: {present} | Kelmagan: {absent} | Keldi: {checked_in} | Ketdi: {checked_out}"
    },
    "attendance_history": {
        "ru": "История посещаемости",
        "uz": "Davomat tarixi"
    },
    "employee_list": {
        "ru": "Список сотрудников",
        "uz": "Xodimlar ro'yxati"
    },
    "recent_records": {
        "ru": "Последние записи",
        "uz": "So'nggi yozuvlar"
    },
    "no_records": {
        "ru": "Нет записей за выбранный период",
        "uz": "Bu davr uchun yozuvlar yo'q"
    },
    "checked_in": {
        "ru": "Пришел",
        "uz": "Keldi"
    },
    "checked_out": {
        "ru": "Ушел",
        "uz": "Ketdi"
    },
    "not_arrived": {
        "ru": "Не пришел",
        "uz": "Kelmadi"
    },
    "btn_check_in": {
        "ru": "🟢 Отметить приход",
        "uz": "🟢 Kelishni belgilash"
    },
    "btn_check_out": {
        "ru": "✅ Отметить уход",
        "uz": "✅ Ketishni belgilash"
    },
    "btn_view_history": {
        "ru": "📈 История",
        "uz": "📈 Tarix"
    },
    "btn_mark_absent": {
        "ru": "❌ Отметить отсутствие",
        "uz": "❌ Kelmagan deb belgilash"
    },
    "select_employee_checkin": {
        "ru": "Выберите сотрудника для отметки прихода",
        "uz": "Kelishni belgilash uchun xodimni tanlang"
    },
    "select_employee_checkout": {
        "ru": "Выберите сотрудника для отметки ухода",
        "uz": "Ketishni belgilash uchun xodimni tanlang"
    },
    "select_employee_absent": {
        "ru": "Выберите сотрудника для отметки отсутствия",
        "uz": "Kelmagan deb belgilash uchun xodimni tanlang"
    },
    "all_checked_in": {
        "ru": "Все сотрудники уже отмечены",
        "uz": "Barcha xodimlar allaqachon belgilangan"
    },
    "all_processed": {
        "ru": "Все сотрудники уже обработаны",
        "uz": "Barcha xodimlar allaqachon qayta ishlangan"
    },
    "no_one_to_checkout": {
        "ru": "Нет сотрудников для отметки ухода",
        "uz": "Ketishni belgilash uchun xodimlar yo'q"
    },
    "checkin_success": {
        "ru": "✅ {name} отмечен как пришедший",
        "uz": "✅ {name} keldi deb belgilandi"
    },
    "checkout_success": {
        "ru": "✅ {name} отмечен как ушедший",
        "uz": "✅ {name} ketdi deb belgilandi"
    },
    "checkout_error": {
        "ru": "❌ Нельзя отметить уход без прихода",
        "uz": "❌ Kirmasdan ketishni belgilash mumkin emas"
    },
    "absent_marked": {
        "ru": "❌ {name} отмечен как отсутствующий",
        "uz": "❌ {name} kelmagan deb belgilandi"
    },
    "head_only": {
        "ru": "Только Глава может выполнять это действие",
        "uz": "Bu amalni faqat Rahbar bajarishi mumkin"
    },
    "employee_not_found": {
        "ru": "Сотрудник не найден",
        "uz": "Xodim topilmadi"
    },

    # ── Simplified Attendance
    "tap_to_mark": {
        "ru": "Нажмите для отметки",
        "uz": "Belgilash uchun bosing"
    },
    "btn_history_short": {
        "ru": "📈 История",
        "uz": "📈 Tarix"
    },

    # ── Vehicle & Payment Types
    "vtype_sedan": {
        "ru": "Седан",
        "uz": "Sedan"
    },
    "vtype_suv": {
        "ru": "Джип/SUV",
        "uz": "Jeep/SUV"
    },
    "vtype_minivan": {
        "ru": "Минивэн",
        "uz": "Miniven"
    },
    "ptype_cash": {
        "ru": "Наличные",
        "uz": "Naqd"
    },
    "ptype_card": {
        "ru": "Карта",
        "uz": "Karta"
    },
    "ptype_transfer": {
        "ru": "Перевод",
        "uz": "O'tkazma"
    },
    "btn_refresh": {
        "ru": "🔄 Обновить",
        "uz": "🔄 Yangilash"
    },
    "btn_delete": {
        "ru": "🗑️ Удалить",
        "uz": "🗑️ O'chirish"
    },
    "btn_add_employee": {
        "ru": "➕ Добавить сотрудника",
        "uz": "➕ Xodim qo'shish"
    },
    "report_today": {
        "ru": "📅 Сегодня",
        "uz": "📅 Bugun"
    },
    "report_yesterday": {
        "ru": "📅 Вчера",
        "uz": "📅 Kecha"
    },
    "report_week": {
        "ru": "📊 Неделя",
        "uz": "📊 Hafta"
    },
    "report_month": {
        "ru": "📈 Месяц",
        "uz": "📈 Oy"
    },
    "report_custom": {
        "ru": "📆 Свой период",
        "uz": "📆 Boshqa davr"
    },
    "ask_start_date": {
        "ru": "📅 Введите начальную дату (ДД.ММ.ГГГГ):",
        "uz": "📅 Boshlanish sanasini kiriting (KK.OO.YYYY):"
    },
    "ask_end_date": {
        "ru": "📅 Введите конечную дату (ДД.ММ.ГГГГ):",
        "uz": "📅 Tugash sanasini kiriting (KK.OO.YYYY):"
    },
    "invalid_date": {
        "ru": "❌ Неверный формат даты. Используйте ДД.ММ.ГГГГ",
        "uz": "❌ Noto'g'ri sana formati. KK.OO.YYYY formatidan foydalaning"
    },
    "report_generating": {
        "ru": "⏳ Создаю отчет... Это может занять несколько секунд.",
        "uz": "⏳ Hisobot yaratilmoqda... Bu bir necha soniya olishi mumkin."
    },
    "report_ready": {
        "ru": "✅ Отчет готов!",
        "uz": "✅ Hisobot tayyor!"
    },
    "no_data_for_period": {
        "ru": "📊 Нет данных за выбранный период",
        "uz": "📊 Tanlangan davr uchun ma'lumot yo'q"
    },
    "select_date_range": {
        "ru": "📊 Выберите период для отчета:",
        "uz": "📊 Hisobot uchun davr tanlang:"
    },
    "order_created_success": {
        "ru": "✅ <b>Заказ #{order_id} создан!</b>\n\n🚗 {vtype}\n👤 {emp_name}\n💰 {total}",
        "uz": "✅ <b>#{order_id}-buyurtma yaratildi!</b>\n\n🚗 {vtype}\n👤 {emp_name}\n💰 {total}"
    },
    "select_services_prompt": {
        "ru": "🧽 <b>Выберите услуги:</b>\n\nНажимайте на услуги, затем 'Далее'",
        "uz": "🧽 <b>Xizmatlarni tanlang:</b>\n\nXizmatlarga bosing, keyin 'Keyingi'"
    },
    "select_at_least_one_service": {
        "ru": "⚠️ Выберите хотя бы одну услугу",
        "uz": "⚠️ Kamida bitta xizmatni tanlang"
    },
    "active_orders_title": {
        "ru": "Активные заказы",
        "uz": "Faol buyurtmalar"
    },
    "tap_to_complete": {
        "ru": "👇 Нажмите на номер заказа для завершения",
        "uz": "👇 Tugatish uchun buyurtma raqamini bosing"
    },

    # ── Managing Services
    "services_list": {
        "ru": "💰 <b>УСЛУГИ И ЦЕНЫ</b>\n\n{list}",
        "uz": "💰 <b>XIZMATLAR VA NARXLAR</b>\n\n{list}"
    },
    "services_empty": {
        "ru": "<b>Список пуст.</b>",
        "uz": "<b>Ro'yxat bo'sh.</b>"
    },
    "btn_add_service": {
        "ru": "➕ Добавить услугу",
        "uz": "➕ Xizmat qo'shish"
    },
    "del_service": {
        "ru": "Услуга удалена (скрыта).",
        "uz": "Xizmat o'chirildi (yashirildi)."
    },
    "service_delete_confirm": {
        "ru": "Удалить услугу <b>{name}</b>?\n\n⚠️ Это действие нельзя отменить.",
        "uz": "<b>{name}</b> xizmatini o'chirish?\n\n⚠️ Bu amalni qaytarib bo'lmaydi."
    },
    "ask_service_name": {
        "ru": "✍️ Введите название услуги (напр. 'Комплекс'):",
        "uz": "✍️ Xizmat nomini kiriting (masalan, 'Kompleks'):"
    },
    "ask_price_sedan": {
        "ru": "🪙 Введите цену для <b>Седанов</b> (число):",
        "uz": "🪙 <b>Sedanlar</b> uchun narxni kiriting (raqamda):"
    },
    "ask_price_suv": {
        "ru": "🪙 Введите цену для <b>Внедорожников (SUV)</b>:",
        "uz": "🪙 <b>Yo'ltanlamaslar (SUV)</b> uchun narxni kiriting:"
    },
    "ask_price_minivan": {
        "ru": "🪙 Введите цену для <b>Минивэнов</b>:",
        "uz": "🪙 <b>Minivenlar</b> uchun narxni kiriting:"
    },
    "error_nan": {
        "ru": "❌ Введите только число! Можно использовать пробелы, например 50 000.",
        "uz": "❌ Faqat raqam kiriting! Bo'shliqlardan foydalanish mumkin, masalan 50 000."
    },
    "service_added": {
        "ru": "✅ Услуга <b>{name}</b> успешно добавлена!",
        "uz": "✅ <b>{name}</b> xizmati muvaffaqiyatli qo'shildi!"
    },
    "service_cmds": {
        "ru": "\nКоманды:\n+ус Название — добавить\n-ус ID — удалить",
        "uz": "\nBuyruqlar:\n+ус Nomi — qo'shish\n-ус ID — o'chirish"
    },

    # ── Employees Management
    "employees_empty": {
        "ru": "👥 Нет активных сотрудников.",
        "uz": "👥 Faol xodimlar mavjud emas."
    },
    "employees_list": {
        "ru": "👥 <b>Список сотрудников:</b>\n\n{list}",
        "uz": "👥 <b>Xodimlar ro'yxati:</b>\n\n{list}"
    },
    "emp_info": {
        "ru": "👤 <b>{name}</b>\n┣ 📊 Выполнено: {orders}\n┣ 💰 Выручка: {revenue} sum\n┣ ⏱ Ср. время: {dur} мин.\n┗ 🏎 Статус: {status}\n\n",
        "uz": "👤 <b>{name}</b>\n┣ 📊 Bajarildi: {orders}\n┣ 💰 Tushum: {revenue} sum\n┣ ⏱ O'rtacha vaqt: {dur} daq.\n┗ 🏎 Holat: {status}\n\n"
    },
    "emp_free": {
        "ru": "🟢 Свободен",
        "uz": "🟢 Bo'sh"
    },
    "emp_busy": {
        "ru": "🔴 В работе: {cnt}",
        "uz": "🔴 Ishda: {cnt}"
    },
    "emp_add_error": {
        "ru": "❌ Ошибка добавления сотрудника. Попробуйте еще раз.",
        "uz": "❌ Xodim qo'shishda xatolik. Yana urinib ko'ring."
    },
    "ask_emp_name": {
        "ru": "✍️ Введите Имя сотрудника (будет видно клиентам и в отчетах):",
        "uz": "✍️ Xodimning ismini kiriting (mijozlarga va hisobotlarda ko'rinadi):"
    },
    "emp_exists": {
        "ru": "❌ Сотрудник с ID {id} уже существует.",
        "uz": "❌ {id} ID-li xodim allaqachon mavjud."
    },
    "emp_deleted": {
        "ru": "✅ Сотрудник удален (деактивирован).",
        "uz": "✅ Xodim o'chirildi (faolsizlantirildi)."
    },
    "emp_delete_confirm": {
        "ru": "Удалить сотрудника <b>{name}</b>?\n\n⚠️ Это действие нельзя отменить.",
        "uz": "<b>{name}</b> xodimini o'chirish?\n\n⚠️ Bu amalni qaytarib bo'lmaydi."
    },
    "emp_cmds": {
        "ru": "\nКоманды:\n+ Имя — добавить\n-ID — удалить",
        "uz": "\nBuyruqlar:\n+ Ism — qo'shish\n-ID — o'chirish"
    },
    "menu_emp_list": {
        "ru": "📋 Список",
        "uz": "📋 Ro'yxat"
    },
    "menu_emp_add": {
        "ru": "➕ Добавить",
        "uz": "➕ Qo'shish"
    },
    "menu_emp_rename": {
        "ru": "✏️ Изменить имя",
        "uz": "✏️ Ism o'zgartirish"
    },
    "menu_emp_delete": {
        "ru": "🗑 Удалить",
        "uz": "🗑 O'chirish"
    },
    "menu_emp_back": {
        "ru": "⬅️ Назад",
        "uz": "⬅️ Orqaga"
    },
    "emp_submenu_title": {
        "ru": "👥 <b>УПРАВЛЕНИЕ СОТРУДНИКАМИ</b>\n\nВыберите действие:",
        "uz": "👥 <b>XODIMLAR BOSHQARUVI</b>\n\nAmalni tanlang:"
    },

    # ── Buttons Common
    "btn_yes": {
        "ru": "✅ Да",
        "uz": "✅ Ha"
    },
    "btn_no": {
        "ru": "❌ Нет",
        "uz": "❌ Yo'q"
    },
    "emp_confirm_add": {
        "ru": "👤 <b>Добавить сотрудника?</b>\n\nИмя: <b>{name}</b>\n\nПодтвердите:",
        "uz": "👤 <b>Xodim qo'shish?</b>\n\nIsm: <b>{name}</b>\n\nTasdiqlang:"
    },
    "emp_added": {
        "ru": "✅ Сотрудник <b>{name}</b> добавлен!",
        "uz": "✅ <b>{name}</b> muvaffaqiyatli qo'shildi!"
    },
    "emp_add_cancelled": {
        "ru": "❌ Добавление отменено.",
        "uz": "❌ Qo'shish bekor qilindi."
    },
    "invalid_choice": {
        "ru": "❌ Неверный выбор. Попробуйте еще раз.",
        "uz": "❌ Noto'g'ri tanlov. Qayta urinib ko'ring."
    },
    "ask_emp_select_rename": {
        "ru": "✏️ Выберите сотрудника для переименования:",
        "uz": "✏️ Ism o'zgartirish uchun xodimni tanlang:"
    },
    "ask_emp_select_delete": {
        "ru": "🗑 Выберите сотрудника для удаления:",
        "uz": "🗑 O'chirish uchun xodimni tanlang:"
    },
    "ask_emp_new_name": {
        "ru": "✍️ Текущее имя: <b>{current}</b>\n\nВведите новое имя:",
        "uz": "✍️ Joriy ism: <b>{current}</b>\n\nYangi ism kiriting:"
    },
    "emp_renamed": {
        "ru": "✅ Имя сотрудника изменено на <b>{name}</b>!",
        "uz": "✅ Xodim ismi <b>{name}</b> ga o'zgartirildi!"
    },
    "emp_not_found": {
        "ru": "❌ Сотрудник не найден.",
        "uz": "❌ Xodim topilmadi."
    },

    # ── Notification alerts
    "notify_new_order": {
        "ru": "🚨 <b>Новый заказ назначен вам!</b>\n\n<b>ID:</b> <code>{id}</code>\n<b>Тип авто:</b> {vtype}\n<b>Сумма:</b> {total} sum\n\n📝 <b>Перейдите в меню 'Мои заказы', чтобы взять в работу.</b>",
        "uz": "🚨 <b>Sizga yangi buyurtma tayinlandi!</b>\n\n<b>ID:</b> <code>{id}</code>\n<b>Avto turi:</b> {vtype}\n<b>Summa:</b> {total} sum\n\n📝 <b>Ishni boshlash uchun 'Kutilayotganlar' menyusiga o'ting.</b>"
    },
    "notify_order_completed": {
        "ru": "✅ <b>Заказ #{id} завершен!</b>\n\n<b>Сотрудник:</b> {emp}\n<b>Сумма:</b> {total} sum\n<b>Начат:</b> {started}\n<b>Завершен:</b> {completed}",
        "uz": "✅ <b>#{id}-buyurtma bajarildi!</b>\n\n<b>Xodim:</b> {emp}\n<b>Summa:</b> {total} sum\n<b>Boshlandi:</b> {started}\n<b>Yakunlandi:</b> {completed}"
    },

    # ── Employee Orders Flow
    "ord_no_orders": {
        "ru": "📋 {title}: Нет заказов.",
        "uz": "📋 {title}: Buyurtmalar yo'q."
    },
    "ord_title_pending": {
        "ru": "ОЖИДАЮТ ВЫПОЛНЕНИЯ",
        "uz": "KUTILAYOTGAN BUYURTMALAR"
    },
    "ord_title_progress": {
        "ru": "В РАБОТЕ",
        "uz": "BAJARILAYOTGANLAR"
    },
    "ord_card_summary": {
        "ru": "🎯 <b>РАБОЧИЙ ЗАКАЗ #{id}</b>\n\n<b>Статус:</b> {status}\n<b>Авто:</b> {vtype} (Raqam: {car})\n<b>Оплата:</b> {ptype}\n<b>Сумма:</b> {total}\n\n<b>Услуги:</b>\n{srvs}",
        "uz": "🎯 <b>ISHDAGI BUYURTMA #{id}</b>\n\n<b>Holati:</b> {status}\n<b>Avto:</b> {vtype} (Raqam: {car})\n<b>To'lov:</b> {ptype}\n<b>Summa:</b> {total}\n\n<b>Xizmatlar:</b>\n{srvs}"
    },
    "btn_take_job": {
        "ru": "▶ Взять в работу",
        "uz": "▶ Ishni boshlash"
    },
    "btn_finish_job": {
        "ru": "✅ Завершить",
        "uz": "✅ Tugatish"
    },
    "completed_summary": {
        "ru": "✅ <b>Завершенные заказы</b>\n\nВы успешно выполнили {count} заказов.",
        "uz": "✅ <b>Bajarilgan buyurtmalar</b>\n\nSiz jami {count} ta buyurtma muvaffaqiyatli yakunladingiz."
    },
    "alert_taken": {
        "ru": "⚙️ Заказ взят в работу!",
        "uz": "⚙️ Buyurtma ish jarayoniga olindi!"
    },
    "alert_completed": {
        "ru": "✅ Заказ успешно завершен!",
        "uz": "✅ Buyurtma muvaffaqiyatli yakunlandi!"
    },

    # ── Report Generation
    "report_loading": {
        "ru": "⏳ Создаю отчет... Это может занять пару секунд.",
        "uz": "⏳ Hisobot yaratilmoqda... Bu bir necha soniya olishi mumkin."
    },
    "report_caption": {
        "ru": "📊 Полный отчет по сменам, заказам и сотрудникам.",
        "uz": "📊 Smenalar, buyurtmalar va xodimlar bo'yicha to'liq hisobot."
    },
    "report_error": {
        "ru": "❌ Ошибка генерации: {err}",
        "uz": "❌ Yaratishda xatolik: {err}"
    },

    # ── Manager Management (HEAD only)
    "managers_empty": {
        "ru": "<b>Нет менеджеров.</b>",
        "uz": "<b>Menejerlar yo'q.</b>"
    },
    "managers_list": {
        "ru": "👔 <b>МЕНЕДЖЕРЫ</b>\n\n<b>Выберите действие ниже. Для выбора менеджера вводите номер или имя.</b>",
        "uz": "👔 <b>MENEJERLAR</b>\n\n<b>Quyidagi amalni tanlang. Menejerni tanlash uchun raqam yoki ism kiriting.</b>"
    },
    "btn_add_manager": {
        "ru": "➕ Добавить менеджера",
        "uz": "➕ Menejer qo'shish"
    },
    "select_manager_for_rename": {
        "ru": "✏️ Введите номер или имя менеджера, которому нужно изменить имя:",
        "uz": "✏️ Ism o'zgartiradigan menejer raqami yoki ismini kiriting:"
    },
    "select_manager_for_password": {
        "ru": "🔑 Введите номер или имя менеджера, которому нужно сменить пароль:",
        "uz": "🔑 Parolni o'zgartiradigan menejer raqami yoki ismini kiriting:"
    },
    "select_manager_for_delete": {
        "ru": "❌ Введите номер или имя менеджера, которого нужно удалить:",
        "uz": "❌ O'chiriladigan menejer raqami yoki ismini kiriting:"
    },
    "manager_exists": {
        "ru": "❌ Менеджер с таким именем уже существует.",
        "uz": "❌ Bunday ismli menejer allaqachon mavjud."
    },
    "manager_not_found": {
        "ru": "❌ Менеджер не найден. Введите номер или имя из списка.",
        "uz": "❌ Menejer topilmadi. Ro'yxatdan raqam yoki ism kiriting."
    },
    "manager_action_cancelled": {
        "ru": "❌ Действие отменено.",
        "uz": "❌ Amal bekor qilindi."
    },
    "manager_delete_confirm": {
        "ru": "Удалить менеджера <b>{username}</b>? Это действие нельзя отменить.",
        "uz": "<b>{username}</b> menejeri o'chirilsinmi? Bu amalni qaytarib bo'lmaydi."
    },
    "btn_confirm_delete": {
        "ru": "✅ Да, удалить",
        "uz": "✅ Ha, o'chirish"
    },
    "mgr_rename": {
        "ru": "✏️ Переименовать",
        "uz": "✏️ Nomini o'zgartirish"
    },
    "mgr_change_password": {
        "ru": "🔑 Сменить пароль",
        "uz": "🔑 Parolni o'zgartirish"
    },
    "mgr_delete": {
        "ru": "❌ Удалить",
        "uz": "❌ O'chirish"
    },
    "ask_manager_username": {
        "ru": "➕ Введите имя нового менеджера:",
        "uz": "➕ Yangi menejer ismini kiriting:"
    },
    "ask_manager_password": {
        "ru": "🔑 Введите пароль для менеджера:",
        "uz": "🔑 Menejer parolini kiriting:"
    },
    "ask_new_name": {
        "ru": "✍️ Введите новое имя:",
        "uz": "✍️ Yangi nom kiriting:"
    },
    "ask_new_password": {
        "ru": "🔑 Введите новый пароль:",
        "uz": "🔑 Yangi parol kiriting:"
    },
    "invalid_username": {
        "ru": "❌ Имя должно быть от 2 до 64 символов.",
        "uz": "❌ Ism 2 dan 64 gacha belgidan iborat bo'lishi kerak."
    },
    "select_manager_account": {
        "ru": "👔 <b>ВЫБЕРИТЕ СВОЁ ИМЯ</b>\n\n<b>Нажмите на своё имя:</b>",
        "uz": "👔 <b>ISMINGIZNI TANLANG</b>\n\n<b>O'z ismingizni bosing:</b>"
    },
    "no_managers_for_login": {
        "ru": "❌ Пока нет добавленных менеджеров. Обратитесь к главе.",
        "uz": "❌ Hali menejerlar qo'shilmagan. Rahbarga murojaat qiling."
    },
    "invalid_name": {
        "ru": "❌ Имя не может быть пустым",
        "uz": "❌ Nom bo'sh bo'lishi mumkin emas"
    },
    "password_too_short": {
        "ru": "❌ Пароль должен быть минимум 4 символа",
        "uz": "❌ Parol kamida 4 ta belgidan iborat bo'lishi kerak"
    },

    "manager_details": {
        "ru": "👔 <b>Управление менеджером</b>\n\nИмя: <code>{username}</code>",
        "uz": "👔 <b>Menejer boshqaruvi</b>\n\nIsm: <code>{username}</code>"
    },
    "manager_added": {
        "ru": "✅ Менеджер <b>{username}</b> успешно добавлен!",
        "uz": "✅ <b>{username}</b> menejeri muvaffaqiyatli qo'shildi!"
    },
    "manager_renamed": {
        "ru": "✅ Имя менеджера <b>{username}</b> изменено на <b>{new_name}</b>!",
        "uz": "✅ <b>{username}</b> menejeri nomi <b>{new_name}</b> ga o'zgartirildi!"
    },
    "password_changed": {
        "ru": "✅ Пароль менеджера <b>{username}</b> успешно изменен!",
        "uz": "✅ <b>{username}</b> menejeri paroli muvaffaqiyatli o'zgartirildi!"
    },
    "manager_deleted": {
        "ru": "✅ Менеджер {username} удален",
        "uz": "✅ {username} menejeri o'chirildi"
    },
    "btn_try_again": {
        "ru": "🔄 Попробовать еще",
        "uz": "🔄 Yana urinish"
    },
    "login_cancelled": {
        "ru": "❌ Вход отменен. Выберите роль:",
        "uz": "❌ Kirish bekor qilindi. Rolni tanlang:"
    },

    # ── Attendance / Посещаемость
    "attendance_title": {
        "ru": "Посещаемость сотрудников",
        "uz": "Xodimlar davomati"
    },
    "attendance_summary": {
        "ru": "Всего: {total} | Пришло: {checked_in} | Ушло: {checked_out} | Не пришло: {not_arrived}",
        "uz": "Jami: {total} | Keldi: {checked_in} | Ketdi: {checked_out} | Kelmadi: {not_arrived}"
    },
    "attendance_stats": {
        "ru": "Присутствовало: {present} | Отсутствовало: {absent} | Приход: {checked_in} | Уход: {checked_out}",
        "uz": "Hozir: {present} | Kelmagan: {absent} | Keldi: {checked_in} | Ketdi: {checked_out}"
    },
    "attendance_history": {
        "ru": "История посещаемости",
        "uz": "Davomat tarixi"
    },
    "employee_list": {
        "ru": "Список сотрудников",
        "uz": "Xodimlar ro'yxati"
    },
    "recent_records": {
        "ru": "Последние записи",
        "uz": "So'nggi yozuvlar"
    },
    "no_records": {
        "ru": "Нет записей за выбранный период",
        "uz": "Bu davr uchun yozuvlar yo'q"
    },
    "checked_in": {
        "ru": "Пришел",
        "uz": "Keldi"
    },
    "checked_out": {
        "ru": "Ушел",
        "uz": "Ketdi"
    },
    "not_arrived": {
        "ru": "Не пришел",
        "uz": "Kelmadi"
    },
    "btn_check_in": {
        "ru": "🟢 Отметить приход",
        "uz": "🟢 Kelishni belgilash"
    },
    "btn_check_out": {
        "ru": "✅ Отметить уход",
        "uz": "✅ Ketishni belgilash"
    },
    "btn_view_history": {
        "ru": "📈 История",
        "uz": "📈 Tarix"
    },
    "btn_mark_absent": {
        "ru": "❌ Отметить отсутствие",
        "uz": "❌ Kelmagan deb belgilash"
    },
    "select_employee_checkin": {
        "ru": "Выберите сотрудника для отметки прихода",
        "uz": "Kelishni belgilash uchun xodimni tanlang"
    },
    "select_employee_checkout": {
        "ru": "Выберите сотрудника для отметки ухода",
        "uz": "Ketishni belgilash uchun xodimni tanlang"
    },
    "select_employee_absent": {
        "ru": "Выберите сотрудника для отметки отсутствия",
        "uz": "Kelmagan deb belgilash uchun xodimni tanlang"
    },
    "all_checked_in": {
        "ru": "Все сотрудники уже отмечены",
        "uz": "Barcha xodimlar allaqachon belgilangan"
    },
    "all_processed": {
        "ru": "Все сотрудники уже обработаны",
        "uz": "Barcha xodimlar allaqachon qayta ishlangan"
    },
    "no_one_to_checkout": {
        "ru": "Нет сотрудников для отметки ухода",
        "uz": "Ketishni belgilash uchun xodimlar yo'q"
    },
    "checkin_success": {
        "ru": "✅ {name} отмечен как пришедший",
        "uz": "✅ {name} keldi deb belgilandi"
    },
    "checkout_success": {
        "ru": "✅ {name} отмечен как ушедший",
        "uz": "✅ {name} ketdi deb belgilandi"
    },
    "checkout_error": {
        "ru": "❌ Нельзя отметить уход без прихода",
        "uz": "❌ Kirmasdan ketishni belgilash mumkin emas"
    },
    "absent_marked": {
        "ru": "❌ {name} отмечен как отсутствующий",
        "uz": "❌ {name} kelmagan deb belgilandi"
    },
    "head_only": {
        "ru": "Только Глава может выполнять это действие",
        "uz": "Bu amalni faqat Rahbar bajarishi mumkin"
    },
    "employee_not_found": {
        "ru": "Сотрудник не найден",
        "uz": "Xodim topilmadi"
    },

    # ── Simplified Attendance
    "tap_to_mark": {
        "ru": "Нажмите для отметки",
        "uz": "Belgilash uchun bosing"
    },
    "btn_history_short": {
        "ru": "📈 История",
        "uz": "📈 Tarix"
    },

    # ── Vehicle & Payment Types
    "vtype_sedan": {
        "ru": "Седан",
        "uz": "Sedan"
    },
    "vtype_suv": {
        "ru": "Джип/SUV",
        "uz": "Jeep/SUV"
    },
    "vtype_minivan": {
        "ru": "Минивэн",
        "uz": "Miniven"
    },
    "ptype_cash": {
        "ru": "Наличные",
        "uz": "Naqd"
    },
    "ptype_card": {
        "ru": "Карта",
        "uz": "Karta"
    },
    "ptype_transfer": {
        "ru": "Перевод",
        "uz": "O'tkazma"
    },
    "btn_refresh": {
        "ru": "🔄 Обновить",
        "uz": "🔄 Yangilash"
    },
    "btn_delete": {
        "ru": "🗑️ Удалить",
        "uz": "🗑️ O'chirish"
    },
    "btn_add_employee": {
        "ru": "➕ Добавить сотрудника",
        "uz": "➕ Xodim qo'shish"
    },
    "report_today": {
        "ru": "📅 Сегодня",
        "uz": "📅 Bugun"
    },
    "report_yesterday": {
        "ru": "📅 Вчера",
        "uz": "📅 Kecha"
    },
    "report_week": {
        "ru": "📊 Неделя",
        "uz": "📊 Hafta"
    },
    "report_month": {
        "ru": "📈 Месяц",
        "uz": "📈 Oy"
    },
    "report_custom": {
        "ru": "📆 Свой период",
        "uz": "📆 Boshqa davr"
    },
    "ask_start_date": {
        "ru": "📅 Введите начальную дату (ДД.ММ.ГГГГ):",
        "uz": "📅 Boshlanish sanasini kiriting (KK.OO.YYYY):"
    },
    "ask_end_date": {
        "ru": "📅 Введите конечную дату (ДД.ММ.ГГГГ):",
        "uz": "📅 Tugash sanasini kiriting (KK.OO.YYYY):"
    },
    "invalid_date": {
        "ru": "❌ Неверный формат даты. Используйте ДД.ММ.ГГГГ",
        "uz": "❌ Noto'g'ri sana formati. KK.OO.YYYY formatidan foydalaning"
    },
    "report_generating": {
        "ru": "⏳ Создаю отчет... Это может занять несколько секунд.",
        "uz": "⏳ Hisobot yaratilmoqda... Bu bir necha soniya olishi mumkin."
    },
    "report_ready": {
        "ru": "✅ Отчет готов!",
        "uz": "✅ Hisobot tayyor!"
    },
    "no_data_for_period": {
        "ru": "📊 Нет данных за выбранный период",
        "uz": "📊 Tanlangan davr uchun ma'lumot yo'q"
    },
    "select_date_range": {
        "ru": "📊 Выберите период для отчета:",
        "uz": "📊 Hisobot uchun davr tanlang:"
    },
    "order_created_success": {
        "ru": "✅ <b>Заказ #{order_id} создан!</b>\n\n🚗 {vtype}\n👤 {emp_name}\n💰 {total}",
        "uz": "✅ <b>#{order_id}-buyurtma yaratildi!</b>\n\n🚗 {vtype}\n👤 {emp_name}\n💰 {total}"
    },
    "select_services_prompt": {
        "ru": "🧽 <b>Выберите услуги:</b>\n\nНажимайте на услуги, затем 'Далее'",
        "uz": "🧽 <b>Xizmatlarni tanlang:</b>\n\nXizmatlarga bosing, keyin 'Keyingi'"
    },
    "select_at_least_one_service": {
        "ru": "⚠️ Выберите хотя бы одну услугу",
        "uz": "⚠️ Kamida bitta xizmatni tanlang"
    },
    "active_orders_title": {
        "ru": "Активные заказы",
        "uz": "Faol buyurtmalar"
    },
    "tap_to_complete": {
        "ru": "👇 Нажмите на номер заказа для завершения",
        "uz": "👇 Tugatish uchun buyurtma raqamini bosing"
    },

    # ── Managing Services
    "services_list": {
        "ru": "💰 <b>УСЛУГИ И ЦЕНЫ</b>\n\n{list}",
        "uz": "💰 <b>XIZMATLAR VA NARXLAR</b>\n\n{list}"
    },
    "services_empty": {
        "ru": "<b>Список пуст.</b>",
        "uz": "<b>Ro'yxat bo'sh.</b>"
    },
    "btn_add_service": {
        "ru": "➕ Добавить услугу",
        "uz": "➕ Xizmat qo'shish"
    },
    "del_service": {
        "ru": "Услуга удалена (скрыта).",
        "uz": "Xizmat o'chirildi (yashirildi)."
    },
    "service_delete_confirm": {
        "ru": "Удалить услугу <b>{name}</b>?\n\n⚠️ Это действие нельзя отменить.",
        "uz": "<b>{name}</b> xizmatini o'chirish?\n\n⚠️ Bu amalni qaytarib bo'lmaydi."
    },
    "ask_service_name": {
        "ru": "✍️ Введите название услуги (напр. 'Комплекс'):",
        "uz": "✍️ Xizmat nomini kiriting (masalan, 'Kompleks'):"
    },
    "ask_price_sedan": {
        "ru": "🪙 Введите цену для <b>Седанов</b> (число):",
        "uz": "🪙 <b>Sedanlar</b> uchun narxni kiriting (raqamda):"
    },
    "ask_price_suv": {
        "ru": "🪙 Введите цену для <b>Внедорожников (SUV)</b>:",
        "uz": "🪙 <b>Yo'ltanlamaslar (SUV)</b> uchun narxni kiriting:"
    },
    "ask_price_minivan": {
        "ru": "🪙 Введите цену для <b>Минивэнов</b>:",
        "uz": "🪙 <b>Minivenlar</b> uchun narxni kiriting:"
    },
    "error_nan": {
        "ru": "❌ Введите только число! Можно использовать пробелы, например 50 000.",
        "uz": "❌ Faqat raqam kiriting! Bo'shliqlardan foydalanish mumkin, masalan 50 000."
    },
    "service_added": {
        "ru": "✅ Услуга <b>{name}</b> успешно добавлена!",
        "uz": "✅ <b>{name}</b> xizmati muvaffaqiyatli qo'shildi!"
    },
    "service_cmds": {
        "ru": "\nКоманды:\n+ус Название — добавить\n-ус ID — удалить",
        "uz": "\nBuyruqlar:\n+ус Nomi — qo'shish\n-ус ID — o'chirish"
    },

    # ── Employees Management
    "employees_empty": {
        "ru": "👥 Нет активных сотрудников.",
        "uz": "👥 Faol xodimlar mavjud emas."
    },
    "employees_list": {
        "ru": "👥 <b>Список сотрудников:</b>\n\n{list}",
        "uz": "👥 <b>Xodimlar ro'yxati:</b>\n\n{list}"
    },
    "emp_info": {
        "ru": "👤 <b>{name}</b>\n┣ 📊 Выполнено: {orders}\n┣ 💰 Выручка: {revenue} sum\n┣ ⏱ Ср. время: {dur} мин.\n┗ 🏎 Статус: {status}\n\n",
        "uz": "👤 <b>{name}</b>\n┣ 📊 Bajarildi: {orders}\n┣ 💰 Tushum: {revenue} sum\n┣ ⏱ O'rtacha vaqt: {dur} daq.\n┗ 🏎 Holat: {status}\n\n"
    },
    "emp_free": {
        "ru": "🟢 Свободен",
        "uz": "🟢 Bo'sh"
    },
    "emp_busy": {
        "ru": "🔴 В работе: {cnt}",
        "uz": "🔴 Ishda: {cnt}"
    },
    "emp_add_error": {
        "ru": "❌ Ошибка добавления сотрудника. Попробуйте еще раз.",
        "uz": "❌ Xodim qo'shishda xatolik. Yana urinib ko'ring."
    },
    "ask_emp_name": {
        "ru": "✍️ Введите Имя сотрудника (будет видно клиентам и в отчетах):",
        "uz": "✍️ Xodimning ismini kiriting (mijozlarga va hisobotlarda ko'rinadi):"
    },
    "emp_exists": {
        "ru": "❌ Сотрудник с ID {id} уже существует.",
        "uz": "❌ {id} ID-li xodim allaqachon mavjud."
    },
    "emp_deleted": {
        "ru": "✅ Сотрудник удален (деактивирован).",
        "uz": "✅ Xodim o'chirildi (faolsizlantirildi)."
    },
    "emp_delete_confirm": {
        "ru": "Удалить сотрудника <b>{name}</b>?\n\n⚠️ Это действие нельзя отменить.",
        "uz": "<b>{name}</b> xodimini o'chirish?\n\n⚠️ Bu amalni qaytarib bo'lmaydi."
    },
    "emp_cmds": {
        "ru": "\nКоманды:\n+ Имя — добавить\n-ID — удалить",
        "uz": "\nBuyruqlar:\n+ Ism — qo'shish\n-ID — o'chirish"
    },
    "menu_emp_list": {
        "ru": "📋 Список",
        "uz": "📋 Ro'yxat"
    },
    "menu_emp_add": {
        "ru": "➕ Добавить",
        "uz": "➕ Qo'shish"
    },
    "menu_emp_rename": {
        "ru": "✏️ Изменить имя",
        "uz": "✏️ Ism o'zgartirish"
    },
    "menu_emp_delete": {
        "ru": "🗑 Удалить",
        "uz": "🗑 O'chirish"
    },
    "menu_emp_back": {
        "ru": "⬅️ Назад",
        "uz": "⬅️ Orqaga"
    },
    "emp_submenu_title": {
        "ru": "👥 <b>УПРАВЛЕНИЕ СОТРУДНИКАМИ</b>\n\nВыберите действие:",
        "uz": "👥 <b>XODIMLAR BOSHQARUVI</b>\n\nAmalni tanlang:"
    },

    # ── Buttons Common
    "btn_yes": {
        "ru": "✅ Да",
        "uz": "✅ Ha"
    },
    "btn_no": {
        "ru": "❌ Нет",
        "uz": "❌ Yo'q"
    },
    "emp_confirm_add": {
        "ru": "👤 <b>Добавить сотрудника?</b>\n\nИмя: <b>{name}</b>\n\nПодтвердите:",
        "uz": "👤 <b>Xodim qo'shish?</b>\n\nIsm: <b>{name}</b>\n\nTasdiqlang:"
    },
    "emp_added": {
        "ru": "✅ Сотрудник <b>{name}</b> добавлен!",
        "uz": "✅ <b>{name}</b> muvaffaqiyatli qo'shildi!"
    },
    "emp_add_cancelled": {
        "ru": "❌ Добавление отменено.",
        "uz": "❌ Qo'shish bekor qilindi."
    },
    "invalid_choice": {
        "ru": "❌ Неверный выбор. Попробуйте еще раз.",
        "uz": "❌ Noto'g'ri tanlov. Qayta urinib ko'ring."
    },
    "ask_emp_select_rename": {
        "ru": "✏️ Выберите сотрудника для переименования:",
        "uz": "✏️ Ism o'zgartirish uchun xodimni tanlang:"
    },
    "ask_emp_select_delete": {
        "ru": "🗑 Выберите сотрудника для удаления:",
        "uz": "🗑 O'chirish uchun xodimni tanlang:"
    },
    "ask_emp_new_name": {
        "ru": "✍️ Текущее имя: <b>{current}</b>\n\nВведите новое имя:",
        "uz": "✍️ Joriy ism: <b>{current}</b>\n\nYangi ism kiriting:"
    },
    "emp_renamed": {
        "ru": "✅ Имя сотрудника изменено на <b>{name}</b>!",
        "uz": "✅ Xodim ismi <b>{name}</b> ga o'zgartirildi!"
    },
    "emp_not_found": {
        "ru": "❌ Сотрудник не найден.",
        "uz": "❌ Xodim topilmadi."
    },

    # ── Notification alerts
    "notify_new_order": {
        "ru": "🚨 <b>Новый заказ назначен вам!</b>\n\n<b>ID:</b> <code>{id}</code>\n<b>Тип авто:</b> {vtype}\n<b>Сумма:</b> {total} sum\n\n📝 <b>Перейдите в меню 'Мои заказы', чтобы взять в работу.</b>",
        "uz": "🚨 <b>Sizga yangi buyurtma tayinlandi!</b>\n\n<b>ID:</b> <code>{id}</code>\n<b>Avto turi:</b> {vtype}\n<b>Summa:</b> {total} sum\n\n📝 <b>Ishni boshlash uchun 'Kutilayotganlar' menyusiga o'ting.</b>"
    },
    "notify_order_completed": {
        "ru": "✅ <b>Заказ #{id} завершен!</b>\n\n<b>Сотрудник:</b> {emp}\n<b>Сумма:</b> {total} sum\n<b>Начат:</b> {started}\n<b>Завершен:</b> {completed}",
        "uz": "✅ <b>#{id}-buyurtma bajarildi!</b>\n\n<b>Xodim:</b> {emp}\n<b>Summa:</b> {total} sum\n<b>Boshlandi:</b> {started}\n<b>Yakunlandi:</b> {completed}"
    },

    # ── Employee Orders Flow
    "ord_no_orders": {
        "ru": "📋 {title}: Нет заказов.",
        "uz": "📋 {title}: Buyurtmalar yo'q."
    },
    "ord_title_pending": {
        "ru": "ОЖИДАЮТ ВЫПОЛНЕНИЯ",
        "uz": "KUTILAYOTGAN BUYURTMALAR"
    },
    "ord_title_progress": {
        "ru": "В РАБОТЕ",
        "uz": "BAJARILAYOTGANLAR"
    },
    "ord_card_summary": {
        "ru": "🎯 <b>РАБОЧИЙ ЗАКАЗ #{id}</b>\n\n<b>Статус:</b> {status}\n<b>Авто:</b> {vtype} (Raqam: {car})\n<b>Оплата:</b> {ptype}\n<b>Сумма:</b> {total}\n\n<b>Услуги:</b>\n{srvs}",
        "uz": "🎯 <b>ISHDAGI BUYURTMA #{id}</b>\n\n<b>Holati:</b> {status}\n<b>Avto:</b> {vtype} (Raqam: {car})\n<b>To'lov:</b> {ptype}\n<b>Summa:</b> {total}\n\n<b>Xizmatlar:</b>\n{srvs}"
    },
    "btn_take_job": {
        "ru": "▶ Взять в работу",
        "uz": "▶ Ishni boshlash"
    },
    "btn_finish_job": {
        "ru": "✅ Завершить",
        "uz": "✅ Tugatish"
    },
    "completed_summary": {
        "ru": "✅ <b>Завершенные заказы</b>\n\nВы успешно выполнили {count} заказов.",
        "uz": "✅ <b>Bajarilgan buyurtmalar</b>\n\nSiz jami {count} ta buyurtma muvaffaqiyatli yakunladingiz."
    },
    "alert_taken": {
        "ru": "⚙️ Заказ взят в работу!",
        "uz": "⚙️ Buyurtma ish jarayoniga olindi!"
    },
    "alert_completed": {
        "ru": "✅ Заказ успешно завершен!",
        "uz": "✅ Buyurtma muvaffaqiyatli yakunlandi!"
    },

    # ── Report Generation
    "report_loading": {
        "ru": "⏳ Создаю отчет... Это может занять пару секунд.",
        "uz": "⏳ Hisobot yaratilmoqda... Bu bir necha soniya olishi mumkin."
    },
    "report_caption": {
        "ru": "📊 Полный отчет по сменам, заказам и сотрудникам.",
        "uz": "📊 Smenalar, buyurtmalar va xodimlar bo'yicha to'liq hisobot."
    },
    "report_error": {
        "ru": "❌ Ошибка генерации: {err}",
        "uz": "❌ Yaratishda xatolik: {err}"
    },

    # ── Manager Management (HEAD only)
    "managers_empty": {
        "ru": "<b>Нет менеджеров.</b>",
        "uz": "<b>Menejerlar yo'q.</b>"
    },
    "managers_list": {
        "ru": "👔 <b>МЕНЕДЖЕРЫ</b>\n\n<b>Выберите действие ниже. Для выбора менеджера вводите номер или имя.</b>",
        "uz": "👔 <b>MENEJERLAR</b>\n\n<b>Quyidagi amalni tanlang. Menejerni tanlash uchun raqam yoki ism kiriting.</b>"
    },
    "btn_add_manager": {
        "ru": "➕ Добавить менеджера",
        "uz": "➕ Menejer qo'shish"
    },
    "select_manager_for_rename": {
        "ru": "✏️ Введите номер или имя менеджера, которому нужно изменить имя:",
        "uz": "✏️ Ism o'zgartiradigan menejer raqami yoki ismini kiriting:"
    },
    "select_manager_for_password": {
        "ru": "🔑 Введите номер или имя менеджера, которому нужно сменить пароль:",
        "uz": "🔑 Parolni o'zgartiradigan menejer raqami yoki ismini kiriting:"
    },
    "select_manager_for_delete": {
        "ru": "❌ Введите номер или имя менеджера, которого нужно удалить:",
        "uz": "❌ O'chiriladigan menejer raqami yoki ismini kiriting:"
    },
    "manager_exists": {
        "ru": "❌ Менеджер с таким именем уже существует.",
        "uz": "❌ Bunday ismli menejer allaqachon mavjud."
    },
    "manager_not_found": {
        "ru": "❌ Менеджер не найден. Введите номер или имя из списка.",
        "uz": "❌ Menejer topilmadi. Ro'yxatdan raqam yoki ism kiriting."
    },
    "manager_action_cancelled": {
        "ru": "❌ Действие отменено.",
        "uz": "❌ Amal bekor qilindi."
    },
    "manager_delete_confirm": {
        "ru": "Удалить менеджера <b>{username}</b>? Это действие нельзя отменить.",
        "uz": "<b>{username}</b> menejeri o'chirilsinmi? Bu amalni qaytarib bo'lmaydi."
    },
    "btn_confirm_delete": {
        "ru": "✅ Да, удалить",
        "uz": "✅ Ha, o'chirish"
    },
    "mgr_rename": {
        "ru": "✏️ Переименовать",
        "uz": "✏️ Nomini o'zgartirish"
    },
    "mgr_change_password": {
        "ru": "🔑 Сменить пароль",
        "uz": "🔑 Parolni o'zgartirish"
    },
    "mgr_delete": {
        "ru": "❌ Удалить",
        "uz": "❌ O'chirish"
    },
    "ask_manager_username": {
        "ru": "➕ Введите имя нового менеджера:",
        "uz": "➕ Yangi menejer ismini kiriting:"
    },
    "ask_manager_password": {
        "ru": "🔑 Введите пароль для менеджера:",
        "uz": "🔑 Menejer parolini kiriting:"
    },
    "ask_new_name": {
        "ru": "✍️ Введите новое имя:",
        "uz": "✍️ Yangi nom kiriting:"
    },
    "ask_new_password": {
        "ru": "🔑 Введите новый пароль:",
        "uz": "🔑 Yangi parol kiriting:"
    },
    "invalid_username": {
        "ru": "❌ Имя должно быть от 2 до 64 символов.",
        "uz": "❌ Ism 2 dan 64 gacha belgidan iborat bo'lishi kerak."
    },
    "select_manager_account": {
        "ru": "👔 <b>ВЫБЕРИТЕ СВОЁ ИМЯ</b>\n\n<b>Нажмите на своё имя:</b>",
        "uz": "👔 <b>ISMINGIZNI TANLANG</b>\n\n<b>O'z ismingizni bosing:</b>"
    },
    "no_managers_for_login": {
        "ru": "❌ Пока нет добавленных менеджеров. Обратитесь к главе.",
        "uz": "❌ Hali menejerlar qo'shilmagan. Rahbarga murojaat qiling."
    },
    "invalid_name": {
        "ru": "❌ Имя не может быть пустым",
        "uz": "❌ Nom bo'sh bo'lishi mumkin emas"
    },
    "password_too_short": {
        "ru": "❌ Пароль должен быть минимум 4 символа",
        "uz": "❌ Parol kamida 4 ta belgidan iborat bo'lishi kerak"
    },

    "manager_details": {
        "ru": "👔 <b>Управление менеджером</b>\n\nИмя: <code>{username}</code>",
        "uz": "👔 <b>Menejer boshqaruvi</b>\n\nIsm: <code>{username}</code>"
    },
    "manager_added": {
        "ru": "✅ Менеджер <b>{username}</b> успешно добавлен!",
        "uz": "✅ <b>{username}</b> menejeri muvaffaqiyatli qo'shildi!"
    },
    "manager_renamed": {
        "ru": "✅ Имя менеджера <b>{username}</b> изменено на <b>{new_name}</b>!",
        "uz": "✅ <b>{username}</b> menejeri nomi <b>{new_name}</b> ga o'zgartirildi!"
    },
    "password_changed": {
        "ru": "✅ Пароль менеджера <b>{username}</b> успешно изменен!",
        "uz": "✅ <b>{username}</b> menejeri paroli muvaffaqiyatli o'zgartirildi!"
    },
    "manager_deleted": {
        "ru": "✅ Менеджер {username} удален",
        "uz": "✅ {username} menejeri o'chirildi"
    },
    "btn_try_again": {
        "ru": "🔄 Попробовать еще",
        "uz": "🔄 Yana urinish"
    },
    "login_cancelled": {
        "ru": "❌ Вход отменен. Выберите роль:",
        "uz": "❌ Kirish bekor qilindi. Rolni tanlang:"
    },

    # ── Attendance / Посещаемость
    "attendance_title": {
        "ru": "Посещаемость сотрудников",
        "uz": "Xodimlar davomati"
    },
    "attendance_summary": {
        "ru": "Всего: {total} | Пришло: {checked_in} | Ушло: {checked_out} | Не пришло: {not_arrived}",
        "uz": "Jami: {total} | Keldi: {checked_in} | Ketdi: {checked_out} | Kelmadi: {not_arrived}"
    },
    "attendance_stats": {
        "ru": "Присутствовало: {present} | Отсутствовало: {absent} | Приход: {checked_in} | Уход: {checked_out}",
        "uz": "Hozir: {present} | Kelmagan: {absent} | Keldi: {checked_in} | Ketdi: {checked_out}"
    },
    "attendance_history": {
        "ru": "История посещаемости",
        "uz": "Davomat tarixi"
    },
    "employee_list": {
        "ru": "Список сотрудников",
        "uz": "Xodimlar ro'yxati"
    },
    "recent_records": {
        "ru": "Последние записи",
        "uz": "So'nggi yozuvlar"
    },
    "no_records": {
        "ru": "Нет записей за выбранный период",
        "uz": "Bu davr uchun yozuvlar yo'q"
    },
    "checked_in": {
        "ru": "Пришел",
        "uz": "Keldi"
    },
    "checked_out": {
        "ru": "Ушел",
        "uz": "Ketdi"
    },
    "not_arrived": {
        "ru": "Не пришел",
        "uz": "Kelmadi"
    },
    "btn_check_in": {
        "ru": "🟢 Отметить приход",
        "uz": "🟢 Kelishni belgilash"
    },
    "btn_check_out": {
        "ru": "✅ Отметить уход",
        "uz": "✅ Ketishni belgilash"
    },
    "btn_view_history": {
        "ru": "📈 История",
        "uz": "📈 Tarix"
    },
    "btn_mark_absent": {
        "ru": "❌ Отметить отсутствие",
        "uz": "❌ Kelmagan deb belgilash"
    },
    "select_employee_checkin": {
        "ru": "Выберите сотрудника для отметки прихода",
        "uz": "Kelishni belgilash uchun xodimni tanlang"
    },
    "select_employee_checkout": {
        "ru": "Выберите сотрудника для отметки ухода",
        "uz": "Ketishni belgilash uchun xodimni tanlang"
    },
    "select_employee_absent": {
        "ru": "Выберите сотрудника для отметки отсутствия",
        "uz": "Kelmagan deb belgilash uchun xodimni tanlang"
    },
    "all_checked_in": {
        "ru": "Все сотрудники уже отмечены",
        "uz": "Barcha xodimlar allaqachon belgilangan"
    },
    "all_processed": {
        "ru": "Все сотрудники уже обработаны",
        "uz": "Barcha xodimlar allaqachon qayta ishlangan"
    },
    "no_one_to_checkout": {
        "ru": "Нет сотрудников для отметки ухода",
        "uz": "Ketishni belgilash uchun xodimlar yo'q"
    },
    "checkin_success": {
        "ru": "✅ {name} отмечен как пришедший",
        "uz": "✅ {name} keldi deb belgilandi"
    },
    "checkout_success": {
        "ru": "✅ {name} отмечен как ушедший",
        "uz": "✅ {name} ketdi deb belgilandi"
    },
    "checkout_error": {
        "ru": "❌ Нельзя отметить уход без прихода",
        "uz": "❌ Kirmasdan ketishni belgilash mumkin emas"
    },
    "absent_marked": {
        "ru": "❌ {name} отмечен как отсутствующий",
        "uz": "❌ {name} kelmagan deb belgilandi"
    },
    "head_only": {
        "ru": "Только Глава может выполнять это действие",
        "uz": "Bu amalni faqat Rahbar bajarishi mumkin"
    },
    "employee_not_found": {
        "ru": "Сотрудник не найден",
        "uz": "Xodim topilmadi"
    },

    # ── Simplified Attendance
    "tap_to_mark": {
        "ru": "Нажмите для отметки",
        "uz": "Belgilash uchun bosing"
    },
    "btn_history_short": {
        "ru": "📈 История",
        "uz": "📈 Tarix"
    },

    # ── Vehicle & Payment Types
    "vtype_sedan": {
        "ru": "Седан",
        "uz": "Sedan"
    },
    "vtype_suv": {
        "ru": "Джип/SUV",
        "uz": "Jeep/SUV"
    },
    "vtype_minivan": {
        "ru": "Минивэн",
        "uz": "Miniven"
    },
    "ptype_cash": {
        "ru": "Наличные",
        "uz": "Naqd"
    },
    "ptype_card": {
        "ru": "Карта",
        "uz": "Karta"
    },
    "ptype_transfer": {
        "ru": "Перевод",
        "uz": "O'tkazma"
    },
    "btn_refresh": {
        "ru": "🔄 Обновить",
        "uz": "🔄 Yangilash"
    },
    "btn_delete": {
        "ru": "🗑️ Удалить",
        "uz": "🗑️ O'chirish"
    },
    "btn_add_employee": {
        "ru": "➕ Добавить сотрудника",
        "uz": "➕ Xodim qo'shish"
    },
    "report_today": {
        "ru": "📅 Сегодня",
        "uz": "📅 Bugun"
    },
    "report_yesterday": {
        "ru": "📅 Вчера",
        "uz": "📅 Kecha"
    },
    "report_week": {
        "ru": "📊 Неделя",
        "uz": "📊 Hafta"
    },
    "report_month": {
        "ru": "📈 Месяц",
        "uz": "📈 Oy"
    },
    "report_custom": {
        "ru": "📆 Свой период",
        "uz": "📆 Boshqa davr"
    },
    "ask_start_date": {
        "ru": "📅 Введите начальную дату (ДД.ММ.ГГГГ):",
        "uz": "📅 Boshlanish sanasini kiriting (KK.OO.YYYY):"
    },
    "ask_end_date": {
        "ru": "📅 Введите конечную дату (ДД.ММ.ГГГГ):",
        "uz": "📅 Tugash sanasini kiriting (KK.OO.YYYY):"
    },
    "invalid_date": {
        "ru": "❌ Неверный формат даты. Используйте ДД.ММ.ГГГГ",
        "uz": "❌ Noto'g'ri sana formati. KK.OO.YYYY formatidan foydalaning"
    },
    "report_generating": {
        "ru": "⏳ Создаю отчет... Это может занять несколько секунд.",
        "uz": "⏳ Hisobot yaratilmoqda... Bu bir necha soniya olishi mumkin."
    },
    "report_ready": {
        "ru": "✅ Отчет готов!",
        "uz": "✅ Hisobot tayyor!"
    },
    "no_data_for_period": {
        "ru": "📊 Нет данных за выбранный период",
        "uz": "📊 Tanlangan davr uchun ma'lumot yo'q"
    },
    "select_date_range": {
        "ru": "📊 Выберите период для отчета:",
        "uz": "📊 Hisobot uchun davr tanlang:"
    },
    "order_created_success": {
        "ru": "✅ <b>Заказ #{order_id} создан!</b>\n\n🚗 {vtype}\n👤 {emp_name}\n💰 {total}",
        "uz": "✅ <b>#{order_id}-buyurtma yaratildi!</b>\n\n🚗 {vtype}\n👤 {emp_name}\n💰 {total}"
    },
    "select_services_prompt": {
        "ru": "🧽 <b>Выберите услуги:</b>\n\nНажимайте на услуги, затем 'Далее'",
        "uz": "🧽 <b>Xizmatlarni tanlang:</b>\n\nXizmatlarga bosing, keyin 'Keyingi'"
    },
    "select_at_least_one_service": {
        "ru": "⚠️ Выберите хотя бы одну услугу",
        "uz": "⚠️ Kamida bitta xizmatni tanlang"
    },
    "active_orders_title": {
        "ru": "Активные заказы",
        "uz": "Faol buyurtmalar"
    },
    "tap_to_complete": {
        "ru": "👇 Нажмите на номер заказа для завершения",
        "uz": "👇 Tugatish uchun buyurtma raqamini bosing"
    },

    # ── Managing Services
    "services_list": {
        "ru": "💰 <b>УСЛУГИ И ЦЕНЫ</b>\n\n{list}",
        "uz": "💰 <b>XIZMATLAR VA NARXLAR</b>\n\n{list}"
    },
    "services_empty": {
        "ru": "<b>Список пуст.</b>",
        "uz": "<b>Ro'yxat bo'sh.</b>"
    },
    "btn_add_service": {
        "ru": "➕ Добавить услугу",
        "uz": "➕ Xizmat qo'shish"
    },
    "del_service": {
        "ru": "Услуга удалена (скрыта).",
        "uz": "Xizmat o'chirildi (yashirildi)."
    },
    "service_delete_confirm": {
        "ru": "Удалить услугу <b>{name}</b>?\n\n⚠️ Это действие нельзя отменить.",
        "uz": "<b>{name}</b> xizmatini o'chirish?\n\n⚠️ Bu amalni qaytarib bo'lmaydi."
    },
    "ask_service_name": {
        "ru": "✍️ Введите название услуги (напр. 'Комплекс'):",
        "uz": "✍️ Xizmat nomini kiriting (masalan, 'Kompleks'):"
    },
    "ask_price_sedan": {
        "ru": "🪙 Введите цену для <b>Седанов</b> (число):",
        "uz": "🪙 <b>Sedanlar</b> uchun narxni kiriting (raqamda):"
    },
    "ask_price_suv": {
        "ru": "🪙 Введите цену для <b>Внедорожников (SUV)</b>:",
        "uz": "🪙 <b>Yo'ltanlamaslar (SUV)</b> uchun narxni kiriting:"
    },
    "ask_price_minivan": {
        "ru": "🪙 Введите цену для <b>Минивэнов</b>:",
        "uz": "🪙 <b>Minivenlar</b> uchun narxni kiriting:"
    },
    "error_nan": {
        "ru": "❌ Введите только число! Можно использовать пробелы, например 50 000.",
        "uz": "❌ Faqat raqam kiriting! Bo'shliqlardan foydalanish mumkin, masalan 50 000."
    },
    "service_added": {
        "ru": "✅ Услуга <b>{name}</b> успешно добавлена!",
        "uz": "✅ <b>{name}</b> xizmati muvaffaqiyatli qo'shildi!"
    },
    "service_cmds": {
        "ru": "\nКоманды:\n+ус Название — добавить\n-ус ID — удалить",
        "uz": "\nBuyruqlar:\n+ус Nomi — qo'shish\n-ус ID — o'chirish"
    },

    # ── Employees Management
    "employees_empty": {
        "ru": "👥 Нет активных сотрудников.",
        "uz": "👥 Faol xodimlar mavjud emas."
    },
    "employees_list": {
        "ru": "👥 <b>Список сотрудников:</b>\n\n{list}",
        "uz": "👥 <b>Xodimlar ro'yxati:</b>\n\n{list}"
    },
    "emp_info": {
        "ru": "👤 <b>{name}</b>\n┣ 📊 Выполнено: {orders}\n┣ 💰 Выручка: {revenue} sum\n┣ ⏱ Ср. время: {dur} мин.\n┗ 🏎 Статус: {status}\n\n",
        "uz": "👤 <b>{name}</b>\n┣ 📊 Bajarildi: {orders}\n┣ 💰 Tushum: {revenue} sum\n┣ ⏱ O'rtacha vaqt: {dur} daq.\n┗ 🏎 Holat: {status}\n\n"
    },
    "emp_free": {
        "ru": "🟢 Свободен",
        "uz": "🟢 Bo'sh"
    },
    "emp_busy": {
        "ru": "🔴 В работе: {cnt}",
        "uz": "🔴 Ishda: {cnt}"
    },
    "emp_add_error": {
        "ru": "❌ Ошибка добавления сотрудника. Попробуйте еще раз.",
        "uz": "❌ Xodim qo'shishda xatolik. Yana urinib ko'ring."
    },
    "ask_emp_name": {
        "ru": "✍️ Введите Имя сотрудника (будет видно клиентам и в отчетах):",
        "uz": "✍️ Xodimning ismini kiriting (mijozlarga va hisobotlarda ko'rinadi):"
    },
    "emp_exists": {
        "ru": "❌ Сотрудник с ID {id} уже существует.",
        "uz": "❌ {id} ID-li xodim allaqachon mavjud."
    },
    "emp_deleted": {
        "ru": "✅ Сотрудник удален (деактивирован).",
        "uz": "✅ Xodim o'chirildi (faolsizlantirildi)."
    },
    "emp_delete_confirm": {
        "ru": "Удалить сотрудника <b>{name}</b>?\n\n⚠️ Это действие нельзя отменить.",
        "uz": "<b>{name}</b> xodimini o'chirish?\n\n⚠️ Bu amalni qaytarib bo'lmaydi."
    },
    "emp_cmds": {
        "ru": "\nКоманды:\n+ Имя — добавить\n-ID — удалить",
        "uz": "\nBuyruqlar:\n+ Ism — qo'shish\n-ID — o'chirish"
    },
    "menu_emp_list": {
        "ru": "📋 Список",
        "uz": "📋 Ro'yxat"
    },
    "menu_emp_add": {
        "ru": "➕ Добавить",
        "uz": "➕ Qo'shish"
    },
    "menu_emp_rename": {
        "ru": "✏️ Изменить имя",
        "uz": "✏️ Ism o'zgartirish"
    },
    "menu_emp_delete": {
        "ru": "🗑 Удалить",
        "uz": "🗑 O'chirish"
    },
    "menu_emp_back": {
        "ru": "⬅️ Назад",
        "uz": "⬅️ Orqaga"
    },
    "emp_submenu_title": {
        "ru": "👥 <b>УПРАВЛЕНИЕ СОТРУДНИКАМИ</b>\n\nВыберите действие:",
        "uz": "👥 <b>XODIMLAR BOSHQARUVI</b>\n\nAmalni tanlang:"
    },

    # ── Buttons Common
    "btn_yes": {
        "ru": "✅ Да",
        "uz": "✅ Ha"
    },
    "btn_no": {
        "ru": "❌ Нет",
        "uz": "❌ Yo'q"
    },
    "emp_confirm_add": {
        "ru": "👤 <b>Добавить сотрудника?</b>\n\nИмя: <b>{name}</b>\n\nПодтвердите:",
        "uz": "👤 <b>Xodim qo'shish?</b>\n\nIsm: <b>{name}</b>\n\nTasdiqlang:"
    },
    "emp_added": {
        "ru": "✅ Сотрудник <b>{name}</b> добавлен!",
        "uz": "✅ <b>{name}</b> muvaffaqiyatli qo'shildi!"
    },
    "emp_add_cancelled": {
        "ru": "❌ Добавление отменено.",
        "uz": "❌ Qo'shish bekor qilindi."
    },
    "invalid_choice": {
        "ru": "❌ Неверный выбор. Попробуйте еще раз.",
        "uz": "❌ Noto'g'ri tanlov. Qayta urinib ko'ring."
    },
    "ask_emp_select_rename": {
        "ru": "✏️ Выберите сотрудника для переименования:",
        "uz": "✏️ Ism o'zgartirish uchun xodimni tanlang:"
    },
    "ask_emp_select_delete": {
        "ru": "🗑 Выберите сотрудника для удаления:",
        "uz": "🗑 O'chirish uchun xodimni tanlang:"
    },
    "ask_emp_new_name": {
        "ru": "✍️ Текущее имя: <b>{current}</b>\n\nВведите новое имя:",
        "uz": "✍️ Joriy ism: <b>{current}</b>\n\nYangi ism kiriting:"
    },
    "emp_renamed": {
        "ru": "✅ Имя сотрудника изменено на <b>{name}</b>!",
        "uz": "✅ Xodim ismi <b>{name}</b> ga o'zgartirildi!"
    },
    "emp_not_found": {
        "ru": "❌ Сотрудник не найден.",
        "uz": "❌ Xodim topilmadi."
    },

    # ── Notification alerts
    "notify_new_order": {
        "ru": "🚨 <b>Новый заказ назначен вам!</b>\n\n<b>ID:</b> <code>{id}</code>\n<b>Тип авто:</b> {vtype}\n<b>Сумма:</b> {total} sum\n\n📝 <b>Перейдите в меню 'Мои заказы', чтобы взять в работу.</b>",
        "uz": "🚨 <b>Sizga yangi buyurtma tayinlandi!</b>\n\n<b>ID:</b> <code>{id}</code>\n<b>Avto turi:</b> {vtype}\n<b>Summa:</b> {total} sum\n\n📝 <b>Ishni boshlash uchun 'Kutilayotganlar' menyusiga o'ting.</b>"
    },
    "notify_order_completed": {
        "ru": "✅ <b>Заказ #{id} завершен!</b>\n\n<b>Сотрудник:</b> {emp}\n<b>Сумма:</b> {total} sum\n<b>Начат:</b> {started}\n<b>Завершен:</b> {completed}",
        "uz": "✅ <b>#{id}-buyurtma bajarildi!</b>\n\n<b>Xodim:</b> {emp}\n<b>Summa:</b> {total} sum\n<b>Boshlandi:</b> {started}\n<b>Yakunlandi:</b> {completed}"
    },

    # ── Employee Orders Flow
    "ord_no_orders": {
        "ru": "📋 {title}: Нет заказов.",
        "uz": "📋 {title}: Buyurtmalar yo'q."
    },
    "ord_title_pending": {
        "ru": "ОЖИДАЮТ ВЫПОЛНЕНИЯ",
        "uz": "KUTILAYOTGAN BUYURTMALAR"
    },
    "ord_title_progress": {
        "ru": "В РАБОТЕ",
        "uz": "BAJARILAYOTGANLAR"
    },
    "ord_card_summary": {
        "ru": "🎯 <b>РАБОЧИЙ ЗАКАЗ #{id}</b>\n\n<b>Статус:</b> {status}\n<b>Авто:</b> {vtype} (Raqam: {car})\n<b>Оплата:</b> {ptype}\n<b>Сумма:</b> {total}\n\n<b>Услуги:</b>\n{srvs}",
        "uz": "🎯 <b>ISHDAGI BUYURTMA #{id}</b>\n\n<b>Holati:</b> {status}\n<b>Avto:</b> {vtype} (Raqam: {car})\n<b>To'lov:</b> {ptype}\n<b>Summa:</b> {total}\n\n<b>Xizmatlar:</b>\n{srvs}"
    },
    "btn_take_job": {
        "ru": "▶ Взять в работу",
        "uz": "▶ Ishni boshlash"
    },
    "btn_finish_job": {
        "ru": "✅ Завершить",
        "uz": "✅ Tugatish"
    },
    "completed_summary": {
        "ru": "✅ <b>Завершенные заказы</b>\n\nВы успешно выполнили {count} заказов.",
        "uz": "✅ <b>Bajarilgan buyurtmalar</b>\n\nSiz jami {count} ta buyurtma muvaffaqiyatli yakunladingiz."
    },
    "alert_taken": {
        "ru": "⚙️ Заказ взят в работу!",
        "uz": "⚙️ Buyurtma ish jarayoniga olindi!"
    },
    "alert_completed": {
        "ru": "✅ Заказ успешно завершен!",
        "uz": "✅ Buyurtma muvaffaqiyatli yakunlandi!"
    },

    # ── Report Generation
    "report_loading": {
        "ru": "⏳ Создаю отчет... Это может занять пару секунд.",
        "uz": "⏳ Hisobot yaratilmoqda... Bu bir necha soniya olishi mumkin."
    },
    "report_caption": {
        "ru": "📊 Полный отчет по сменам, заказам и сотрудникам.",
        "uz": "📊 Smenalar, buyurtmalar va xodimlar bo'yicha to'liq hisobot."
    },
    "report_error": {
        "ru": "❌ Ошибка генерации: {err}",
        "uz": "❌ Yaratishda xatolik: {err}"
    },

    # ── Manager Management (HEAD only)
    "managers_empty": {
        "ru": "<b>Нет менеджеров.</b>",
        "uz": "<b>Menejerlar yo'q.</b>"
    },
    "managers_list": {
        "ru": "👔 <b>МЕНЕДЖЕРЫ</b>\n\n<b>Выберите действие ниже. Для выбора менеджера вводите номер или имя.</b>",
        "uz": "👔 <b>MENEJERLAR</b>\n\n<b>Quyidagi amalni tanlang. Menejerni tanlash uchun raqam yoki ism kiriting.</b>"
    },
    "btn_add_manager": {
        "ru": "➕ Добавить менеджера",
        "uz": "➕ Menejer qo'shish"
    },
    "select_manager_for_rename": {
        "ru": "✏️ Введите номер или имя менеджера, которому нужно изменить имя:",
        "uz": "✏️ Ism o'zgartiradigan menejer raqami yoki ismini kiriting:"
    },
    "select_manager_for_password": {
        "ru": "🔑 Введите номер или имя менеджера, которому нужно сменить пароль:",
        "uz": "🔑 Parolni o'zgartiradigan menejer raqami yoki ismini kiriting:"
    },
    "select_manager_for_delete": {
        "ru": "❌ Введите номер или имя менеджера, которого нужно удалить:",
        "uz": "❌ O'chiriladigan menejer raqami yoki ismini kiriting:"
    },
    "manager_exists": {
        "ru": "❌ Менеджер с таким именем уже существует.",
        "uz": "❌ Bunday ismli menejer allaqachon mavjud."
    },
    "manager_not_found": {
        "ru": "❌ Менеджер не найден. Введите номер или имя из списка.",
        "uz": "❌ Menejer topilmadi. Ro'yxatdan raqam yoki ism kiriting."
    },
    "manager_action_cancelled": {
        "ru": "❌ Действие отменено.",
        "uz": "❌ Amal bekor qilindi."
    },
    "manager_delete_confirm": {
        "ru": "Удалить менеджера <b>{username}</b>? Это действие нельзя отменить.",
        "uz": "<b>{username}</b> menejeri o'chirilsinmi? Bu amalni qaytarib bo'lmaydi."
    },
    "btn_confirm_delete": {
        "ru": "✅ Да, удалить",
        "uz": "✅ Ha, o'chirish"
    },
    "mgr_rename": {
        "ru": "✏️ Переименовать",
        "uz": "✏️ Nomini o'zgartirish"
    },
    "mgr_change_password": {
        "ru": "🔑 Сменить пароль",
        "uz": "🔑 Parolni o'zgartirish"
    },
    "mgr_delete": {
        "ru": "❌ Удалить",
        "uz": "❌ O'chirish"
    },
    "ask_manager_username": {
        "ru": "➕ Введите имя нового менеджера:",
        "uz": "➕ Yangi menejer ismini kiriting:"
    },
    "ask_manager_password": {
        "ru": "🔑 Введите пароль для менеджера:",
        "uz": "🔑 Menejer parolini kiriting:"
    },
    "ask_new_name": {
        "ru": "✍️ Введите новое имя:",
        "uz": "✍️ Yangi nom kiriting:"
    },
    "ask_new_password": {
        "ru": "🔑 Введите новый пароль:",
        "uz": "🔑 Yangi parol kiriting:"
    },
    "invalid_username": {
        "ru": "❌ Имя должно быть от 2 до 64 символов.",
        "uz": "❌ Ism 2 dan 64 gacha belgidan iborat bo'lishi kerak."
    },
    "select_manager_account": {
        "ru": "👔 <b>ВЫБЕРИТЕ СВОЁ ИМЯ</b>\n\n<b>Нажмите на своё имя:</b>",
        "uz": "👔 <b>ISMINGIZNI TANLANG</b>\n\n<b>O'z ismingizni bosing:</b>"
    },
    "no_managers_for_login": {
        "ru": "❌ Пока нет добавленных менеджеров. Обратитесь к главе.",
        "uz": "❌ Hali menejerlar qo'shilmagan. Rahbarga murojaat qiling."
    },
    "invalid_name": {
        "ru": "❌ Имя не может быть пустым",
        "uz": "❌ Nom bo'sh bo'lishi mumkin emas"
    },
    "password_too_short": {
        "ru": "❌ Пароль должен быть минимум 4 символа",
        "uz": "❌ Parol kamida 4 ta belgidan iborat bo'lishi kerak"
    },

    "manager_details": {
        "ru": "👔 <b>Управление менеджером</b>\n\nИмя: <code>{username}</code>",
        "uz": "👔 <b>Menejer boshqaruvi</b>\n\nIsm: <code>{username}</code>"
    },
    "manager_added": {
        "ru": "✅ Менеджер <b>{username}</b> успешно добавлен!",
        "uz": "✅ <b>{username}</b> menejeri muvaffaqiyatli qo'shildi!"
    },
    "manager_renamed": {
        "ru": "✅ Имя менеджера <b>{username}</b> изменено на <b>{new_name}</b>!",
        "uz": "✅ <b>{username}</b> menejeri nomi <b>{new_name}</b> ga o'zgartirildi!"
    },
    "password_changed": {
        "ru": "✅ Пароль менеджера <b>{username}</b> успешно изменен!",
        "uz": "✅ <b>{username}</b> menejeri paroli muvaffaqiyatli o'zgartirildi!"
    },
    "manager_deleted": {
        "ru": "✅ Менеджер {username} удален",
        "uz": "✅ {username} menejeri o'chirildi"
    },
    "btn_try_again": {
        "ru": "🔄 Попробовать еще",
        "uz": "🔄 Yana urinish"
    },
    "login_cancelled": {
        "ru": "❌ Вход отменен. Выберите роль:",
        "uz": "❌ Kirish bekor qilindi. Rolni tanlang:"
    },

    # ── Attendance / Посещаемость
    "attendance_title": {
        "ru": "Посещаемость сотрудников",
        "uz": "Xodimlar davomati"
    },
    "attendance_summary": {
        "ru": "Всего: {total} | Пришло: {checked_in} | Ушло: {checked_out} | Не пришло: {not_arrived}",
        "uz": "Jami: {total} | Keldi: {checked_in} | Ketdi: {checked_out} | Kelmadi: {not_arrived}"
    },
    "attendance_stats": {
        "ru": "Присутствовало: {present} | Отсутствовало: {absent} | Приход: {checked_in} | Уход: {checked_out}",
        "uz": "Hozir: {present} | Kelmagan: {absent} | Keldi: {checked_in} | Ketdi: {checked_out}"
    },
    "attendance_history": {
        "ru": "История посещаемости",
        "uz": "Davomat tarixi"
    },
    "employee_list": {
        "ru": "Список сотрудников",
        "uz": "Xodimlar ro'yxati"
    },
    "recent_records": {
        "ru": "Последние записи",
        "uz": "So'nggi yozuvlar"
    },
    "no_records": {
        "ru": "Нет записей за выбранный период",
        "uz": "Bu davr uchun yozuvlar yo'q"
    },
    "checked_in": {
        "ru": "Пришел",
        "uz": "Keldi"
    },
    "checked_out": {
        "ru": "Ушел",
        "uz": "Ketdi"
    },
    "not_arrived": {
        "ru": "Не пришел",
        "uz": "Kelmadi"
    },
    "btn_check_in": {
        "ru": "🟢 Отметить приход",
        "uz": "🟢 Kelishni belgilash"
    },
    "btn_check_out": {
        "ru": "✅ Отметить уход",
        "uz": "✅ Ketishni belgilash"
    },
    "btn_view_history": {
        "ru": "📈 История",
        "uz": "📈 Tarix"
    },
    "btn_mark_absent": {
        "ru": "❌ Отметить отсутствие",
        "uz": "❌ Kelmagan deb belgilash"
    },
    "select_employee_checkin": {
        "ru": "Выберите сотрудника для отметки прихода",
        "uz": "Kelishni belgilash uchun xodimni tanlang"
    },
    "select_employee_checkout": {
        "ru": "Выберите сотрудника для отметки ухода",
        "uz": "Ketishni belgilash uchun xodimni tanlang"
    },
    "select_employee_absent": {
        "ru": "Выберите сотрудника для отметки отсутствия",
        "uz": "Kelmagan deb belgilash uchun xodimni tanlang"
    },
    "all_checked_in": {
        "ru": "Все сотрудники уже отмечены",
        "uz": "Barcha xodimlar allaqachon belgilangan"
    },
    "all_processed": {
        "ru": "Все сотрудники уже обработаны",
        "uz": "Barcha xodimlar allaqachon qayta ishlangan"
    },
    "no_one_to_checkout": {
        "ru": "Нет сотрудников для отметки ухода",
        "uz": "Ketishni belgilash uchun xodimlar yo'q"
    },
    "checkin_success": {
        "ru": "✅ {name} отмечен как пришедший",
        "uz": "✅ {name} keldi deb belgilandi"
    },
    "checkout_success": {
        "ru": "✅ {name} отмечен как ушедший",
        "uz": "✅ {name} ketdi deb belgilandi"
    },
    "checkout_error": {
        "ru": "❌ Нельзя отметить уход без прихода",
        "uz": "❌ Kirmasdan ketishni belgilash mumkin emas"
    },
    "absent_marked": {
        "ru": "❌ {name} отмечен как отсутствующий",
        "uz": "❌ {name} kelmagan deb belgilandi"
    },
    "head_only": {
        "ru": "Только Глава может выполнять это действие",
        "uz": "Bu amalni faqat Rahbar bajarishi mumkin"
    },
    "employee_not_found": {
        "ru": "Сотрудник не найден",
        "uz": "Xodim topilmadi"
    },

    # ── Simplified Attendance
    "tap_to_mark": {
        "ru": "Нажмите для отметки",
        "uz": "Belgilash uchun bosing"
    },
    "btn_history_short": {
        "ru": "📈 История",
        "uz": "📈 Tarix"
    },

    # ── Vehicle & Payment Types
    "vtype_sedan": {
        "ru": "Седан",
        "uz": "Sedan"
    },
    "vtype_suv": {
        "ru": "Джип/SUV",
        "uz": "Jeep/SUV"
    },
    "vtype_minivan": {
        "ru": "Минивэн",
        "uz": "Miniven"
    },
    "ptype_cash": {
        "ru": "Наличные",
        "uz": "Naqd"
    },
    "ptype_card": {
        "ru": "Карта",
        "uz": "Karta"
    },
    "ptype_transfer": {
        "ru": "Перевод",
        "uz": "O'tkazma"
    },
    "btn_refresh": {
        "ru": "🔄 Обновить",
        "uz": "🔄 Yangilash"
    },
    "btn_delete": {
        "ru": "🗑️ Удалить",
        "uz": "🗑️ O'chirish"
    },
    "btn_add_employee": {
        "ru": "➕ Добавить сотрудника",
        "uz": "➕ Xodim qo'shish"
    },
    "report_today": {
        "ru": "📅 Сегодня",
        "uz": "📅 Bugun"
    },
    "report_yesterday": {
        "ru": "📅 Вчера",
        "uz": "📅 Kecha"
    },
    "report_week": {
        "ru": "📊 Неделя",
        "uz": "📊 Hafta"
    },
    "report_month": {
        "ru": "📈 Месяц",
        "uz": "📈 Oy"
    },
    "report_custom": {
        "ru": "📆 Свой период",
        "uz": "📆 Boshqa davr"
    },
    "ask_start_date": {
        "ru": "📅 Введите начальную дату (ДД.ММ.ГГГГ):",
        "uz": "📅 Boshlanish sanasini kiriting (KK.OO.YYYY):"
    },
    "ask_end_date": {
        "ru": "📅 Введите конечную дату (ДД.ММ.ГГГГ):",
        "uz": "📅 Tugash sanasini kiriting (KK.OO.YYYY):"
    },
    "invalid_date": {
        "ru": "❌ Неверный формат даты. Используйте ДД.ММ.ГГГГ",
        "uz": "❌ Noto'g'ri sana formati. KK.OO.YYYY formatidan foydalaning"
    },
    "report_generating": {
        "ru": "⏳ Создаю отчет... Это может занять несколько секунд.",
        "uz": "⏳ Hisobot yaratilmoqda... Bu bir necha soniya olishi mumkin."
    },
    "report_ready": {
        "ru": "✅ Отчет готов!",
        "uz": "✅ Hisobot tayyor!"
    },
    "no_data_for_period": {
        "ru": "📊 Нет данных за выбранный период",
        "uz": "📊 Tanlangan davr uchun ma'lumot yo'q"
    },
    "select_date_range": {
        "ru": "📊 Выберите период для отчета:",
        "uz": "📊 Hisobot uchun davr tanlang:"
    },
    "order_created_success": {
        "ru": "✅ <b>Заказ #{order_id} создан!</b>\n\n🚗 {vtype}\n👤 {emp_name}\n💰 {total}",
        "uz": "✅ <b>#{order_id}-buyurtma yaratildi!</b>\n\n🚗 {vtype}\n👤 {emp_name}\n💰 {total}"
    },
    "select_services_prompt": {
        "ru": "🧽 <b>Выберите услуги:</b>\n\nНажимайте на услуги, затем 'Далее'",
        "uz": "🧽 <b>Xizmatlarni tanlang:</b>\n\nXizmatlarga bosing, keyin 'Keyingi'"
    },
    "select_at_least_one_service": {
        "ru": "⚠️ Выберите хотя бы одну услугу",
        "uz": "⚠️ Kamida bitta xizmatni tanlang"
    },
    "active_orders_title": {
        "ru": "Активные заказы",
        "uz": "Faol buyurtmalar"
    },
    "tap_to_complete": {
        "ru": "👇 Нажмите на номер заказа для завершения",
        "uz": "👇 Tugatish uchun buyurtma raqamini bosing"
    },

    # ── Managing Services
    "services_list": {
        "ru": "💰 <b>УСЛУГИ И ЦЕНЫ</b>\n\n{list}",
        "uz": "💰 <b>XIZMATLAR VA NARXLAR</b>\n\n{list}"
    },
    "services_empty": {
        "ru": "<b>Список пуст.</b>",
        "uz": "<b>Ro'yxat bo'sh.</b>"
    },
    "btn_add_service": {
        "ru": "➕ Добавить услугу",
        "uz": "➕ Xizmat qo'shish"
    },
    "del_service": {
        "ru": "Услуга удалена (скрыта).",
        "uz": "Xizmat o'chirildi (yashirildi)."
    },
    "service_delete_confirm": {
        "ru": "Удалить услугу <b>{name}</b>?\n\n⚠️ Это действие нельзя отменить.",
        "uz": "<b>{name}</b> xizmatini o'chirish?\n\n⚠️ Bu amalni qaytarib bo'lmaydi."
    },
    "ask_service_name": {
        "ru": "✍️ Введите название услуги (напр. 'Комплекс'):",
        "uz": "✍️ Xizmat nomini kiriting (masalan, 'Kompleks'):"
    },
    "ask_price_sedan": {
        "ru": "🪙 Введите цену для <b>Седанов</b> (число):",
        "uz": "🪙 <b>Sedanlar</b> uchun narxni kiriting (raqamda):"
    },
    "ask_price_suv": {
        "ru": "🪙 Введите цену для <b>Внедорожников (SUV)</b>:",
        "uz": "🪙 <b>Yo'ltanlamaslar (SUV)</b> uchun narxni kiriting:"
    },
    "ask_price_minivan": {
        "ru": "🪙 Введите цену для <b>Минивэнов</b>:",
        "uz": "🪙 <b>Minivenlar</b> uchun narxni kiriting:"
    },
    "error_nan": {
        "ru": "❌ Введите только число! Можно использовать пробелы, например 50 000.",
        "uz": "❌ Faqat raqam kiriting! Bo'shliqlardan foydalanish mumkin, masalan 50 000."
    },
    "service_added": {
        "ru": "✅ Услуга <b>{name}</b> успешно добавлена!",
        "uz": "✅ <b>{name}</b> xizmati muvaffaqiyatli qo'shildi!"
    },
    "service_cmds": {
        "ru": "\nКоманды:\n+ус Название — добавить\n-ус ID — удалить",
        "uz": "\nBuyruqlar:\n+ус Nomi — qo'shish\n-ус ID — o'chirish"
    },

    # ── Employees Management
    "employees_empty": {
        "ru": "👥 Нет активных сотрудников.",
        "uz": "👥 Faol xodimlar mavjud emas."
    },
    "employees_list": {
        "ru": "👥 <b>Список сотрудников:</b>\n\n{list}",
        "uz": "👥 <b>Xodimlar ro'yxati:</b>\n\n{list}"
    },
    "emp_info": {
        "ru": "👤 <b>{name}</b>\n┣ 📊 Выполнено: {orders}\n┣ 💰 Выручка: {revenue} sum\n┣ ⏱ Ср. время: {dur} мин.\n┗ 🏎 Статус: {status}\n\n",
        "uz": "👤 <b>{name}</b>\n┣ 📊 Bajarildi: {orders}\n┣ 💰 Tushum: {revenue} sum\n┣ ⏱ O'rtacha vaqt: {dur} daq.\n┗ 🏎 Holat: {status}\n\n"
    },
    "emp_free": {
        "ru": "🟢 Свободен",
        "uz": "🟢 Bo'sh"
    },
    "emp_busy": {
        "ru": "🔴 В работе: {cnt}",
        "uz": "🔴 Ishda: {cnt}"
    },
    "emp_add_error": {
        "ru": "❌ Ошибка добавления сотрудника. Попробуйте еще раз.",
        "uz": "❌ Xodim qo'shishda xatolik. Yana urinib ko'ring."
    },
    "ask_emp_name": {
        "ru": "✍️ Введите Имя сотрудника (будет видно клиентам и в отчетах):",
        "uz": "✍️ Xodimning ismini kiriting (mijozlarga va hisobotlarda ko'rinadi):"
    },
    "emp_exists": {
        "ru": "❌ Сотрудник с ID {id} уже существует.",
        "uz": "❌ {id} ID-li xodim allaqachon mavjud."
    },
    "emp_deleted": {
        "ru": "✅ Сотрудник удален (деактивирован).",
        "uz": "✅ Xodim o'chirildi (faolsizlantirildi)."
    },
    "emp_delete_confirm": {
        "ru": "Удалить сотрудника <b>{name}</b>?\n\n⚠️ Это действие нельзя отменить.",
        "uz": "<b>{name}</b> xodimini o'chirish?\n\n⚠️ Bu amalni qaytarib bo'lmaydi."
    },
    "emp_cmds": {
        "ru": "\nКоманды:\n+ Имя — добавить\n-ID — удалить",
        "uz": "\nBuyruqlar:\n+ Ism — qo'shish\n-ID — o'chirish"
    },
    "menu_emp_list": {
        "ru": "📋 Список",
        "uz": "📋 Ro'yxat"
    },
    "menu_emp_add": {
        "ru": "➕ Добавить",
        "uz": "➕ Qo'shish"
    },
    "menu_emp_rename": {
        "ru": "✏️ Изменить имя",
        "uz": "✏️ Ism o'zgartirish"
    },
    "menu_emp_delete": {
        "ru": "🗑 Удалить",
        "uz": "🗑 O'chirish"
    },
    "menu_emp_back": {
        "ru": "⬅️ Назад",
        "uz": "⬅️ Orqaga"
    },
    "emp_submenu_title": {
        "ru": "👥 <b>УПРАВЛЕНИЕ СОТРУДНИКАМИ</b>\n\nВыберите действие:",
        "uz": "👥 <b>XODIMLAR BOSHQARUVI</b>\n\nAmalni tanlang:"
    },

    # ── Buttons Common
    "btn_yes": {
        "ru": "✅ Да",
        "uz": "✅ Ha"
    },
    "btn_no": {
        "ru": "❌ Нет",
        "uz": "❌ Yo'q"
    },
    "emp_confirm_add": {
        "ru": "👤 <b>Добавить сотрудника?</b>\n\nИмя: <b>{name}</b>\n\nПодтвердите:",
        "uz": "👤 <b>Xodim qo'shish?</b>\n\nIsm: <b>{name}</b>\n\nTasdiqlang:"
    },
    "emp_added": {
        "ru": "✅ Сотрудник <b>{name}</b> добавлен!",
        "uz": "✅ <b>{name}</b> muvaffaqiyatli qo'shildi!"
    },
    "emp_add_cancelled": {
        "ru": "❌ Добавление отменено.",
        "uz": "❌ Qo'shish bekor qilindi."
    },
    "invalid_choice": {
        "ru": "❌ Неверный выбор. Попробуйте еще раз.",
        "uz": "❌ Noto'g'ri tanlov. Qayta urinib ko'ring."
    },
    "ask_emp_select_rename": {
        "ru": "✏️ Выберите сотрудника для переименования:",
        "uz": "✏️ Ism o'zgartirish uchun xodimni tanlang:"
    },
    "ask_emp_select_delete": {
        "ru": "🗑 Выберите сотрудника для удаления:",
        "uz": "🗑 O'chirish uchun xodimni tanlang:"
    },
    "ask_emp_new_name": {
        "ru": "✍️ Текущее имя: <b>{current}</b>\n\nВведите новое имя:",
        "uz": "✍️ Joriy ism: <b>{current}</b>\n\nYangi ism kiriting:"
    },
    "emp_renamed": {
        "ru": "✅ Имя сотрудника изменено на <b>{name}</b>!",
        "uz": "✅ Xodim ismi <b>{name}</b> ga o'zgartirildi!"
    },
    "emp_not_found": {
        "ru": "❌ Сотрудник не найден.",
        "uz": "❌ Xodim topilmadi."
    },

    # ── Notification alerts
    "notify_new_order": {
        "ru": "🚨 <b>Новый заказ назначен вам!</b>\n\n<b>ID:</b> <code>{id}</code>\n<b>Тип авто:</b> {vtype}\n<b>Сумма:</b> {total} sum\n\n📝 <b>Перейдите в меню 'Мои заказы', чтобы взять в работу.</b>",
        "uz": "🚨 <b>Sizga yangi buyurtma tayinlandi!</b>\n\n<b>ID:</b> <code>{id}</code>\n<b>Avto turi:</b> {vtype}\n<b>Summa:</b> {total} sum\n\n📝 <b>Ishni boshlash uchun 'Kutilayotganlar' menyusiga o'ting.</b>"
    },
    "notify_order_completed": {
        "ru": "✅ <b>Заказ #{id} завершен!</b>\n\n<b>Сотрудник:</b> {emp}\n<b>Сумма:</b> {total} sum\n<b>Начат:</b> {started}\n<b>Завершен:</b> {completed}",
        "uz": "✅ <b>#{id}-buyurtma bajarildi!</b>\n\n<b>Xodim:</b> {emp}\n<b>Summa:</b> {total} sum\n<b>Boshlandi:</b> {started}\n<b>Yakunlandi:</b> {completed}"
    },

    # ── Employee Orders Flow
    "ord_no_orders": {
        "ru": "📋 {title}: Нет заказов.",
        "uz": "📋 {title}: Buyurtmalar yo'q."
    },
    "ord_title_pending": {
        "ru": "ОЖИДАЮТ ВЫПОЛНЕНИЯ",
        "uz": "KUTILAYOTGAN BUYURTMALAR"
    },
    "ord_title_progress": {
        "ru": "В РАБОТЕ",
        "uz": "BAJARILAYOTGANLAR"
    },
    "ord_card_summary": {
        "ru": "🎯 <b>РАБОЧИЙ ЗАКАЗ #{id}</b>\n\n<b>Статус:</b> {status}\n<b>Авто:</b> {vtype} (Raqam: {car})\n<b>Оплата:</b> {ptype}\n<b>Сумма:</b> {total}\n\n<b>Услуги:</b>\n{srvs}",
        "uz": "🎯 <b>ISHDAGI BUYURTMA #{id}</b>\n\n<b>Holati:</b> {status}\n<b>Avto:</b> {vtype} (Raqam: {car})\n<b>To'lov:</b> {ptype}\n<b>Summa:</b> {total}\n\n<b>Xizmatlar:</b>\n{srvs}"
    },
    "btn_take_job": {
        "ru": "▶ Взять в работу",
        "uz": "▶ Ishni boshlash"
    },
    "btn_finish_job": {
        "ru": "✅ Завершить",
        "uz": "✅ Tugatish"
    },
    "completed_summary": {
        "ru": "✅ <b>Завершенные заказы</b>\n\nВы успешно выполнили {count} заказов.",
        "uz": "✅ <b>Bajarilgan buyurtmalar</b>\n\nSiz jami {count} ta buyurtma muvaffaqiyatli yakunladingiz."
    },
    "alert_taken": {
        "ru": "⚙️ Заказ взят в работу!",
        "uz": "⚙️ Buyurtma ish jarayoniga olindi!"
    },
    "alert_completed": {
        "ru": "✅ Заказ успешно завершен!",
        "uz": "✅ Buyurtma muvaffaqiyatli yakunlandi!"
    },

    # ── Report Generation
    "report_loading": {
        "ru": "⏳ Создаю отчет... Это может занять пару секунд.",
        "uz": "⏳ Hisobot yaratilmoqda... Bu bir necha soniya olishi mumkin."
    },
    "report_caption": {
        "ru": "📊 Полный отчет по сменам, заказам и сотрудникам.",
        "uz": "📊 Smenalar, buyurtmalar va xodimlar bo'yicha to'liq hisobot."
    },
    "report_error": {
        "ru": "❌ Ошибка генерации: {err}",
        "uz": "❌ Yaratishda xatolik: {err}"
    },

    # ── Manager Management (HEAD only)
    "managers_empty": {
        "ru": "<b>Нет менеджеров.</b>",
        "uz": "<b>Menejerlar yo'q.</b>"
    },
    "managers_list": {
        "ru": "👔 <b>МЕНЕДЖЕРЫ</b>\n\n<b>Выберите действие ниже. Для выбора менеджера вводите номер или имя.</b>",
        "uz": "👔 <b>MENEJERLAR</b>\n\n<b>Quyidagi amalni tanlang. Menejerni tanlash uchun raqam yoki ism kiriting.</b>"
    },
    "btn_add_manager": {
        "ru": "➕ Добавить менеджера",
        "uz": "➕ Menejer qo'shish"
    },
    "select_manager_for_rename": {
        "ru": "✏️ Введите номер или имя менеджера, которому нужно изменить имя:",
        "uz": "✏️ Ism o'zgartiradigan menejer raqami yoki ismini kiriting:"
    },
    "select_manager_for_password": {
        "ru": "🔑 Введите номер или имя менеджера, которому нужно сменить пароль:",
        "uz": "🔑 Parolni o'zgartiradigan menejer raqami yoki ismini kiriting:"
    },
    "select_manager_for_delete": {
        "ru": "❌ Введите номер или имя менеджера, которого нужно удалить:",
        "uz": "❌ O'chiriladigan menejer raqami yoki ismini kiriting:"
    },
    "manager_exists": {
        "ru": "❌ Менеджер с таким именем уже существует.",
        "uz": "❌ Bunday ismli menejer allaqachon mavjud."
    },
    "manager_not_found": {
        "ru": "❌ Менеджер не найден. Введите номер или имя из списка.",
        "uz": "❌ Menejer topilmadi. Ro'yxatdan raqam yoki ism kiriting."
    },
    "manager_action_cancelled": {
        "ru": "❌ Действие отменено.",
        "uz": "❌ Amal bekor qilindi."
    },
    "manager_delete_confirm": {
        "ru": "Удалить менеджера <b>{username}</b>? Это действие нельзя отменить.",
        "uz": "<b>{username}</b> menejeri o'chirilsinmi? Bu amalni qaytarib bo'lmaydi."
    },
    "btn_confirm_delete": {
        "ru": "✅ Да, удалить",
        "uz": "✅ Ha, o'chirish"
    },
    "mgr_rename": {
        "ru": "✏️ Переименовать",
        "uz": "✏️ Nomini o'zgartirish"
    },
    "mgr_change_password": {
        "ru": "🔑 Сменить пароль",
        "uz": "🔑 Parolni o'zgartirish"
    },
    "mgr_delete": {
        "ru": "❌ Удалить",
        "uz": "❌ O'chirish"
    },
    "ask_manager_username": {
        "ru": "➕ Введите имя нового менеджера:",
        "uz": "➕ Yangi menejer ismini kiriting:"
    },
    "ask_manager_password": {
        "ru": "🔑 Введите пароль для менеджера:",
        "uz": "🔑 Menejer parolini kiriting:"
    },
    "ask_new_name": {
        "ru": "✍️ Введите новое имя:",
        "uz": "✍️ Yangi nom kiriting:"
    },
    "ask_new_password": {
        "ru": "🔑 Введите новый пароль:",
        "uz": "🔑 Yangi parol kiriting:"
    },
    "invalid_username": {
        "ru": "❌ Имя должно быть от 2 до 64 символов.",
        "uz": "❌ Ism 2 dan 64 gacha belgidan iborat bo'lishi kerak."
    },
    "select_manager_account": {
        "ru": "👔 <b>ВЫБЕРИТЕ СВОЁ ИМЯ</b>\n\n<b>Нажмите на своё имя:</b>",
        "uz": "👔 <b>ISMINGIZNI TANLANG</b>\n\n<b>O'z ismingizni bosing:</b>"
    },
    "no_managers_for_login": {
        "ru": "❌ Пока нет добавленных менеджеров. Обратитесь к главе.",
        "uz": "❌ Hali menejerlar qo'shilmagan. Rahbarga murojaat qiling."
    },
    "invalid_name": {
        "ru": "❌ Имя не может быть пустым",
        "uz": "❌ Nom bo'sh bo'lishi mumkin emas"
    },
    "password_too_short": {
        "ru": "❌ Пароль должен быть минимум 4 символа",
        "uz": "❌ Parol kamida 4 ta belgidan iborat bo'lishi kerak"
    },

    "manager_details": {
        "ru": "👔 <b>Управление менеджером</b>\n\nИмя: <code>{username}</code>",
        "uz": "👔 <b>Menejer boshqaruvi</b>\n\nIsm: <code>{username}</code>"
    },
    "manager_added": {
        "ru": "✅ Менеджер <b>{username}</b> успешно добавлен!",
        "uz": "✅ <b>{username}</b> menejeri muvaffaqiyatli qo'shildi!"
    },
    "manager_renamed": {
        "ru": "✅ Имя менеджера <b>{username}</b> изменено на <b>{new_name}</b>!",
        "uz": "✅ <b>{username}</b> menejeri nomi <b>{new_name}</b> ga o'zgartirildi!"
    },
    "password_changed": {
        "ru": "✅ Пароль менеджера <b>{username}</b> успешно изменен!",
        "uz": "✅ <b>{username}</b> menejeri paroli muvaffaqiyatli o'zgartirildi!"
    },
    "manager_deleted": {
        "ru": "✅ Менеджер {username} удален",
        "uz": "✅ {username} menejeri o'chirildi"
    },
    "btn_try_again": {
        "ru": "🔄 Попробовать еще",
        "uz": "🔄 Yana urinish"
    },
    "login_cancelled": {
        "ru": "❌ Вход отменен. Выберите роль:",
        "uz": "❌ Kirish bekor qilindi. Rolni tanlang:"
    },

    # ── Attendance / Посещаемость
    "attendance_title": {
        "ru": "Посещаемость сотрудников",
        "uz": "Xodimlar davomati"
    },
    "attendance_summary": {
        "ru": "Всего: {total} | Пришло: {checked_in} | Ушло: {checked_out} | Не пришло: {not_arrived}",
        "uz": "Jami: {total} | Keldi: {checked_in} | Ketdi: {checked_out} | Kelmadi: {not_arrived}"
    },
    "attendance_stats": {
        "ru": "Присутствовало: {present} | Отсутствовало: {absent} | Приход: {checked_in} | Уход: {checked_out}",
        "uz": "Hozir: {present} | Kelmagan: {absent} | Keldi: {checked_in} | Ketdi: {checked_out}"
    },
    "attendance_history": {
        "ru": "История посещаемости",
        "uz": "Davomat tarixi"
    },
    "employee_list": {
        "ru": "Список сотрудников",
        "uz": "Xodimlar ro'yxati"
    },
    "recent_records": {
        "ru": "Последние записи",
        "uz": "So'nggi yozuvlar"
    },
    "no_records": {
        "ru": "Нет записей за выбранный период",
        "uz": "Bu davr uchun yozuvlar yo'q"
    },
    "checked_in": {
        "ru": "Пришел",
        "uz": "Keldi"
    },
    "checked_out": {
        "ru": "Ушел",
        "uz": "Ketdi"
    },
    "not_arrived": {
        "ru": "Не пришел",
        "uz": "Kelmadi"
    },
    "btn_check_in": {
        "ru": "🟢 Отметить приход",
        "uz": "🟢 Kelishni belgilash"
    },
    "btn_check_out": {
        "ru": "✅ Отметить уход",
        "uz": "✅ Ketishni belgilash"
    },
    "btn_view_history": {
        "ru": "📈 История",
        "uz": "📈 Tarix"
    },
    "btn_mark_absent": {
        "ru": "❌ Отметить отсутствие",
        "uz": "❌ Kelmagan deb belgilash"
    },
    "select_employee_checkin": {
        "ru": "Выберите сотрудника для отметки прихода",
        "uz": "Kelishni belgilash uchun xodimni tanlang"
    },
    "select_employee_checkout": {
        "ru": "Выберите сотрудника для отметки ухода",
        "uz": "Ketishni belgilash uchun xodimni tanlang"
    },
    "select_employee_absent": {
        "ru": "Выберите сотрудника для отметки отсутствия",
        "uz": "Kelmagan deb belgilash uchun xodimni tanlang"
    },
    "all_checked_in": {
        "ru": "Все сотрудники уже отмечены",
        "uz": "Barcha xodimlar allaqachon belgilangan"
    },
    "all_processed": {
        "ru": "Все сотрудники уже обработаны",
        "uz": "Barcha xodimlar allaqachon qayta ishlangan"
    },
    "no_one_to_checkout": {
        "ru": "Нет сотрудников для отметки ухода",
        "uz": "Ketishni belgilash uchun xodimlar yo'q"
    },
    "checkin_success": {
        "ru": "✅ {name} отмечен как пришедший",
        "uz": "✅ {name} keldi deb belgilandi"
    },
    "checkout_success": {
        "ru": "✅ {name} отмечен как ушедший",
        "uz": "✅ {name} ketdi deb belgilandi"
    },
    "checkout_error": {
        "ru": "❌ Нельзя отметить уход без прихода",
        "uz": "❌ Kirmasdan ketishni belgilash mumkin emas"
    },
    "absent_marked": {
        "ru": "❌ {name} отмечен как отсутствующий",
        "uz": "❌ {name} kelmagan deb belgilandi"
    },
    "head_only": {
        "ru": "Только Глава может выполнять это действие",
        "uz": "Bu amalni faqat Rahbar bajarishi mumkin"
    },
    "employee_not_found": {
        "ru": "Сотрудник не найден",
        "uz": "Xodim topilmadi"
    },

    # ── Simplified Attendance
    "tap_to_mark": {
        "ru": "Нажмите для отметки",
        "uz": "Belgilash uchun bosing"
    },
    "btn_history_short": {
        "ru": "📈 История",
        "uz": "📈 Tarix"
    },

    # ── Vehicle & Payment Types
    "vtype_sedan": {
        "ru": "Седан",
        "uz": "Sedan"
    },
    "vtype_suv": {
        "ru": "Джип/SUV",
        "uz": "Jeep/SUV"
    },
    "vtype_minivan": {
        "ru": "Минивэн",
        "uz": "Miniven"
    },
    "ptype_cash": {
        "ru": "Наличные",
        "uz": "Naqd"
    },
    "ptype_card": {
        "ru": "Карта",
        "uz": "Karta"
    },
    "ptype_transfer": {
        "ru": "Перевод",
        "uz": "O'tkazma"
    },
    "btn_refresh": {
        "ru": "🔄 Обновить",
        "uz": "🔄 Yangilash"
    },
    "btn_delete": {
        "ru": "🗑️ Удалить",
        "uz": "🗑️ O'chirish"
    },
    "btn_add_employee": {
        "ru": "➕ Добавить сотрудника",
        "uz": "➕ Xodim qo'shish"
    },
    "report_today": {
        "ru": "📅 Сегодня",
        "uz": "📅 Bugun"
    },
    "report_yesterday": {
        "ru": "📅 Вчера",
        "uz": "📅 Kecha"
    },
    "report_week": {
        "ru": "📊 Неделя",
        "uz": "📊 Hafta"
    },
    "report_month": {
        "ru": "📈 Месяц",
        "uz": "📈 Oy"
    },
    "report_custom": {
        "ru": "📆 Свой период",
        "uz": "📆 Boshqa davr"
    },
    "ask_start_date": {
        "ru": "📅 Введите начальную дату (ДД.ММ.ГГГГ):",
        "uz": "📅 Boshlanish sanasini kiriting (KK.OO.YYYY):"
    },
    "ask_end_date": {
        "ru": "📅 Введите конечную дату (ДД.ММ.ГГГГ):",
        "uz": "📅 Tugash sanasini kiriting (KK.OO.YYYY):"
    },
    "invalid_date": {
        "ru": "❌ Неверный формат даты. Используйте ДД.ММ.ГГГГ",
        "uz": "❌ Noto'g'ri sana formati. KK.OO.YYYY formatidan foydalaning"
    },
    "report_generating": {
        "ru": "⏳ Создаю отчет... Это может занять несколько секунд.",
        "uz": "⏳ Hisobot yaratilmoqda... Bu bir necha soniya olishi mumkin."
    },
    "report_ready": {
        "ru": "✅ Отчет готов!",
        "uz": "✅ Hisobot tayyor!"
    },
    "no_data_for_period": {
        "ru": "📊 Нет данных за выбранный период",
        "uz": "📊 Tanlangan davr uchun ma'lumot yo'q"
    },
    "select_date_range": {
        "ru": "📊 Выберите период для отчета:",
        "uz": "📊 Hisobot uchun davr tanlang:"
    },
    "order_created_success": {
        "ru": "✅ <b>Заказ #{order_id} создан!</b>\n\n🚗 {vtype}\n👤 {emp_name}\n💰 {total}",
        "uz": "✅ <b>#{order_id}-buyurtma yaratildi!</b>\n\n🚗 {vtype}\n👤 {emp_name}\n💰 {total}"
    },
    "select_services_prompt": {
        "ru": "🧽 <b>Выберите услуги:</b>\n\nНажимайте на услуги, затем 'Далее'",
        "uz": "🧽 <b>Xizmatlarni tanlang:</b>\n\nXizmatlarga bosing, keyin 'Keyingi'"
    },
    "select_at_least_one_service": {
        "ru": "⚠️ Выберите хотя бы одну услугу",
        "uz": "⚠️ Kamida bitta xizmatni tanlang"
    },
    "active_orders_title": {
        "ru": "Активные заказы",
        "uz": "Faol buyurtmalar"
    },
    "tap_to_complete": {
        "ru": "👇 Нажмите на номер заказа для завершения",
        "uz": "👇 Tugatish uchun buyurtma raqamini bosing"
    },

    # ── Managing Services
    "services_list": {
        "ru": "💰 <b>УСЛУГИ И ЦЕНЫ</b>\n\n{list}",
        "uz": "💰 <b>XIZMATLAR VA NARXLAR</b>\n\n{list}"
    },
    "services_empty": {
        "ru": "<b>Список пуст.</b>",
        "uz": "<b>Ro'yxat bo'sh.</b>"
    },
    "btn_add_service": {
        "ru": "➕ Добавить услугу",
        "uz": "➕ Xizmat qo'shish"
    },
    "del_service": {
        "ru": "Услуга удалена (скрыта).",
        "uz": "Xizmat o'chirildi (yashirildi)."
    },
    "service_delete_confirm": {
        "ru": "Удалить услугу <b>{name}</b>?\n\n⚠️ Это действие нельзя отменить.",
        "uz": "<b>{name}</b> xizmatini o'chirish?\n\n⚠️ Bu amalni qaytarib bo'lmaydi."
    },
    "ask_service_name": {
        "ru": "✍️ Введите название услуги (напр. 'Комплекс'):",
        "uz": "✍️ Xizmat nomini kiriting (masalan, 'Kompleks'):"
    },
    "ask_price_sedan": {
        "ru": "🪙 Введите цену для <b>Седанов</b> (число):",
        "uz": "🪙 <b>Sedanlar</b> uchun narxni kiriting (raqamda):"
    },
    "ask_price_suv": {
        "ru": "🪙 Введите цену для <b>Внедорожников (SUV)</b>:",
        "uz": "🪙 <b>Yo'ltanlamaslar (SUV)</b> uchun narxni kiriting:"
    },
    "ask_price_minivan": {
        "ru": "🪙 Введите цену для <b>Минивэнов</b>:",
        "uz": "🪙 <b>Minivenlar</b> uchun narxni kiriting:"
    },
    "error_nan": {
        "ru": "❌ Введите только число! Можно использовать пробелы, например 50 000.",
        "uz": "❌ Faqat raqam kiriting! Bo'shliqlardan foydalanish mumkin, masalan 50 000."
    },
    "service_added": {
        "ru": "✅ Услуга <b>{name}</b> успешно добавлена!",
        "uz": "✅ <b>{name}</b> xizmati muvaffaqiyatli qo'shildi!"
    },
    "service_cmds": {
        "ru": "\nКоманды:\n+ус Название — добавить\n-ус ID — удалить",
        "uz": "\nBuyruqlar:\n+ус Nomi — qo'shish\n-ус ID — o'chirish"
    },

    # ── Employees Management
    "employees_empty": {
        "ru": "👥 Нет активных сотрудников.",
        "uz": "👥 Faol xodimlar mavjud emas."
    },
    "employees_list": {
        "ru": "👥 <b>Список сотрудников:</b>\n\n{list}",
        "uz": "👥 <b>Xodimlar ro'yxati:</b>\n\n{list}"
    },
    "emp_info": {
        "ru": "👤 <b>{name}</b>\n┣ 📊 Выполнено: {orders}\n┣ 💰 Выручка: {revenue} sum\n┣ ⏱ Ср. время: {dur} мин.\n┗ 🏎 Статус: {status}\n\n",
        "uz": "👤 <b>{name}</b>\n┣ 📊 Bajarildi: {orders}\n┣ 💰 Tushum: {revenue} sum\n┣ ⏱ O'rtacha vaqt: {dur} daq.\n┗ 🏎 Holat: {status}\n\n"
    },
    "emp_free": {
        "ru": "🟢 Свободен",
        "uz": "🟢 Bo'sh"
    },
    "emp_busy": {
        "ru": "🔴 В работе: {cnt}",
        "uz": "🔴 Ishda: {cnt}"
    },
    "emp_add_error": {
        "ru": "❌ Ошибка добавления сотрудника. Попробуйте еще раз.",
        "uz": "❌ Xodim qo'shishda xatolik. Yana urinib ko'ring."
    },
    "ask_emp_name": {
        "ru": "✍️ Введите Имя сотрудника (будет видно клиентам и в отчетах):",
        "uz": "✍️ Xodimning ismini kiriting (mijozlarga va hisobotlarda ko'rinadi):"
    },
    "emp_exists": {
        "ru": "❌ Сотрудник с ID {id} уже существует.",
        "uz": "❌ {id} ID-li xodim allaqachon mavjud."
    },
    "emp_deleted": {
        "ru": "✅ Сотрудник удален (деактивирован).",
        "uz": "✅ Xodim o'chirildi (faolsizlantirildi)."
    },
    "emp_delete_confirm": {
        "ru": "Удалить сотрудника <b>{name}</b>?\n\n⚠️ Это действие нельзя отменить.",
        "uz": "<b>{name}</b> xodimini o'chirish?\n\n⚠️ Bu amalni qaytarib bo'lmaydi."
    },
    "emp_cmds": {
        "ru": "\nКоманды:\n+ Имя — добавить\n-ID — удалить",
        "uz": "\nBuyruqlar:\n+ Ism — qo'shish\n-ID — o'chirish"
    },
    "menu_emp_list": {
        "ru": "📋 Список",
        "uz": "📋 Ro'yxat"
    },
    "menu_emp_add": {
        "ru": "➕ Добавить",
        "uz": "➕ Qo'shish"
    },
    "menu_emp_rename": {
        "ru": "✏️ Изменить имя",
        "uz": "✏️ Ism o'zgartirish"
    },
    "menu_emp_delete": {
        "ru": "🗑 Удалить",
        "uz": "🗑 O'chirish"
    },
    "menu_emp_back": {
        "ru": "⬅️ Назад",
        "uz": "⬅️ Orqaga"
    },
    "emp_submenu_title": {
        "ru": "👥 <b>УПРАВЛЕНИЕ СОТРУДНИКАМИ</b>\n\nВыберите действие:",
        "uz": "👥 <b>XODIMLAR BOSHQARUVI</b>\n\nAmalni tanlang:"
    },

    # ── Buttons Common
    "btn_yes": {
        "ru": "✅ Да",
        "uz": "✅ Ha"
    },
    "btn_no": {
        "ru": "❌ Нет",
        "uz": "❌ Yo'q"
    },
    "emp_confirm_add": {
        "ru": "👤 <b>Добавить сотрудника?</b>\n\nИмя: <b>{name}</b>\n\nПодтвердите:",
        "uz": "👤 <b>Xodim qo'shish?</b>\n\nIsm: <b>{name}</b>\n\nTasdiqlang:"
    },
    "emp_added": {
        "ru": "✅ Сотрудник <b>{name}</b> добавлен!",
        "uz": "✅ <b>{name}</b> muvaffaqiyatli qo'shildi!"
    },
    "emp_add_cancelled": {
        "ru": "❌ Добавление отменено.",
        "uz": "❌ Qo'shish bekor qilindi."
    },
    "invalid_choice": {
        "ru": "❌ Неверный выбор. Попробуйте еще раз.",
        "uz": "❌ Noto'g'ri tanlov. Qayta urinib ko'ring."
    },
    "ask_emp_select_rename": {
        "ru": "✏️ Выберите сотрудника для переименования:",
        "uz": "✏️ Ism o'zgartirish uchun xodimni tanlang:"
    },
    "ask_emp_select_delete": {
        "ru": "🗑 Выберите сотрудника для удаления:",
        "uz": "🗑 O'chirish uchun xodimni tanlang:"
    },
    "ask_emp_new_name": {
        "ru": "✍️ Текущее имя: <b>{current}</b>\n\nВведите новое имя:",
        "uz": "✍️ Joriy ism: <b>{current}</b>\n\nYangi ism kiriting:"
    },
    "emp_renamed": {
        "ru": "✅ Имя сотрудника изменено на <b>{name}</b>!",
        "uz": "✅ Xodim ismi <b>{name}</b> ga o'zgartirildi!"
    },
    "emp_not_found": {
        "ru": "❌ Сотрудник не найден.",
        "uz": "❌ Xodim topilmadi."
    },

    # ── Notification alerts
    "notify_new_order": {
        "ru": "🚨 <b>Новый заказ назначен вам!</b>\n\n<b>ID:</b> <code>{id}</code>\n<b>Тип авто:</b> {vtype}\n<b>Сумма:</b> {total} sum\n\n📝 <b>Перейдите в меню 'Мои заказы', чтобы взять в работу.</b>",
        "uz": "🚨 <b>Sizga yangi buyurtma tayinlandi!</b>\n\n<b>ID:</b> <code>{id}</code>\n<b>Avto turi:</b> {vtype}\n<b>Summa:</b> {total} sum\n\n📝 <b>Ishni boshlash uchun 'Kutilayotganlar' menyusiga o'ting.</b>"
    },
    "notify_order_completed": {
        "ru": "✅ <b>Заказ #{id} завершен!</b>\n\n<b>Сотрудник:</b> {emp}\n<b>Сумма:</b> {total} sum\n<b>Начат:</b> {started}\n<b>Завершен:</b> {completed}",
        "uz": "✅ <b>#{id}-buyurtma bajarildi!</b>\n\n<b>Xodim:</b> {emp}\n<b>Summa:</b> {total} sum\n<b>Boshlandi:</b> {started}\n<b>Yakunlandi:</b> {completed}"
    },

    # ── Employee Orders Flow
    "ord_no_orders": {
        "ru": "📋 {title}: Нет заказов.",
        "uz": "📋 {title}: Buyurtmalar yo'q."
    },
    "ord_title_pending": {
        "ru": "ОЖИДАЮТ ВЫПОЛНЕНИЯ",
        "uz": "KUTILAYOTGAN BUYURTMALAR"
    },
    "ord_title_progress": {
        "ru": "В РАБОТЕ",
        "uz": "BAJARILAYOTGANLAR"
    },
    "ord_card_summary": {
        "ru": "🎯 <b>РАБОЧИЙ ЗАКАЗ #{id}</b>\n\n<b>Статус:</b> {status}\n<b>Авто:</b> {vtype} (Raqam: {car})\n<b>Оплата:</b> {ptype}\n<b>Сумма:</b> {total}\n\n<b>Услуги:</b>\n{srvs}",
        "uz": "🎯 <b>ISHDAGI BUYURTMA #{id}</b>\n\n<b>Holati:</b> {status}\n<b>Avto:</b> {vtype} (Raqam: {car})\n<b>To'lov:</b> {ptype}\n<b>Summa:</b> {total}\n\n<b>Xizmatlar:</b>\n{srvs}"
    },
    "btn_take_job": {
        "ru": "▶ Взять в работу",
        "uz": "▶ Ishni boshlash"
    },
    "btn_finish_job": {
        "ru": "✅ Завершить",
        "uz": "✅ Tugatish"
    },
    "completed_summary": {
        "ru": "✅ <b>Завершенные заказы</b>\n\nВы успешно выполнили {count} заказов.",
        "uz": "✅ <b>Bajarilgan buyurtmalar</b>\n\nSiz jami {count} ta buyurtma muvaffaqiyatli yakunladingiz."
    },
    "alert_taken": {
        "ru": "⚙️ Заказ взят в работу!",
        "uz": "⚙️ Buyurtma ish jarayoniga olindi!"
    },
    "alert_completed": {
        "ru": "✅ Заказ успешно завершен!",
        "uz": "✅ Buyurtma muvaffaqiyatli yakunlandi!"
    },

    # ── Report Generation
    "report_loading": {
        "ru": "⏳ Создаю отчет... Это может занять пару секунд.",
        "uz": "⏳ Hisobot yaratilmoqda... Bu bir necha soniya olishi mumkin."
    },
    "report_caption": {
        "ru": "📊 Полный отчет по сменам, заказам и сотрудникам.",
        "uz": "📊 Smenalar, buyurtmalar va xodimlar bo'yicha to'liq hisobot."
    },
    "report_error": {
        "ru": "❌ Ошибка генерации: {err}",
        "uz": "❌ Yaratishda xatolik: {err}"
    },

    # ── Manager Management (HEAD only)
    "managers_empty": {
        "ru": "<b>Нет менеджеров.</b>",
        "uz": "<b>Menejerlar yo'q.</b>"
    },
    "managers_list": {
        "ru": "👔 <b>МЕНЕДЖЕРЫ</b>\n\n<b>Выберите действие ниже. Для выбора менеджера вводите номер или имя.</b>",
        "uz": "👔 <b>MENEJERLAR</b>\n\n<b>Quyidagi amalni tanlang. Menejerni tanlash uchun raqam yoki ism kiriting.</b>"
    },
    "btn_add_manager": {
        "ru": "➕ Добавить менеджера",
        "uz": "➕ Menejer qo'shish"
    },
    "select_manager_for_rename": {
        "ru": "✏️ Введите номер или имя менеджера, которому нужно изменить имя:",
        "uz": "✏️ Ism o'zgartiradigan menejer raqami yoki ismini kiriting:"
    },
    "select_manager_for_password": {
        "ru": "🔑 Введите номер или имя менеджера, которому нужно сменить пароль:",
        "uz": "🔑 Parolni o'zgartiradigan menejer raqami yoki ismini kiriting:"
    },
    "select_manager_for_delete": {
        "ru": "❌ Введите номер или имя менеджера, которого нужно удалить:",
        "uz": "❌ O'chiriladigan menejer raqami yoki ismini kiriting:"
    },
    "manager_exists": {
        "ru": "❌ Менеджер с таким именем уже существует.",
        "uz": "❌ Bunday ismli menejer allaqachon mavjud."
    },
    "manager_not_found": {
        "ru": "❌ Менеджер не найден. Введите номер или имя из списка.",
        "uz": "❌ Menejer topilmadi. Ro'yxatdan raqam yoki ism kiriting."
    },
    "manager_action_cancelled": {
        "ru": "❌ Действие отменено.",
        "uz": "❌ Amal bekor qilindi."
    },
    "manager_delete_confirm": {
        "ru": "Удалить менеджера <b>{username}</b>? Это действие нельзя отменить.",
        "uz": "<b>{username}</b> menejeri o'chirilsinmi? Bu amalni qaytarib bo'lmaydi."
    },
    "btn_confirm_delete": {
        "ru": "✅ Да, удалить",
        "uz": "✅ Ha, o'chirish"
    },
    "mgr_rename": {
        "ru": "✏️ Переименовать",
        "uz": "✏️ Nomini o'zgartirish"
    },
    "mgr_change_password": {
        "ru": "🔑 Сменить пароль",
        "uz": "🔑 Parolni o'zgartirish"
    },
    "mgr_delete": {
        "ru": "❌ Удалить",
        "uz": "❌ O'chirish"
    },
    "dashboard_today": {
        "ru": "📅 <b>Дата:</b>",
        "uz": "📅 <b>Sana:</b>"
    },
    "dashboard_orders": {
        "ru": "📋 <b>Заказов сегодня:</b>",
        "uz": "📋 <b>Bugun buyurtmalar:</b>"
    },
    "dashboard_revenue": {
        "ru": "💰 <b>Выручка:</b>",
        "uz": "💰 <b>Daromad:</b>"
    },
    "dashboard_in_progress": {
        "ru": "🚗 <b>В процессе:</b>",
        "uz": "🚗 <b>Jarayonda:</b>"
    },
    "dashboard_shift": {
        "ru": "⏰ <b>Смена:</b>",
        "uz": "⏰ <b>Smena:</b>"
    },
    "dashboard_shift_open": {
        "ru": "🟢 Открыта",
        "uz": "🟢 Ochiq"
    },
    "dashboard_shift_closed": {
        "ru": "🔴 Закрыта",
        "uz": "🔴 Yopiq"
    },
    "dashboard_employees": {
        "ru": "👥 <b>Сотрудников:</b>",
        "uz": "👥 <b>Xodimlar:</b>"
    },
    "dashboard_managers": {
        "ru": "🧑‍💼 <b>Менеджеров:</b>",
        "uz": "🧑‍💼 <b>Menejerlar:</b>"
    },

    # ── Excel Report Labels
    "report_sheet_orders": {
        "ru": "Заказы",
        "uz": "Buyurtmalar"
    },
    "report_sheet_employees": {
        "ru": "Сотрудники",
        "uz": "Xodimlar"
    },
    "report_sheet_services": {
        "ru": "Услуги",
        "uz": "Xizmatlar"
    },
    "report_sheet_cars": {
        "ru": "Авто",
        "uz": "Avtolar"
    },
    "report_sheet_shifts": {
        "ru": "Смены",
        "uz": "Smenalar"
    },
    "report_sheet_expenses": {
        "ru": "Расходы",
        "uz": "Xarajatlar"
    },
    "report_sheet_attendance": {
        "ru": "Посещаемость",
        "uz": "Davomat"
    },
    "report_header_id": {
        "ru": "ID",
        "uz": "ID"
    },
    "report_header_created": {
        "ru": "Дата",
        "uz": "Sana"
    },
    "report_header_date": {
        "ru": "Дата",
        "uz": "Sana"
    },
    "report_header_employee": {
        "ru": "Сотрудник",
        "uz": "Xodim"
    },
    "report_header_car_number": {
        "ru": "Номер авто",
        "uz": "Avto raqami"
    },
    "report_header_vehicle_type": {
        "ru": "Тип авто",
        "uz": "Avto turi"
    },
    "report_header_amount": {
        "ru": "Сумма",
        "uz": "Summa"
    },
    "report_header_status": {
        "ru": "Статус",
        "uz": "Holat"
    },
    "report_header_name": {
        "ru": "Имя",
        "uz": "Ism"
    },
    "report_header_active": {
        "ru": "Активен",
        "uz": "Faol"
    },
    "report_header_orders_count": {
        "ru": "Заказов",
        "uz": "Buyurtmalar"
    },
    "report_header_revenue": {
        "ru": "Выручка",
        "uz": "Tushum"
    },
    "report_header_avg_check": {
        "ru": "Средний чек",
        "uz": "O'rtacha chek"
    },
    "report_header_service": {
        "ru": "Услуга",
        "uz": "Xizmat"
    },
    "report_header_price_type": {
        "ru": "Тип цены",
        "uz": "Narx turi"
    },
    "report_header_price_sedan": {
        "ru": "Седан",
        "uz": "Sedan"
    },
    "report_header_price_suv": {
        "ru": "Джип/SUV",
        "uz": "Jeep/SUV"
    },
    "report_header_price_minivan": {
        "ru": "Минивэн",
        "uz": "Miniven"
    },
    "report_header_orders_count_short": {
        "ru": "Кол-во",
        "uz": "Soni"
    },
    "report_header_car_revenue": {
        "ru": "Выручка авто",
        "uz": "Avto tushumi"
    },
    "report_header_last_visit": {
        "ru": "Последний визит",
        "uz": "Oxirgi tashrif"
    },
    "report_header_regular": {
        "ru": "Постоянный",
        "uz": "Doimiy"
    },
    "report_header_contact": {
        "ru": "Контакт",
        "uz": "Kontakt"
    },
    "report_header_visits": {
        "ru": "Визитов",
        "uz": "Tashriflar"
    },
    "report_header_shift_opened": {
        "ru": "Открыта",
        "uz": "Ochilgan"
    },
    "report_header_shift_closed": {
        "ru": "Закрыта",
        "uz": "Yopilgan"
    },
    "report_header_shift_status": {
        "ru": "Статус смены",
        "uz": "Smena holati"
    },
    "report_header_description": {
        "ru": "Описание",
        "uz": "Izoh"
    },
    "report_header_created_by": {
        "ru": "Кем создано",
        "uz": "Kim yaratdi"
    },
    "report_header_shift": {
        "ru": "Смена",
        "uz": "Smena"
    },
    "report_header_check_in": {
        "ru": "Пришёл",
        "uz": "Keldi"
    },
    "report_header_check_out": {
        "ru": "Ушёл",
        "uz": "Ketdi"
    },
    "report_header_updated_by": {
        "ru": "Кто отметил",
        "uz": "Kim belgiladi"
    },
    "report_vehicle_sedan": {
        "ru": "Седан",
        "uz": "Sedan"
    },
    "report_vehicle_suv": {
        "ru": "Джип/SUV",
        "uz": "Jeep/SUV"
    },
    "report_vehicle_minivan": {
        "ru": "Минивэн",
        "uz": "Miniven"
    },
    "report_status_completed": {
        "ru": "Завершен",
        "uz": "Yakunlangan"
    },
    "report_status_in_progress": {
        "ru": "В работе",
        "uz": "Jarayonda"
    },
    "report_status_pending": {
        "ru": "Ожидает",
        "uz": "Kutilmoqda"
    },
    "report_shift_open": {
        "ru": "Открыта",
        "uz": "Ochiq"
    },
    "report_shift_closed": {
        "ru": "Закрыта",
        "uz": "Yopiq"
    },
    "report_yes": {
        "ru": "Да",
        "uz": "Ha"
    },
    "report_no": {
        "ru": "Нет",
        "uz": "Yo'q"
    },
    "report_old_price": {
        "ru": "Старая цена",
        "uz": "Eski narx"
    },
    "report_new_price": {
        "ru": "Новая цена",
        "uz": "Yangi narx"
    },

    # ── Finances Sheet
    "report_sheet_finances": {
        "ru": "Финансы",
        "uz": "Moliya"
    },
    "report_header_week": {
        "ru": "Неделя",
        "uz": "Hafta"
    },
    "report_header_period": {
        "ru": "Период",
        "uz": "Davr"
    },
    "report_header_expenses": {
        "ru": "Расходы",
        "uz": "Xarajatlar"
    },
    "report_header_profit": {
        "ru": "Прибыль",
        "uz": "Foyda"
    },
    "report_finances_total": {
        "ru": "ИТОГО",
        "uz": "JAMI"
    },
    "report_header_total": {
        "ru": "Итого",
        "uz": "Jami"
    },
    "emp_delete_error": {
        "ru": "❌ Ошибка при удалении сотрудника",
        "uz": "❌ Xodimni o'chirishda xatolik"
    },
    "menu_compare_tenants": {
        "ru": "📊 Сравнить автомойки",
        "uz": "📊 Avtomoykalarni solishtirish"
    },
    "menu_switch_tenant": {
        "ru": "🔄 Переключить автомойку",
        "uz": "🔄 Avtomoykani almashtirish"
    },
    "order_cancelled": {
        "ru": "❌ Создание заказа отменено.",
        "uz": "❌ Buyurtma yaratish bekor qilindi."
    },

    # ── Edit Order (MANAGER only)
    "edit_order": {
        "ru": "✏️ Редактировать заказ",
        "uz": "✏️ Buyurtmani o'zgartirish"
    },
    "edit_action_car": {
        "ru": "🚗 Номер авто",
        "uz": "🚗 Avto raqami"
    },
    "edit_action_name": {
        "ru": "👤 Имя клиента",
        "uz": "👤 Mijoz ismi"
    },
    "edit_action_services": {
        "ru": "🧽 Услуги",
        "uz": "🧽 Xizmatlar"
    },
    "edit_action_employee": {
        "ru": "👷 Сотрудник",
        "uz": "👷 Xodim"
    },
    "edit_action_vehicle_type": {
        "ru": "🚙 Тип авто",
        "uz": "🚙 Avto turi"
    },
    "edit_ready": {
        "ru": "✅ Готово",
        "uz": "✅ Tayyor"
    },
    "edit_select_order": {
        "ru": "✏️ <b>Выберите заказ для редактирования:</b>",
        "uz": "✏️ <b>O'zgartirish uchun buyurtmani tanlang:</b>"
    },
    "edit_choose_action": {
        "ru": "✏️ <b>Что хотите изменить в заказе #{order_id}?</b>\n\nТекущие данные:\n🚗 Номер: {car_number}\n👤 Клиент: {client_name}\n🚙 Тип: {vehicle_type}\n🧽 Услуги: {services_text}\n👷 Сотрудник: {employee_name}\n💰 Сумма: {total}",
        "uz": "✏️ <b>#{order_id}-buyurtmani nima o'zgartirmoqchisiz?</b>\n\nJoriy ma'lumotlar:\n🚗 Raqam: {car_number}\n👤 Mijoz: {client_name}\n🚙 Tur: {vehicle_type}\n🧽 Xizmatlar: {services_text}\n👷 Xodim: {employee_name}\n💰 Summa: {total}"
    },
    "edit_saved": {
        "ru": "✅ <b>Заказ #{order_id} обновлён!</b>",
        "uz": "✅ <b>#{order_id}-buyurtma yangilandi!</b>"
    },
    "edit_car_number_prompt": {
        "ru": "Введите новый <b>номер авто</b>\n📸 Или отправьте <b>фото номера</b>\n(или нажмите Пропустить ⏭):",
        "uz": "Yangi <b>avto raqamini</b> kiriting\n📸 Yoki <b>raqam fotosini</b> yuboring\n(yoki O'tkazib yuborish ⏭):"
    },
    "edit_client_name_prompt": {
        "ru": "Введите новое <b>имя клиента</b> (или нажмите Пропустить ⏭):",
        "uz": "Yangi <b>mijoz ismini</b> kiriting (yoki O'tkazib yuborish ⏭):"
    },
    "edit_vehicle_type_prompt": {
        "ru": "Выберите новый <b>тип авто</b>:",
        "uz": "Yangi <b>avto turini</b> tanlang:"
    },
    "edit_no_active_orders": {
        "ru": "Нет активных заказов для редактирования.",
        "uz": "O'zgartirish uchun faol buyurtmalar yo'q."
    },

    # ── Attendance Quick Actions
    "btn_ready": {
        "ru": "✅ Готово",
        "uz": "✅ Tayyor"
    },
    "att_mark_all_in": {
        "ru": "✅ Отметить всех",
        "uz": "✅ Barchasini belgilash"
    },
    "att_mark_all_out": {
        "ru": "🚪 Все ушли",
        "uz": "🚪 Hammasi ketdi"
    },
    "att_mark_all_absent": {
        "ru": "❌ Никто не пришёл",
        "uz": "❌ Hech kim kelmadi"
    },
    "att_mass_in_done": {
        "ru": "✅ <b>Все отмечены как пришедшие</b>",
        "uz": "✅ <b>Barcha kelgan deb belgilandi</b>"
    },
    "att_mass_out_done": {
        "ru": "🚪 <b>Все ушли</b>",
        "uz": "🚪 <b>Hammasi ketdi</b>"
    },
    "att_mass_absent_done": {
        "ru": "❌ <b>Все отмечены как отсутствующие</b>",
        "uz": "❌ <b>Barcha kelmagan deb belgilandi</b>"
    },
    "attendance_prompt_more": {
        "ru": "👇 Нажмите на сотрудника для отметки, или ✅ Готово",
        "uz": "👇 Belgilash uchun xodimni bosing yoki ✅ Tayyor"
    },
    "menu_quick_checkin": {
        "ru": "✅ Отметить приход",
        "uz": "✅ Kelganni belgilash"
    },
    "no_eligible_action": {
        "ru": "Нет подходящих сотрудников для этого действия.",
        "uz": "Bu harakat uchun mos xodimlar yo'q."
    },

    # ── New Report v2 keys
    "report_sheet_summary": {
        "ru": "📊 Сводка",
        "uz": "📊 Xulosa"
    },
    "report_header_payment": {
        "ru": "Оплата",
        "uz": "To'lov"
    },
    "report_header_discount": {
        "ru": "Скидка",
        "uz": "Chegirma"
    },
    "report_header_services_list": {
        "ru": "Услуги",
        "uz": "Xizmatlar"
    },
    "report_header_shifts_count": {
        "ru": "Смен",
        "uz": "Smenalar"
    },
    "report_header_total_spent": {
        "ru": "Потрачено всего",
        "uz": "Jami sarflangan"
    },
    "report_summary_revenue": {
        "ru": "Выручка",
        "uz": "Tushum"
    },
    "report_summary_expenses": {
        "ru": "Расходы",
        "uz": "Xarajatlar"
    },
    "report_summary_profit": {
        "ru": "Прибыль",
        "uz": "Foyda"
    },
    "report_summary_orders": {
        "ru": "Заказов",
        "uz": "Buyurtmalar"
    },
    "report_summary_avg_check": {
        "ru": "Средний чек",
        "uz": "O'rtacha chek"
    },
    "report_summary_top_services": {
        "ru": "🏆 Топ-3 услуги",
        "uz": "🏆 Top-3 xizmatlar"
    },
    "report_summary_top_employees": {
        "ru": "👑 Топ-3 сотрудника",
        "uz": "👑 Top-3 xodimlar"
    },
    "report_summary_regular_clients": {
        "ru": "⭐ Постоянных клиентов",
        "uz": "⭐ Doimiy mijozlar"
    },
    "report_weekly": {
        "ru": "📅 За неделю",
        "uz": "📅 Haftalik"
    },
    "report_monthly": {
        "ru": "📅 За месяц",
        "uz": "📅 Oylik"
    },
    "report_alltime": {
        "ru": "📅 Вся история",
        "uz": "📅 Butun tarix"
    },
    "report_archive": {
        "ru": "📂 Архив",
        "uz": "📂 Arxiv"
    },
    "report_choice_prompt": {
        "ru": "📊 Выберите период для отчета:",
        "uz": "📊 Hisobot uchun davrni tanlang:"
    },
    "report_archive_empty": {
        "ru": "📂 Архив пуст. Сначала создайте отчет.",
        "uz": "📂 Arxiv bo'sh. Avval hisobot yarating."
    },
    "report_archive_title": {
        "ru": "📂 <b>Архив отчетов</b>\n\nВыберите тип отчета:",
        "uz": "📂 <b>Hisobotlar arxivi</b>\n\nHisobot turini tanlang:"
    },
    "archive_weekly_type": {
        "ru": "📅 Недельные отчеты",
        "uz": "📅 Haftalik hisobotlar"
    },
    "archive_monthly_type": {
        "ru": "📅 Месячные отчеты",
        "uz": "📅 Oylik hisobotlar"
    },
    "archive_select_report": {
        "ru": "📂 <b>Архив {type} отчетов</b>\n\nВыберите отчет:",
        "uz": "📂 <b>{type} hisobotlar arxivi</b>\n\nHisobotni tanlang:"
    },

    # ── Car types management ─────────────────────────────────────────────────
    "menu_car_types": {
        "ru": "🚗 Типы машин",
        "uz": "🚗 Avtomobil turlari"
    },
    "car_type_list_title": {
        "ru": "🚗 <b>Типы машин</b>\n\n{types}",
        "uz": "🚗 <b>Avtomobil turlari</b>\n\n{types}"
    },
    "car_type_list_empty": {
        "ru": "Нет доступных типов машин.",
        "uz": "Avtomobil turlari mavjud emas."
    },
    "car_type_actions": {
        "ru": "➕ Добавить    ✏️ Изменить    🗑 Удалить    🔙 Назад",
        "uz": "➕ Qo'shish    ✏️ Tahrirlash    🗑 O'chirish    🔙 Orqaga"
    },
    "car_type_add": {
        "ru": "➕ Добавить тип",
        "uz": "➕ Tur qo'shish"
    },
    "car_type_edit": {
        "ru": "✏️ Изменить тип",
        "uz": "✏️ Turni tahrirlash"
    },
    "car_type_delete": {
        "ru": "🗑 Удалить тип",
        "uz": "🗑 Turni o'chirish"
    },
    "car_type_prompt_name_ru": {
        "ru": "📝 Введите название типа на <b>русском</b>:",
        "uz": "📝 Tur nomini <b>rus tilida</b> kiriting:"
    },
    "car_type_prompt_name_uz": {
        "ru": "📝 Введите название типа на <b>узбекском</b>:",
        "uz": "📝 Tur nomini <b>o'zbek tilida</b> kiriting:"
    },
    "car_type_prompt_icon": {
        "ru": "Выберите иконку для типа машины или отправьте свой эмодзи:",
        "uz": "Avtomobil turi uchun ikonkani tanlang yoki o'z emojingizni yuboring:"
    },
    "car_type_added": {
        "ru": "✅ Тип «{name}» успешно добавлен!",
        "uz": "✅ «{name}» turi muvaffaqiyatli qo'shildi!"
    },
    "car_type_edited": {
        "ru": "✅ Тип «{name}» обновлён!",
        "uz": "✅ «{name}» turi yangilandi!"
    },
    "car_type_deleted": {
        "ru": "🗑 Тип «{name}» удалён.",
        "uz": "🗑 «{name}» turi o'chirildi."
    },
    "car_type_cant_delete_used": {
        "ru": "❌ Нельзя удалить тип «{name}» — он используется в заказах или ценах услуг.",
        "uz": "❌ «{name}» turini o'chirib bo'lmaydi — u buyurtmalarda yoki xizmat narxlarida ishlatilgan."
    },
    "car_type_cant_delete_builtin": {
        "ru": "❌ Нельзя удалить встроенный тип «{name}».",
        "uz": "❌ «{name}» o'rnatilgan turni o'chirib bo'lmaydi."
    },
    "car_type_select_for_edit": {
        "ru": "✏️ Выберите тип для изменения:",
        "uz": "✏️ Tahrirlash uchun turni tanlang:"
    },
    "car_type_select_for_delete": {
        "ru": "🗑 Выберите тип для удаления:",
        "uz": "🗑 O'chirish uchun turni tanlang:"
    },
    "car_type_edit_field": {
        "ru": "✏️ Что изменить для «{name}»?",
        "uz": "✏️ «{name}» uchun nimani o'zgartirish kerak?"
    },
    "car_type_edit_name_ru": {
        "ru": "📝 Название (рус)",
        "uz": "📝 Nomi (rus)"
    },
    "car_type_edit_name_uz": {
        "ru": "📝 Название (узб)",
        "uz": "📝 Nomi (o'zb)"
    },
    "car_type_edit_icon": {
        "ru": "🎨 Иконку",
        "uz": "🎨 Ikonka"
    },
    "car_type_confirm_delete": {
        "ru": "⚠️ Удалить тип «{name}»? Это действие нельзя отменить.",
        "uz": "⚠️ «{name}» turini o'chirilsinmi? Bu amalni qaytarib bo'lmaydi."
    },
    "car_type_icon_chooser": {
        "ru": "🚗 🚙 🚐 🚛 🚌 🏎 🚕 🛻",
        "uz": "🚗 🚙 🚐 🚛 🚌 🏎 🚕 🛻"
    },
    "car_type_slug_taken": {
        "ru": "❌ Тип с таким названием уже существует. Попробуйте другое название.",
        "uz": "❌ Bunday nomli tur mavjud. Boshqa nom kiriting."
    },

    # ── Service management (dynamic price prompts) ───────────────────────────
    "ask_price_for_type": {
        "ru": "🪙 Введите цену для <b>{type_name}</b> (число):",
        "uz": "🪙 <b>{type_name}</b> uchun narxni kiriting (raqam):"
    },
    "price_unchanged": {
        "ru": "Оставить без изменений",
        "uz": "O'zgarishsiz qoldirish"
    },
    "service_price_updated": {
        "ru": "✅ Цена для {type_name} обновлена!",
        "uz": "✅ {type_name} uchun narx yangilandi!"
    },
    "ocr_recognized": {
        "ru": "Распознано",
        "uz": "Aniqlandi"
    },
    "ocr_failed": {
        "ru": "Не удалось распознать номер. Попробуйте ещё раз или введите вручную:",
        "uz": "Raqamni aniqlab bo'lmadi. Qayta urinib ko'ring yoki qo'lda kiriting:"
    },
    "not_specified": {
        "ru": "Не указан",
        "uz": "Ko'rsatilmagan"
    },
    "not_assigned": {
        "ru": "Не назначен",
        "uz": "Tayinlanmagan"
    },
}

def t(lang: str, key: str, **kwargs) -> str:
    """Get translated text by language and key with optional format arguments."""
    text = TEXTS.get(key, {}).get(lang, key)
    if kwargs:
        text = text.format(**kwargs)
    return text
