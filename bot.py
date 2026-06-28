import telebot
import requests

# التوكن الخاص ببوتك
TOKEN = '8939044804:AAFEbeKud2PCc3FqmwnpaOBQ_6PFJ1RUodA'
bot = telebot.TeleBot(TOKEN)

# رابط الـ API
API_URL = 'https://marines70.com/api/v2'

# ==========================================================
# [تنبيه]: ضع مفتاح الـ API الخاص بك بين العلامتين ' ' أدناه
# ==========================================================
API_KEY = 'regenerated successfully: 3cqzvipEnno1VgPjDM1HwBJ0QW0h2G3tH1GBNbGs6LWVJy2YS5qol9TX0WqIw5GH' 

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "مرحباً! أنا بوت الرشق الخاص بك. أرسل لي (رابط الخدمة + الكمية) للبدء.")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        # تجهيز البيانات للرشق
        data = {
            'key': API_KEY,
            'action': 'add',
            'service': '1', # رقم الخدمة (يجب تغييره حسب الخدمة المطلوبة)
            'link': message.text, # يفترض أنك ترسل الرابط
            'quantity': '100'     # الكمية (يمكنك تعديلها)
        }
        
        response = requests.post(API_URL, data=data)
        result = response.json()
        bot.reply_to(message, f"تم إرسال الطلب للموقع! رد السيرفر: {result}")
    except Exception as e:
        bot.reply_to(message, f"حدث خطأ: {str(e)}")

bot.polling()
