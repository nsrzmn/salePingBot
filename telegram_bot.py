from telegram import Bot, Update
from telegram.ext import Updater, CommandHandler, MessageHandler, CallbackContext, ApplicationBuilder

Token = '8616279455:AAHVnNLiwc2Zy_vjbUevq8_gd-hswOWIXk8'

async def start(update: Update, context: CallbackContext) -> None:
    await update.message.reply_text('Hello! I am your Jarvis. How can I assist you today?')
    
app = ApplicationBuilder().token(Token).build()
app.add_handler(CommandHandler('start', start))

app.run_polling()
