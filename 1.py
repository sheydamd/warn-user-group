import logging
import asyncio
import nest_asyncio
from telegram import ForceReply, Update
import requests
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters
TOKEN = "your-token"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logging.getLogger("httpx").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    await update.message.reply_html(
        rf"Hi {user.mention_html()}!",
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("Help!")


async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message.text == "hi":
        await update.message.reply_text("hello")
    elif update.message.text == "bye":
        await update.message.reply_text("bye")
    else:
        await update.message.reply_text(update.message.text)


async def check_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    with open("a.txt", "r", encoding="utf-8") as file:
        banned_words = [line.strip().lower() for line in file.readlines()]
    for words in banned_words:
        if update.message.text == words:
            user = update.effective_user
            await update.message.reply_text(
                f"⚠️ @{user.username or user.id} پیامت شامل کلمات ممنوعه بود.\nاین یک هشدار است."
            )

async def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, check_message))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    print("✅ ربات در حال اجراست...")
    await app.run_polling()
if __name__ == "__main__":
    nest_asyncio.apply()
    asyncio.get_event_loop().run_until_complete(main())