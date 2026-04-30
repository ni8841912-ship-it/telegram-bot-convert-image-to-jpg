import logging
import os
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    CommandHandler,
    ContextTypes,
    filters
)
from PIL import Image

# 🔑 Your bot token
TOKEN = "8689794527:AAGUrENfYr3wzaccMx8XZvmcUkAS9PGOjVo"

# Logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# ▶️ Start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "👋 Welcome!\n\n"
        "📸 Send me any image\n"
        "🔄 I will convert it to JPG and send back\n\n"
        "✅ Supported: PNG, WEBP, etc."
    )
    await update.message.reply_text(text)

# 📸 Handle image
async def handle_image(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        message = update.message

        # Get file
        if message.photo:
            file = await message.photo[-1].get_file()
            input_path = "input.png"
        elif message.document:
            file = await message.document.get_file()
            input_path = message.document.file_name
        else:
            return

        await file.download_to_drive(input_path)

        # Convert to JPG
        output_path = "output.jpg"
        image = Image.open(input_path).convert("RGB")
        image.save(output_path, "JPEG")

        # Send back
        with open(output_path, "rb") as f:
            await message.reply_document(document=f, filename="converted.jpg")

        # Clean up
        os.remove(input_path)
        os.remove(output_path)

    except Exception as e:
        await update.message.reply_text(f"❌ Error: {e}")

# 🚀 Run bot
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    # Commands
    app.add_handler(CommandHandler("start", start))

    # Image handler
    app.add_handler(MessageHandler(filters.PHOTO | filters.Document.IMAGE, handle_image))

    print("🤖 Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()