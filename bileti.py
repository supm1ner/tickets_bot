import json
import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# Загружаем билеты из JSON
with open("tickets.json", "r", encoding="utf-8") as f:
    tickets = json.load(f)

# Команда /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton(f"Билет {num}", callback_data=num)] for num in tickets.keys()
    ]
    # Добавляем кнопку "Случайный билет"
    keyboard.append([InlineKeyboardButton("🎲 Случайный билет", callback_data="random")])
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "📘 Выберите номер билета:", reply_markup=reply_markup
    )

# Обработка нажатий на кнопки
async def ticket_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    ticket_num = query.data

    if ticket_num == "random":
        ticket_num = random.choice(list(tickets.keys()))

    ticket_text = tickets.get(ticket_num, "Такого билета нет.")
    await query.edit_message_text(text=f"🎓 {ticket_text}")
def main():
    TOKEN = "8308427505:AAHKaxJcGTnQZC8u5LMXtj5loPVulLroPX0"  
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(ticket_callback))

    print("✅ Бот запущен. Нажмите Ctrl+C для остановки.")
    app.run_polling()

if __name__ == "__main__":
    main()
