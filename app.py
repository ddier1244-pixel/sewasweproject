# app.py
from flask import Flask, request
from telegram import Update
from telegram.ext import ApplicationBuilder
import bot1  # your bot1.py logic
import os
import asyncio

app = Flask(__name__)

# ---- Bot Token ----
BOT1_TOKEN = os.environ.get("BOT1_TOKEN", "8361243003:AAF3PyAyY5cdSUzh2VJyDy-TWjZ2Ionv4x8")

# ---- Create Application instance for bot1 with JobQueue disabled ----
bot1_app = ApplicationBuilder().token(BOT1_TOKEN).job_queue(None).build()

# ---- Setup bot handlers ----
bot1.setup(bot1_app)

# ---- Webhook route ----
@app.route("/bot1_webhook", methods=["POST"])
def bot1_webhook():
    # Get the update JSON sent by Telegram
    data = request.get_json(force=True)
    update = Update.de_json(data, bot1_app.bot)

    # Put the update in the queue and process it asynchronously
    asyncio.run(bot1_app.update_queue.put(update))
    asyncio.run(bot1_app.process_updates())
    return "OK"

# ---- Run Flask server ----
if __name__ == "__main__":
    # For Render, the host must be 0.0.0.0 and port from environment variable
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
