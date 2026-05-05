import telebot
from telebot import types

# REPLACE the string below with your actual Bot Token from BotFather
API_TOKEN = '8696125755:AAEJ5rWtF-fNSJD6p5Iuly9ZN8dzchHXTSQ'
bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['start'])
def welcome(message):
    # Creating the main menu buttons
    markup = types.InlineKeyboardMarkup(row_width=2)
    
    btn1 = types.InlineKeyboardButton("🌈 How are you?", callback_data="mood_check")
    btn2 = types.InlineKeyboardButton("🥗 Diet Plan", callback_data="diet")
    btn3 = types.InlineKeyboardButton("📝 Daily Checklist", callback_data="tasks")
    btn4 = types.InlineKeyboardButton("🆘 Emergency", callback_data="sos")
    
    markup.add(btn1, btn2, btn3, btn4)
    
    bot.send_message(
        message.chat.id, 
        "🌸 *Welcome, Sister!*\n\nI'm your personal health assistant. How are you feeling today?",
        reply_markup=markup,
        parse_mode="Markdown"
    )

@bot.callback_query_handler(func=lambda call: True)
def callback_inline(call):
    # Mood Selection Menu
    if call.data == "mood_check":
        mood_menu = types.InlineKeyboardMarkup(row_width=2)
        mood_menu.add(
            types.InlineKeyboardButton("😊 Happy", callback_data="happy"),
            types.InlineKeyboardButton("😴 Tired", callback_data="tired"),
            types.InlineKeyboardButton("🤢 Nauseous", callback_data="nausea"),
            types.InlineKeyboardButton("💙 Anxious", callback_data="anxious")
        )
        bot.edit_message_text("I'm listening. Tell me, how are you feeling right now?", 
                              call.message.chat.id, call.message.message_id, 
                              reply_markup=mood_menu)

    # Responses to Moods
    elif call.data == "happy":
        bot.send_message(call.message.chat.id, "✨ *Wonderful!* A happy mind is the best medicine for the baby. Keep glowing!")
    elif call.data == "tired":
        bot.send_message(call.message.chat.id, "😴 *Rest time!* Your body is working hard. Try a short nap and drink some coconut water.")
    elif call.data == "nausea":
        bot.send_message(call.message.chat.id, "🤢 *Stay calm.* Small sips of ginger water or sucking on a dry cracker can help.")
    elif call.data == "anxious":
        bot.send_message(call.message.chat.id, "💙 *Deep breaths.* You are doing amazing. Maybe listen to some calm music for 5 minutes?")

    # Other Menu Responses
    elif call.data == "diet":
        bot.send_message(call.message.chat.id, "🥗 *Nutrition:* Today, focus on leafy greens (Palak), nuts, and plenty of water!")
    elif call.data == "tasks":
        bot.send_message(call.message.chat.id, "📝 *Checklist:* \n1. Morning Walk \n2. Vitamins \n3. 3 Liters of Water \n4. Read a book")
    elif call.data == "sos":
        bot.send_message(call.message.chat.id, "🆘 *Emergency Contacts:* \n📞 Family: [Add Number] \n📞 Doctor: [Add Number] \n📞 Ambulance: 108")

print("Bot is running... Ready for the Mood Tracker!")
bot.infinity_polling()
