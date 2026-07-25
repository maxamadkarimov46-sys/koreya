# ============================================================
#  buttons.py  –  Barcha tugmalar (aiogram 3.x to'g'ri sintaksis)
# ============================================================

from aiogram.types import (
    ReplyKeyboardMarkup, KeyboardButton,
    InlineKeyboardMarkup, InlineKeyboardButton,
)
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
from config import ADMIN_USERNAME

# ─────────────────────────────────────────────
#  Ko'p tilli matnlar
# ─────────────────────────────────────────────
TEXTS = {
    "uz": {
        "search":        "🔍 Qidirish",
        "accessories":   "🎧 Aksessuarlar",
        "phones":        "📱 Telefonlar",
        "ipads":         "🖥 Ipadlar",
        "cart":          "🛒 Savatcha",
        "orders":        "📦 Buyurtmalarim",
        "admin":         "👨‍💼 Admin",
        "ad_send":       "📢 Reklama yuborish",
        "stats":         "📊 Statistika",
        "add_gadget":    "➕ Gadjet qo'shish",
        "promo":         "🎁 Aksiya",
        "order_btn":     "✅ Buyurtma berish",
        "add_cart_btn":  "🛒 Savatchaga",
        "order_item":    "✅ Buyurtma berish",
        "cancel_order":  "❌ Bekor qilish",
        "confirm":       "✅ Tasdiqlash",
        "cancel":        "❌ Bekor qilish",
        "cat_phone":     "📱 Telefon",
        "cat_ipad":      "🖥 iPad",
        "cat_acc":       "🎧 Aksessuar",
        "enter_search":  "🔍 Izlayotgan mahsulot nomini kiriting:",
        "not_found":     "❌ Bu mahsulot topilmadi.",
        "no_products":   "📭 Hozircha mahsulot yo'q.",
        "added_cart":    "✅ Savatchaga qo'shildi!",
        "cart_empty":    "🛒 Savatchangiz bo'sh.",
        "orders_empty":  "📦 Hali buyurtma bermagansiz.",
        "order_done":    "✅ Buyurtmangiz qabul qilindi!",
        "order_cancelled": "❌ Buyurtma bekor qilindi.",
        "enter_photo_desc": "📸 Endi rasm va izoh yuboring:",
        "enter_name":    "📝 Mahsulot nomini kiriting:",
        "enter_promo":   "🎁 Aksiya matni yoki rasmini yuboring:",
        "promo_added":   "✅ Aksiya qo'shildi!",
        "ad_prompt":     "📢 Reklama matnini yoki rasmini yuboring:",
        "ad_confirm":    "Reklamani yuborasizmi?",
        "ad_sent":       "✅ Reklama barcha foydalanuvchilarga yuborildi!",
        "product_added": "✅ Mahsulot qo'shildi!",
        "help_text":     "👨‍💼 Admin bilan bog'lanish:",
        "lang_choose":   "🌐 Tilni tanlang / Choose language / Выберите язык:",
        "lang_set":      "✅ Til o'zgartirildi!",
        "welcome":       "👋 Mobile Shop botga xush kelibsiz!\n\nQuyidagi bo'limlardan birini tanlang:",
        "admin_welcome": "👑 Admin paneliga xush kelibsiz!",
    },
    "ru": {
        "search":        "🔍 Поиск",
        "accessories":   "🎧 Аксессуары",
        "phones":        "📱 Телефоны",
        "ipads":         "🖥 Айпады",
        "cart":          "🛒 Корзина",
        "orders":        "📦 Мои заказы",
        "admin":         "👨‍💼 Админ",
        "ad_send":       "📢 Отправить рекламу",
        "stats":         "📊 Статистика",
        "add_gadget":    "➕ Добавить гаджет",
        "promo":         "🎁 Акция",
        "order_btn":     "✅ Заказать",
        "add_cart_btn":  "🛒 В корзину",
        "order_item":    "✅ Заказать",
        "cancel_order":  "❌ Отменить",
        "confirm":       "✅ Подтвердить",
        "cancel":        "❌ Отменить",
        "cat_phone":     "📱 Телефон",
        "cat_ipad":      "🖥 iPad",
        "cat_acc":       "🎧 Аксессуар",
        "enter_search":  "🔍 Введите название товара:",
        "not_found":     "❌ Товар не найден.",
        "no_products":   "📭 Товаров пока нет.",
        "added_cart":    "✅ Добавлено в корзину!",
        "cart_empty":    "🛒 Корзина пуста.",
        "orders_empty":  "📦 Заказов пока нет.",
        "order_done":    "✅ Заказ принят!",
        "order_cancelled": "❌ Заказ отменён.",
        "enter_photo_desc": "📸 Отправьте фото и описание:",
        "enter_name":    "📝 Введите название товара:",
        "enter_promo":   "🎁 Отправьте текст или фото акции:",
        "promo_added":   "✅ Акция добавлена!",
        "ad_prompt":     "📢 Отправьте текст или фото рекламы:",
        "ad_confirm":    "Отправить рекламу?",
        "ad_sent":       "✅ Реклама отправлена всем пользователям!",
        "product_added": "✅ Товар добавлен!",
        "help_text":     "👨‍💼 Связаться с администратором:",
        "lang_choose":   "🌐 Tilni tanlang / Choose language / Выберите язык:",
        "lang_set":      "✅ Язык изменён!",
        "welcome":       "👋 Добро пожаловать в Mobile Shop!\n\nВыберите раздел:",
        "admin_welcome": "👑 Добро пожаловать в панель администратора!",
    },
    "kk": {
        "search":        "🔍 Іздеу",
        "accessories":   "🎧 Аксессуарлар",
        "phones":        "📱 Телефондар",
        "ipads":         "🖥 Айпадтар",
        "cart":          "🛒 Себет",
        "orders":        "📦 Тапсырыстарым",
        "admin":         "👨‍💼 Әкімші",
        "ad_send":       "📢 Жарнама жіберу",
        "stats":         "📊 Статистика",
        "add_gadget":    "➕ Гаджет қосу",
        "promo":         "🎁 Акция",
        "order_btn":     "✅ Тапсырыс беру",
        "add_cart_btn":  "🛒 Себетке",
        "order_item":    "✅ Тапсырыс беру",
        "cancel_order":  "❌ Бас тарту",
        "confirm":       "✅ Растау",
        "cancel":        "❌ Бас тарту",
        "cat_phone":     "📱 Телефон",
        "cat_ipad":      "🖥 iPad",
        "cat_acc":       "🎧 Аксессуар",
        "enter_search":  "🔍 Тауар атауын енгізіңіз:",
        "not_found":     "❌ Тауар табылмады.",
        "no_products":   "📭 Әзірге тауар жоқ.",
        "added_cart":    "✅ Себетке қосылды!",
        "cart_empty":    "🛒 Себет бос.",
        "orders_empty":  "📦 Тапсырыс жоқ.",
        "order_done":    "✅ Тапсырыс қабылданды!",
        "order_cancelled": "❌ Тапсырыс бас тартылды.",
        "enter_photo_desc": "📸 Фото мен сипаттама жіберіңіз:",
        "enter_name":    "📝 Тауар атауын енгізіңіз:",
        "enter_promo":   "🎁 Акция мәтінін немесе суретін жіберіңіз:",
        "promo_added":   "✅ Акция қосылды!",
        "ad_prompt":     "📢 Жарнама мәтінін немесе суретін жіберіңіз:",
        "ad_confirm":    "Жарнаманы жіберу керек пе?",
        "ad_sent":       "✅ Жарнама барлық қолданушыларға жіберілді!",
        "product_added": "✅ Тауар қосылды!",
        "help_text":     "👨‍💼 Әкімшімен байланысу:",
        "lang_choose":   "🌐 Tilni tanlang / Choose language / Выберите язык:",
        "lang_set":      "✅ Тіл өзгертілді!",
        "welcome":       "👋 Mobile Shop ботына қош келдіңіз!\n\nБөлімді таңдаңыз:",
        "admin_welcome": "👑 Әкімші панеліне қош келдіңіз!",
    },
}


