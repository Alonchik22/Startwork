# -*- coding: utf-8 -*-  
"""  
Online Work USA — Telegram-бот з прийомом заявок.  
USA Business Setup ($1500) · Personal Tax & Banking ($1299) · Створення сайтів.  
  
Бот показує послуги + приймає заявки (імʼя, контакт, програма)  
і надсилає їх ВАМ у Telegram.  
  
**═══════════════════════════════════════════════════**  
ЯК ЗАПУСТИТИ (детальніше — в інструкції):  
1. @BotFather → /newbot → скопіюй TOKEN → встав нижче.  
2. Дізнайся свій Telegram ID: напиши @userinfobot команду /start,  
   він покаже твій ID (число). Встав його в ADMIN_ID нижче.  
3. pip install python-telegram-bot  
4. python shine_line_bot.py  
**═══════════════════════════════════════════════════**  
"""  
  
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove  
from telegram.ext import (Application, CommandHandler, CallbackQueryHandler,  
                          MessageHandler, ConversationHandler, ContextTypes, filters)  
  
# **──** НАЛАШТУВАННЯ — ЗАМІНИ НА СВОЄ **──**  
TOKEN = "**8903938508:AAFLtQWTgXG8RiBq0KyaDmsChNeqqQQ3SFs**"  
ADMIN_ID = 749295829           
CONTACT = "@helen_s222"  
INSTAGRAM = "[https://www.instagram.com/alona_soima_](https://www.instagram.com/helen_s222?igsi=NTc4MTIwNjQ2YQ==)"  
WEBSITE_USA = "https://digitalcours.site"  
WEBSITE_EXAMPLE = "https://shinelineclean.netlify.app"  
WHATSAPP = "https://wa.me/13079982381"  
PHONE = "(213) 327-7726"  
  
# Стани для заявки  
CHOOSING_PROGRAM, TYPING_NAME, TYPING_CONTACT = range(3)  
  
# **──** ТЕКСТИ **──**  
TEXTS = {  
    "main": (  
        "✨ *Online Work USA* ✨\n\n"  
        "Допоможу запустити ваш бізнес і фінанси в США 🇺🇸\n"  
        "Крок за кроком, з власного досвіду.\n\n"  
        "Оберіть напрямок 👇"  
    ),  
    "business": (  
        "🚀 *USA Business Setup — запуск бізнесу в США*\n\n"  
        "Для тих, хто вже готовий до власної американської компанії.\n\n"  
        "*Маршрут:* Ідея → Клієнти → LLC → EIN → Registered Agent → "  
        "Payment Systems (Stripe · PayPal · Mercury · Payoneer) → Запущений бізнес\n\n"  
        "*У програмі:*\n"  
        "• LLC — розбір і супровід створення компанії\n"  
        "• EIN — супровід отримання\n"  
        "• Registered Agent — за вимогами штату\n"  
        "• Stripe / PayPal — налаштування прийому платежів\n"  
        "• Mercury / Payoneer — підготовка й підключення\n\n"  
        "💰 *$1,500*"  
    ),  
    "banking": (  
        "💳 *Personal Tax & Banking — ITIN + Personal Banking*\n\n"  
        "Для тих, кому поки не потрібна компанія.\n\n"  
        "*Що входить:*\n"  
        "• Розбір ситуації та можливості отримання ITIN (за вимогами IRS)\n"  
        "• Розбір документів і підтверджень\n"  
        "• Підготовка до відповідного процесу\n"  
        "• Розбір можливостей відкриття personal bank account\n"  
        "• Пояснення наступних кроків\n\n"  
        "💰 *$1,299*\n\n"  
        "_ITIN — для федеральних податкових цілей. Рішення щодо ITIN приймає IRS, рахунок відкриває банк._"  
    ),  
    "sites": (  
        "🎨 *Створення сайтів для бізнесу*\n\n"  
        "Сучасні сайти під ключ — з онлайн-записом, калькулятором ціни та прийомом оплат.\n\n"  
        "*Пакети:*\n"  
        "• Базовий — $600–800\n"  
        "• Стандарт — $1000–1500\n"  
        "• Преміум — $1500–3000\n\n"  
        "👀 Приклад: " + WEBSITE_EXAMPLE + "\n\n"  
        "💡 Сайт, який приймає замовлення 24/7!"  
    ),  
    "legal": (  
        "ℹ️ *Юридичне застереження*\n\n"  
        "Програми та супровід мають інформаційний та адміністративний характер "  
        "і не є юридичною, податковою, імміграційною або фінансовою консультацією.\n\n"  
        "Не гарантується отримання ITIN, відкриття рахунку, реєстрація компанії, EIN, "  
        "схвалення Stripe / PayPal / Payoneer тощо.\n\n"  
        "Перед юридичними або податковими рішеннями зверніться до ліцензованого фахівця."  
    ),  
}  
  
def main_menu():  
    kb = [  
        [InlineKeyboardButton("🚀 USA Business Setup · $1,500", callback_data="business")],  
        [InlineKeyboardButton("💳 ITIN + Banking · $1,299", callback_data="banking")],  
        [InlineKeyboardButton("🎨 Створення сайтів", callback_data="sites")],  
        [InlineKeyboardButton("📝 Залишити заявку", callback_data="apply")],  
        [InlineKeyboardButton("📩 Контакти", callback_data="contact")],  
        [InlineKeyboardButton("ℹ️ Застереження", callback_data="legal")],  
    ]  
    return InlineKeyboardMarkup(kb)  
  
