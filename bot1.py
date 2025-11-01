# bot1.py
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

ADMIN_CHAT_ID = 5400588836
ALLOWED_SENDERS = None  # e.g., {123456789, 987654321}


# === HANDLERS ===
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id

    await update.message.reply_text(
        "ሰላም፣ ለመመዝገብ 350 ብር በቴሌ ብር ___ ፣ በንግድ ባንክ ቁጥር____ ክፍያዎን ይፈጽሙ። "
        "ክፍያውን የፈጸማቹበትን የሚያሳይ ምስል በዚህ ቦት ይላኩ።"
    )

    if ADMIN_CHAT_ID != 0:
        await update.message.reply_text(f"ADMIN_CHAT_ID is: {ADMIN_CHAT_ID}. Your chat id is: {chat_id}")
        logger.info("Detected chat id: %s", chat_id)


async def photo_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message
    sender_id = update.effective_user.id

    if ALLOWED_SENDERS and sender_id not in ALLOWED_SENDERS:
        await message.reply_text("You are not allowed to use this bot.")
        return

    if not message.caption:
        await message.reply_text("Enter your name as a caption under the screenshot.")
        return

    photo = message.photo[-1]
    file_id = photo.file_id
    caption = message.caption or ""

    try:
        await context.bot.forward_message(
            chat_id=ADMIN_CHAT_ID,
            from_chat_id=message.chat_id,
            message_id=message.message_id
        )
    except Exception:
        logger.exception("Forward failed; fallback to send_photo")
        await context.bot.send_photo(
            chat_id=ADMIN_CHAT_ID,
            photo=file_id,
            caption=f"From @{update.effective_user.username or update.effective_user.id}\n{caption}"
        )

    await message.reply_text("Thanks — your screenshot was forwarded to the admin.")


async def text_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Please send a screenshot image with your name in the caption "
        "so it can be forwarded to the admin."
    )


# === SETUP FUNCTION ===
def setup(application: Application):
    """Add handlers to the Application instance"""
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.PHOTO, photo_handler))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, text_handler))
