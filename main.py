from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
    CallbackQueryHandler,
)

BOT_TOKEN = "8211511908:AAEg7M2Ct9bxFV4tNw5HqJo81RsyVSiHUus"

NOWPAY_LINK = "https://nowpayments.io/payment/?iid=6238001548"

PRODUCT_INFO = """
👋 Welcome to **SmartEdge Spike Detector**

Your premium tool for catching Boom & Crash spikes with unbeatable **93–96% accuracy**.

🔥 **What SmartEdge Detects**
- Boom 300 / 500 / 1000  
- Crash 300 / 500 / 1000  

⚡ **Why Traders Love It**
✔ 93–96% spike accuracy  
✔ Predicts spikes within 1–3 candles  
✔ No repainting  
✔ Works on MT5 (PC + Mobile)  
✔ Lifetime access  
✔ Instant delivery after payment  
✔ 24/7 support  

💳 **Secure Crypto Payments**
Purchase securely via NOWPayments.
"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    keyboard = [
        [InlineKeyboardButton("🛒 Buy Now", url=NOWPAY_LINK)],
        [InlineKeyboardButton("ℹ️ Product Info", callback_data="info")],
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "👋 Welcome to SmartEdge Spike Detector!\nChoose an option below:",
        reply_markup=reply_markup
    )


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "info":
        await query.message.reply_text(PRODUCT_INFO)


def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("menu", start))
    app.add_handler(CommandHandler("buy", start))
    app.add_handler(CommandHandler("info", start))

    # FIXED — this is now imported correctly
    app.add_handler(CallbackQueryHandler(button_handler))

    print("Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