def t(lang: str, key: str) -> str:
    return TEXTS.get(lang, TEXTS["uz"]).get(key, key)


# ─────────────────────────────────────────────
#  Foydalanuvchi – Asosiy menyu
# ─────────────────────────────────────────────
def user_main_menu(lang: str = "uz") -> ReplyKeyboardMarkup:
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(text=t(lang, "search")),
        KeyboardButton(text=t(lang, "phones")),
    )
    builder.row(
        KeyboardButton(text=t(lang, "ipads")),
        KeyboardButton(text=t(lang, "accessories")),
    )
    builder.row(
        KeyboardButton(text=t(lang, "cart")),
        KeyboardButton(text=t(lang, "orders")),
    )
    builder.row(
        KeyboardButton(text=t(lang, "admin")),
    )
    return builder.as_markup(resize_keyboard=True)


# ─────────────────────────────────────────────
#  Admin menyu
# ─────────────────────────────────────────────
def admin_main_menu(lang: str = "uz") -> ReplyKeyboardMarkup:
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(text=t(lang, "ad_send")),
        KeyboardButton(text=t(lang, "stats")),
    )
    builder.row(
        KeyboardButton(text=t(lang, "add_gadget")),
        KeyboardButton(text=t(lang, "promo")),
    )
    return builder.as_markup(resize_keyboard=True)


