from telegram import Bot, Update
from telegram.ext import Updater, CommandHandler, MessageHandler, CallbackContext, ApplicationBuilder, Filters

Token = '8616279455:AAHVnNLiwc2Zy_vjbUevq8_gd-hswOWIXk8'

async def start(update: Update, context: CallbackContext) -> None:
    await update.message.reply_text('Hello! I am your Jarvis. How can I assist you today?')
    await update.message.reply_text('How are you doing today? Reply with "Good" or "Bad".')
    
async def handle_response(update: Update, context: CallbackContext) -> None:
    user_response = update.message.text.lower()
    if user_response == 'good':
        await update.message.reply_text('That\'s great to hear! How can I assist you further?')
    elif user_response == 'bad':
        await update.message.reply_text('I\'m sorry to hear that. Is there anything I can do to help?')
    else:
        await update.message.reply_text('Please reply with "Good" or "Bad".')
    
app = ApplicationBuilder().token(Token).build()
app.add_handler(CommandHandler('start', start))
app.add_handler(MessageHandler(Filters.text, handle_response))

app.run_polling()
