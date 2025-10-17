from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, CallbackQueryHandler
import os
import datetime

# گرفتن توکن از Environment Variable
TOKEN = os.environ.get("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    info = (
        f"👋 سلام {user.first_name}!\n\n"
        f"🆔 ID: `{user.id}`\n"
        f"💬 Username: @{user.username if user.username else 'نداره'}\n"
        f"📛 Name: {user.first_name} {user.last_name if user.last_name else ''}\n"
        f"📅 Joined: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    )
    keyboard = [
        [InlineKeyboardButton("💡 راهنما", callback_data='help')],
        [InlineKeyboardButton("🌐 وب سایت ما", url='https://taplink.cc/mr_nobody')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(info, parse_mode='Markdown', reply_markup=reply_markup)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (
        "📌 دستورات موجود:\n"
        "/start - شروع ربات و نمایش اطلاعات کاربر\n"
        "/help - نمایش این راهنما\n"
        "/info - دریافت اطلاعات بیشتر"
    )
    await update.message.reply_text(msg)

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == 'help':
        await query.message.reply_text(
            "💡 اینجا می‌تونی اطلاعات بیشتری دریافت کنی و با ربات تعامل داشته باشی."
        )

# ساخت اپلیکیشن و اضافه کردن هندلرها
app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(CallbackQueryHandler(button_handler))

print("ربات حرفه‌ای روشن شد ✅")
app.run_polling()
