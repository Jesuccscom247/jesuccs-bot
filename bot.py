from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "YOUR_BOT_TOKEN_HERE"

PRODUCTS = {
    "shirt": ("Jesuccs T-Shirt - ₦15,000", "Comfortable premium tee. DM @Jesuccscom to order."),
    "hoodie": ("Jesuccs Hoodie - ₦28,000", "Warm premium hoodie. DM @Jesuccscom to order."),
    "cap": ("Jesuccs Cap - ₦8,000", "Stylish cap. DM @Jesuccscom to order."),
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("👕 T-Shirt ₦15,000", callback_data="shirt")],
        [InlineKeyboardButton("🧥 Hoodie ₦28,000", callback_data="hoodie")],
        [InlineKeyboardButton("🧢 Cap ₦8,000", callback_data="cap")],
    ]
    await update.message.reply_text(
        "Welcome to Jesuccs Merchandise! 🛍️\nChoose a product to see details:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    name, desc = PRODUCTS[query.data]
    await query.edit_message_text(f"{name}\n\n{desc}\n\nType /start to go back.")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.run_polling()

if __name__ == "__main__":
    main()
