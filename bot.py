import os
import requests
from datetime import datetime, timedelta
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

PAIRS = [("EUR", "USD", "EUR/USD"), ("GBP", "USD", "GBP/USD"), ("USD", "JPY", "USD/JPY"), ("EUR", "CHF", "EUR/CHF"), ("AUD", "USD", "AUD/USD")]
last_prices = {}
history = []

def get_price(base, quote):
    try:
        r = requests.get(f"https://api.exchangerate.host/latest?base={base}&symbols={quote}", timeout=10)
        return r.json()["rates"][quote]
    except:
        return None

def make_signal():
    import random
    base, quote, name = random.choice(PAIRS)
    price = get_price(base, quote)
    if price is None:
        return "Network error - try again. Check internet."
    prev = last_prices.get(name, price)
    last_prices[name] = price
    change = price - prev
    if change > 0:
        direction = "BUY 🟢"
        reason = f"Price dey go up: {prev:.5f} → {price:.5f} (real live price)"
    elif change < 0:
        direction = "SELL 🔴"
        reason = f"Price dey go down: {prev:.5f} → {price:.5f} (real live price)"
    else:
        direction = "WAIT ⏳"
        reason = f"Price never move: {price:.5f}"
    now = datetime.now()
    entry = now + timedelta(minutes=2)
    text = (
        f"💎 JESUCCS AI PRO - REAL DATA 💎\n\n"
        f"📊 Pair: {name}\n"
        f"💰 Real Live Price: {price:.5f}\n"
        f"⏰ Timeframe: 2-min\n"
        f"🕐 Entry: {entry.strftime('%I:%M %p')}\n"
        f"Direction: {direction}\n"
        f"📈 Reason: {reason}\n\n"
        f"⚠️ This na real price + trend, no be guarantee. Trading na risk, use small money."
    )
    history.append(text)
    return text

def main_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🎯 Generate Signal", callback_data="signal")],
        [InlineKeyboardButton("📜 Signal History", callback_data="history")],
        [InlineKeyboardButton("🏠 Main Menu", callback_data="menu")],
        [InlineKeyboardButton("👤 Support", callback_data="support")],
    ])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Welcome to Jesuccs AI Pro! 💎\nReal live price signals.\nTap Generate Signal.", reply_markup=main_menu())

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "signal":
        await query.edit_message_text(make_signal(), reply_markup=main_menu())
    elif query.data == "history":
        txt = "\n\n---\n\n".join(history[-3:]) if history else "No signals yet."
        await query.edit_message_text(f"📜 Last Signals:\n\n{txt}", reply_markup=main_menu())
    elif query.data == "support":
        await query.edit_message_text("Support: DM @Jesuccscom", reply_markup=main_menu())
    else:
        await query.edit_message_text("Welcome to Jesuccs AI Pro! 💎\nTap Generate Signal.", reply_markup=main_menu())

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.run_polling()

if __name__ == "__main__":
    main()
