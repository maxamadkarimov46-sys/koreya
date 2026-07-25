# ============================================================
#  config.py  –  Token va Admin sozlamalari
#  Railway (yoki istalgan hosting) uchun barcha maxfiy
#  qiymatlar Environment Variables orqali o'qiladi.
# ============================================================

import os

BOT_TOKEN = os.getenv("BOT_TOKEN")            # Railway > Variables > BOT_TOKEN
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))    # Railway > Variables > ADMIN_ID
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "")  # masalan: ergashevvv_14 (@ belgisisiz)

# Database fayl nomi (Railway Volume ulangan bo'lsa, o'sha yo'lni ko'rsating,
# masalan: /data/mobile_shop.db — pastdagi izohga qarang)
DB_NAME = os.getenv("DB_NAME", "mobile_shop.db")

if not BOT_TOKEN:
    raise RuntimeError(
        "BOT_TOKEN topilmadi! Railway loyihangizda Variables bo'limiga "
        "BOT_TOKEN ni qo'shing."
    )

if not ADMIN_ID:
    raise RuntimeError(
        "ADMIN_ID topilmadi! Railway loyihangizda Variables bo'limiga "
        "ADMIN_ID ni qo'shing (o'z Telegram ID'ingiz, @userinfobot orqali oling)."
    )
