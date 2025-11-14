from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import requests

# Replace this with your actual Telegram Bot Token
BOT_TOKEN = "8471238207:AAHTk1lKD-bLSVWJDCY5QZo0DpNC95c6oNA"

# Replace this with your Pixabay API Key (create one free at pixabay.com)
PIXABAY_API_KEY = "52725793-09cb22a357026029e37be2b44"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Hi! I can help you find images and transparent PNGs.\n\n"
        "Use:\n"
        "🔍 /search <keyword> - to find photos\n"
        "🌈 /png <keyword> - to find transparent PNGs"
    )

async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Usage: /search <keyword>")
        return
    q = "+".join(context.args)
    url = f"https://pixabay.com/api/?key={PIXABAY_API_KEY}&q={q}&image_type=photo&per_page=3"
    r = requests.get(url).json()

    if not r.get("hits"):
        await update.message.reply_text("❌ No results found.")
        return

    for img in r["hits"]:
        btns = InlineKeyboardMarkup(
            [[
                InlineKeyboardButton("🔗 Source", url=img["pageURL"]),
                InlineKeyboardButton("⬇️ Download", url=img["largeImageURL"])
            ]]
        )
        await update.message.reply_photo(img["webformatURL"], caption=img["tags"], reply_markup=btns)

async def png(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Usage: /png <keyword>")
        return
    q = "+".join(context.args)
    url = f"https://pixabay.com/api/?key={PIXABAY_API_KEY}&q={q}&image_type=photo&per_page=3&transparent=true"
    r = requests.get(url).json()

    if not r.get("hits"):
        await update.message.reply_text("❌ No PNGs found.")
        return

    for img in r["hits"]:
        btns = InlineKeyboardMarkup(
            [[
                InlineKeyboardButton("🔗 Source", url=img["pageURL"]),
                InlineKeyboardButton("⬇️ Download", url=img["largeImageURL"])
            ]]
        )
        await update.message.reply_photo(img["webformatURL"], caption=img["tags"], reply_markup=btns)

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("search", search))
    app.add_handler(CommandHandler("png", png))

    print("🤖 Bot running…")
    app.run_polling()

if __name__ == "__main__":
    main()
