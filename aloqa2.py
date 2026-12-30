import os
import sys
import asyncio
import logging
from urllib.parse import urlencode
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart, Command
from aiogram.types import (
    WebAppInfo,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    MenuButtonWebApp
)

BOT_TOKEN = "8915926582:AAFqznoOkz7khFh4zSUc3-NdLzjJDngDmH8"

# 1-ilova: CS2 Voice Hub
VOICE_HUB_URL = "https://asusvivobook13500-a11y.github.io/aloqa-tg/"

# 2-ilova: CS2 Random / Sastav & Turnir
TURNIR_APP_URL = "https://asusvivobook13500-a11y.github.io/cs9/"

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start_handler(message: types.Message):
    user_id = message.from_user.id
    user_name = message.from_user.first_name or "Player"
    username = message.from_user.username or user_name

    params = urlencode({"tg_id": user_id, "tg_nick": username})
    voice_app_url = f"{VOICE_HUB_URL}?{params}"
    turnir_app_url = f"{TURNIR_APP_URL}?{params}"

    inline_kb = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🎧 Voice Hub",
                web_app=WebAppInfo(url=voice_app_url)
            ),
            InlineKeyboardButton(
                text="🎲 CS2 Random",
                web_app=WebAppInfo(url=turnir_app_url)
            )
        ]
    ])

    await message.answer(
        f"Salom, <b>{user_name}</b>! 🔥\n"
        f"Sizning Telegram ID: <code>{user_id}</code>\n\n"
        "Kerakli ilovani tanlang:",
        reply_markup=inline_kb,
        parse_mode="HTML"
    )


# --- BOTNI QAYTA ISHGA TUSHIRISH (RESTART) ---
@dp.message(Command("restart"))
async def restart_bot(message: types.Message):
    await message.answer("🔄 Bot qayta ishga tushirilmoqda...")
    await asyncio.sleep(1)

    python = sys.executable
    os.execl(python, python, *sys.argv)


# --- BOTNI TO'XTATISH / O'CHIRISH (STOP) ---
@dp.message(Command("stop"))
async def stop_bot(message: types.Message):
    await message.answer("🛑 Bot butunlay o'chirildi (To'xtatildi).")
    await asyncio.sleep(1)

    await bot.session.close()
    sys.exit(0)


async def on_startup(bot: Bot):
    await bot.set_chat_menu_button(
        menu_button=MenuButtonWebApp(
            text="CS2 Hub",
            web_app=WebAppInfo(url=VOICE_HUB_URL)
        )
    )
    print("Bot ishga tushdi! CS2 Random havolasi ulandi.")


async def main():
    dp.startup.register(on_startup)
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot to'xtatildi.")