def prog_menu():  
    kb = [  
        [InlineKeyboardButton("📝 Залишити заявку", callback_data="apply")],  
        [InlineKeyboardButton("📩 Контакти", callback_data="contact")],  
        [InlineKeyboardButton("🏠 Головне меню", callback_data="main")],  
    ]  
    return InlineKeyboardMarkup(kb)  
  
def contact_menu():  
    kb = [  
        [InlineKeyboardButton("💬 Написати в директ", url="https://t.me/" + CONTACT.lstrip('@'))],  
        [InlineKeyboardButton("📸 Instagram", url=INSTAGRAM)],  
        [InlineKeyboardButton("📱 WhatsApp", url=WHATSAPP)],  
        [InlineKeyboardButton("🌐 Сайт", url=WEBSITE_USA)],  
        [InlineKeyboardButton("🏠 Головне меню", callback_data="main")],  
    ]  
    return InlineKeyboardMarkup(kb)  
  
# **──** ЗВИЧАЙНІ КНОПКИ **──**  
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):  
    await update.message.reply_text(TEXTS["main"], reply_markup=main_menu(), parse_mode="Markdown")  
  
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):  
    q = update.callback_query  
    await q.answer()  
    d = q.data  
    if d == "main":  
        await q.edit_message_text(TEXTS["main"], reply_markup=main_menu(), parse_mode="Markdown")  
    elif d == "contact":  
        await q.edit_message_text(  
            "📩 *Контакти*\n\nТелефон: " + PHONE + "\nОберіть зручний спосіб 💛",  
            reply_markup=contact_menu(), parse_mode="Markdown")  
    elif d == "legal":  
        await q.edit_message_text(TEXTS["legal"], reply_markup=prog_menu(), parse_mode="Markdown")  
    elif d in ("business", "banking", "sites"):  
        await q.edit_message_text(TEXTS[d], reply_markup=prog_menu(), parse_mode="Markdown", disable_web_page_preview=True)  
  
# **──** ПРИЙОМ ЗАЯВКИ (діалог) **──**  
async def apply_start(update: Update, context: ContextTypes.DEFAULT_TYPE):  
    q = update.callback_query  
    await q.answer()  
    kb = ReplyKeyboardMarkup(  
        [["🚀 USA Business Setup ($1,500)"],  
         ["💳 ITIN + Banking ($1,299)"],  
         ["🎨 Створення сайтів"],  
         ["❓ Ще не визначився / інше"]],  
        resize_keyboard=True, one_time_keyboard=True)  
    await q.message.reply_text(  
        "📝 *Заявка* (крок 1 з 3)\n\nЯка програма вас цікавить? Оберіть нижче 👇",  
        reply_markup=kb, parse_mode="Markdown")  
    return CHOOSING_PROGRAM  
  
async def got_program(update: Update, context: ContextTypes.DEFAULT_TYPE):  
    context.user_data["program"] = update.message.text  
    await update.message.reply_text(  
        "Дякую! (крок 2 з 3)\n\nЯк вас звати? ✍️",  
        reply_markup=ReplyKeyboardRemove())  
    return TYPING_NAME  
  
async def got_name(update: Update, context: ContextTypes.DEFAULT_TYPE):  
    context.user_data["name"] = update.message.text  
    await update.message.reply_text(  
        "Чудово! (крок 3 з 3)\n\nЗалиште контакт для звʼязку — телефон, email або @username 📞")  
    return TYPING_CONTACT  
  
async def got_contact(update: Update, context: ContextTypes.DEFAULT_TYPE):  
    context.user_data["contact"] = update.message.text  
    u = update.effective_user  
    prog = context.user_data.get("program", "-")  
    name = context.user_data.get("name", "-")  
    cont = context.user_data.get("contact", "-")  
  
    # Надсилаємо заявку АДМІНУ (вам)  
    msg = (  
        "🔔 *НОВА ЗАЯВКА!*\n\n"  
        "📌 Програма: " + prog + "\n"  
        "👤 Імʼя: " + name + "\n"  
        "📞 Контакт: " + cont + "\n"  
        "🆔 Telegram: @" + (u.username if u.username else "немає") + " (id " + str(u.id) + ")"  
    )  
    try:  
        await context.bot.send_message(chat_id=ADMIN_ID, text=msg, parse_mode="Markdown")  
    except Exception as e:  
        print("Не вдалось надіслати адміну:", e)  
  
    # Дякуємо клієнту  
    await update.message.reply_text(  
        "✅ *Дякую! Заявку прийнято.*\n\nЯ звʼяжуся з вами найближчим часом 💛",  
        reply_markup=main_menu(), parse_mode="Markdown")  
    context.user_data.clear()  
    return ConversationHandler.END  
  
async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):  
    await update.message.reply_text("Скасовано.", reply_markup=ReplyKeyboardRemove())  
    context.user_data.clear()  
    return ConversationHandler.END  
  
def main():  
    app = Application.builder().token(TOKEN).build()  
  
    # Діалог заявки  
    conv = ConversationHandler(  
        entry_points=[CallbackQueryHandler(apply_start, pattern="^apply$")],  
        states={  
            CHOOSING_PROGRAM: [MessageHandler(filters.TEXT & ~filters.COMMAND, got_program)],  
            TYPING_NAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, got_name)],  
            TYPING_CONTACT: [MessageHandler(filters.TEXT & ~filters.COMMAND, got_contact)],  
        },  
        fallbacks=[CommandHandler("cancel", cancel)],  
    )  
    app.add_handler(conv)  
    app.add_handler(CommandHandler("start", start))  
    app.add_handler(CallbackQueryHandler(button))  
  
    print("Бот запущено! Напишіть йому /start у Telegram.")  
    app.run_polling()  
  
if __name__ == "__main__":  
    main()  
