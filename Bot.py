from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters
from telegram import ReplyKeyboardMarkup

BOT_TOKEN = '9012327924:AAFu0XFtDsZa1zyPr63T71Zoz_lDMDhi4zs'

def start(update, context):
    keyboard = [['Account', 'New Video'], ['Old Video', 'Referral Link']]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    update.message.reply_text('নিচের অপশন থেকে বেছে নিন:', reply_markup=reply_markup)

def button_handler(update, context):
    text = update.message.text
    if text == 'Account':
        update.message.reply_text(f'আপনার ইউজার প্রোফাইল: @{update.message.from_user.username}')
    elif text == 'New Video':
        update.message.reply_text('আপলোড করা নতুন ভিডিওগুলোর তালিকা শীঘ্রই দেওয়া হবে।')
    elif text == 'Old Video':
        update.message.reply_text('পুরাতন ভিডিওগুলোর তালিকা শীঘ্রই দেওয়া হবে।')
    elif text == 'Transfer':
        update.message.reply_text('আপনার রেফারেল লিংক: https://t.me/' + context.bot.username)

def main():
    application = ApplicationBuilder().token(BOT_TOKEN).build()
    application.add_handler(CommandHandler('start', start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, button_handler))
    application.run_polling()

if __name__ == '__main__':
    main()
