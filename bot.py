# ============================================
# TELEGRAM TO WHATSAPP SHARE BOT
# FULL READY CODE
# ============================================

import os
import urllib.parse

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup
)

from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    ContextTypes,
    filters
)

# ============================================
# BOT TOKEN FROM RENDER ENVIRONMENT
# ============================================

BOT_TOKEN = os.getenv("BOT_TOKEN")

# ============================================
# MAIN FUNCTION
# ============================================

async def handle_channel_post(update: Update, context: ContextTypes.DEFAULT_TYPE):

    post = update.channel_post

    if not post:
        return

    # ========================================
    # GET TEXT OR CAPTION
    # ========================================

    message_text = ""

    if post.text:
        message_text = post.text

    elif post.caption:
        message_text = post.caption

    else:
        message_text = "🔥 New Deal Posted 🔥"

    # ========================================
    # ENCODE TEXT FOR WHATSAPP URL
    # ========================================

    encoded_text = urllib.parse.quote(message_text)

    whatsapp_url = f"https://wa.me/?text={encoded_text}"

    # ========================================
    # WHATSAPP BUTTON
    # ========================================

    keyboard = [
        [
            InlineKeyboardButton(
                "📲 Share To WhatsApp",
                url=whatsapp_url
            )
        ]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    # ========================================
    # IF POST HAS IMAGE
    # ========================================

    if post.photo:

        largest_photo = post.photo[-1].file_id

        await context.bot.send_photo(
            chat_id=post.chat_id,
            photo=largest_photo,
            caption=message_text,
            reply_markup=reply_markup
        )

    # ========================================
    # TEXT MESSAGE
    # ========================================

    else:

        await context.bot.send_message(
            chat_id=post.chat_id,
            text=message_text,
            reply_markup=reply_markup
        )

# ============================================
# START BOT
# ============================================

def main():

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(
        MessageHandler(
            filters.ALL,
            handle_channel_post
        )
    )

    print("✅ Bot Running Successfully...")

    app.run_polling()

# ============================================
# RUN BOT
# ============================================

if __name__ == "__main__":
    main()