# ─────────────────────────────────────────────
#  Kategoriya tanlash (admin uchun gadjet qo'shish)
# ─────────────────────────────────────────────
def category_inline(lang: str = "uz") -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text=t(lang, "cat_phone"), callback_data="cat_phone"),
        InlineKeyboardButton(text=t(lang, "cat_ipad"),  callback_data="cat_ipad"),
        InlineKeyboardButton(text=t(lang, "cat_acc"),   callback_data="cat_acc"),
    )
    return builder.as_markup()


# ─────────────────────────────────────────────
#  Mahsulot kartochkasi uchun inline tugmalar
# ─────────────────────────────────────────────
def product_inline(product_id: int, lang: str = "uz") -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text=t(lang, "order_btn"),    callback_data=f"order_{product_id}"),
        InlineKeyboardButton(text=t(lang, "add_cart_btn"), callback_data=f"cart_{product_id}"),
    )
    return builder.as_markup()


# ─────────────────────────────────────────────
#  Savatcha – mahsulot uchun tugmalar
# ─────────────────────────────────────────────
def cart_item_inline(cart_id: int, product_id: int, lang: str = "uz") -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text=t(lang, "order_item"), callback_data=f"order_{product_id}"),
    )
    builder.row(
        InlineKeyboardButton(text="🗑 O'chirish", callback_data=f"remove_cart_{cart_id}"),
    )
    return builder.as_markup()


# ─────────────────────────────────────────────
#  Buyurtma – bekor qilish tugmasi
# ─────────────────────────────────────────────
def order_item_inline(order_id: int, lang: str = "uz") -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text=t(lang, "cancel_order"), callback_data=f"cancel_order_{order_id}"),
    )
    return builder.as_markup()


# ─────────────────────────────────────────────
#  Reklama tasdiqlash
# ─────────────────────────────────────────────
def confirm_ad_inline(lang: str = "uz") -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text=t(lang, "confirm"), callback_data="ad_confirm"),
        InlineKeyboardButton(text=t(lang, "cancel"),  callback_data="ad_cancel"),
    )
    return builder.as_markup()


# ─────────────────────────────────────────────
#  Til tanlash
# ─────────────────────────────────────────────
def language_inline() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="🇺🇿 O'zbek",  callback_data="lang_uz"),
        InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang_ru"),
        InlineKeyboardButton(text="🇰🇿 Қазақша", callback_data="lang_kk"),
    )
    return builder.as_markup()


# ─────────────────────────────────────────────
#  Help – admin havolasi
# ─────────────────────────────────────────────
def help_inline() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="👨‍💼 Admin", url=f"https://t.me/{ADMIN_USERNAME.lstrip('@')}"),
    )
    return builder.as_markup()
