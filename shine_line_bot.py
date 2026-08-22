# -*- coding: utf-8 -*-
"""
Online Work USA - Telegram bot.
USA Business Setup / Personal Tax & Banking / Websites.
"""

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, ReplyKeyboardRemove
from telegram.ext import (Application, CommandHandler, CallbackQueryHandler,
                          MessageHandler, ConversationHandler, ContextTypes, filters)

# ==== ЗАМІНИ НА СВОЄ ====
TOKEN = "8903938508:AAFLtQWTgXG8RiBq0KyaDmsChNeqqQQ3SFs"
ADMIN_ID = 749295829
CONTACT = "helen_s222"
INSTAGRAM = "https://www.instagram.com/helen_s222"
WEBSITE_USA = "https://digitalcours.site"
WEBSITE_EXAMPLE = "https://shinelineclean.netlify.app"
WHATSAPP = "https://wa.me/13079982381"
PHONE = "(213) 327-7726"

CHOOSING_PROGRAM, TYPING_NAME, TYPING_CONTACT = range(3)

TEXTS = {
    "main": (
        "\u2728 *Online Work USA* \u2728\n\n"
        "\u0414\u043e\u043f\u043e\u043c\u043e\u0436\u0443 \u0437\u0430\u043f\u0443\u0441\u0442\u0438\u0442\u0438 \u0432\u0430\u0448 \u0431\u0456\u0437\u043d\u0435\u0441 \u0456 \u0444\u0456\u043d\u0430\u043d\u0441\u0438 \u0432 \u0421\u0428\u0410 \U0001F1FA\U0001F1F8\n"
        "\u041a\u0440\u043e\u043a \u0437\u0430 \u043a\u0440\u043e\u043a\u043e\u043c, \u0437 \u0432\u043b\u0430\u0441\u043d\u043e\u0433\u043e \u0434\u043e\u0441\u0432\u0456\u0434\u0443.\n\n"
        "\u041e\u0431\u0435\u0440\u0456\u0442\u044c \u043d\u0430\u043f\u0440\u044f\u043c\u043e\u043a \U0001F447"
    ),
    "business": (
        "\U0001F680 *USA Business Setup*\n\n"
        "\u0414\u043b\u044f \u0442\u0438\u0445, \u0445\u0442\u043e \u0432\u0436\u0435 \u0433\u043e\u0442\u043e\u0432\u0438\u0439 \u0434\u043e \u0432\u043b\u0430\u0441\u043d\u043e\u0457 \u0430\u043c\u0435\u0440\u0438\u043a\u0430\u043d\u0441\u044c\u043a\u043e\u0457 \u043a\u043e\u043c\u043f\u0430\u043d\u0456\u0457.\n\n"
        "*\u0423 \u043f\u0440\u043e\u0433\u0440\u0430\u043c\u0456:*\n"
        "\u2022 LLC \u2014 \u0441\u0443\u043f\u0440\u043e\u0432\u0456\u0434 \u0441\u0442\u0432\u043e\u0440\u0435\u043d\u043d\u044f \u043a\u043e\u043c\u043f\u0430\u043d\u0456\u0457\n"
        "\u2022 EIN \u2014 \u0441\u0443\u043f\u0440\u043e\u0432\u0456\u0434 \u043e\u0442\u0440\u0438\u043c\u0430\u043d\u043d\u044f\n"
        "\u2022 Registered Agent\n"
        "\u2022 Stripe / PayPal \u2014 \u043d\u0430\u043b\u0430\u0448\u0442\u0443\u0432\u0430\u043d\u043d\u044f \u043e\u043f\u043b\u0430\u0442\n"
        "\u2022 Mercury / Payoneer \u2014 \u043f\u0456\u0434\u043a\u043b\u044e\u0447\u0435\u043d\u043d\u044f\n\n"
        "\U0001F4B0 *$1,500*"
    ),
    "banking": (
        "\U0001F4B3 *Personal Tax & Banking (ITIN)*\n\n"
        "\u0414\u043b\u044f \u0442\u0438\u0445, \u043a\u043e\u043c\u0443 \u043f\u043e\u043a\u0438 \u043d\u0435 \u043f\u043e\u0442\u0440\u0456\u0431\u043d\u0430 \u043a\u043e\u043c\u043f\u0430\u043d\u0456\u044f.\n\n"
        "*\u0429\u043e \u0432\u0445\u043e\u0434\u0438\u0442\u044c:*\n"
        "\u2022 \u0420\u043e\u0437\u0431\u0456\u0440 \u043c\u043e\u0436\u043b\u0438\u0432\u043e\u0441\u0442\u0456 \u043e\u0442\u0440\u0438\u043c\u0430\u043d\u043d\u044f ITIN\n"
        "\u2022 \u041f\u0456\u0434\u0433\u043e\u0442\u043e\u0432\u043a\u0430 \u0434\u043e\u043a\u0443\u043c\u0435\u043d\u0442\u0456\u0432 (W-7)\n"
        "\u2022 \u0420\u043e\u0437\u0431\u0456\u0440 \u0432\u0456\u0434\u043a\u0440\u0438\u0442\u0442\u044f \u0440\u0430\u0445\u0443\u043d\u043a\u0443\n"
        "\u2022 \u041d\u0430\u0441\u0442\u0443\u043f\u043d\u0456 \u043a\u0440\u043e\u043a\u0438\n\n"
        "\U0001F4B0 *$1,299*\n\n"
        "_\u0420\u0456\u0448\u0435\u043d\u043d\u044f \u0449\u043e\u0434\u043e ITIN \u043f\u0440\u0438\u0439\u043c\u0430\u0454 IRS, \u0440\u0430\u0445\u0443\u043d\u043e\u043a \u0432\u0456\u0434\u043a\u0440\u0438\u0432\u0430\u0454 \u0431\u0430\u043d\u043a._"
    ),
    "sites": (
        "\U0001F3A8 *\u0421\u0442\u0432\u043e\u0440\u0435\u043d\u043d\u044f \u0441\u0430\u0439\u0442\u0456\u0432*\n\n"
        "\u0421\u0443\u0447\u0430\u0441\u043d\u0456 \u0441\u0430\u0439\u0442\u0438 \u043f\u0456\u0434 \u043a\u043b\u044e\u0447 \u2014 \u0437 \u043e\u043d\u043b\u0430\u0439\u043d-\u0437\u0430\u043f\u0438\u0441\u043e\u043c \u0456 \u043f\u0440\u0438\u0439\u043e\u043c\u043e\u043c \u043e\u043f\u043b\u0430\u0442.\n\n"
        "*\u041f\u0430\u043a\u0435\u0442\u0438:*\n"
        "\u2022 \u0411\u0430\u0437\u043e\u0432\u0438\u0439 \u2014 $600-800\n"
        "\u2022 \u0421\u0442\u0430\u043d\u0434\u0430\u0440\u0442 \u2014 $1000-1500\n"
        "\u2022 \u041f\u0440\u0435\u043c\u0456\u0443\u043c \u2014 $1500-3000\n\n"
        "\U0001F440 \u041f\u0440\u0438\u043a\u043b\u0430\u0434: " + WEBSITE_EXAMPLE
    ),
    "legal": (
        "\u2139\uFE0F *\u042e\u0440\u0438\u0434\u0438\u0447\u043d\u0435 \u0437\u0430\u0441\u0442\u0435\u0440\u0435\u0436\u0435\u043d\u043d\u044f*\n\n"
        "\u041f\u0440\u043e\u0433\u0440\u0430\u043c\u0438 \u0442\u0430 \u0441\u0443\u043f\u0440\u043e\u0432\u0456\u0434 \u043c\u0430\u044e\u0442\u044c \u0456\u043d\u0444\u043e\u0440\u043c\u0430\u0446\u0456\u0439\u043d\u0438\u0439 \u0445\u0430\u0440\u0430\u043a\u0442\u0435\u0440 \u0456 \u043d\u0435 \u0454 \u044e\u0440\u0438\u0434\u0438\u0447\u043d\u043e\u044e, "
        "\u043f\u043e\u0434\u0430\u0442\u043a\u043e\u0432\u043e\u044e \u0430\u0431\u043e \u0444\u0456\u043d\u0430\u043d\u0441\u043e\u0432\u043e\u044e \u043a\u043e\u043d\u0441\u0443\u043b\u044c\u0442\u0430\u0446\u0456\u0454\u044e.\n\n"
        "\u041d\u0435 \u0433\u0430\u0440\u0430\u043d\u0442\u0443\u0454\u0442\u044c\u0441\u044f \u043e\u0442\u0440\u0438\u043c\u0430\u043d\u043d\u044f ITIN, \u0432\u0456\u0434\u043a\u0440\u0438\u0442\u0442\u044f \u0440\u0430\u0445\u0443\u043d\u043a\u0443, \u0440\u0435\u0454\u0441\u0442\u0440\u0430\u0446\u0456\u044f \u043a\u043e\u043c\u043f\u0430\u043d\u0456\u0457 \u0442\u043e\u0449\u043e."
    ),
}

def main_menu():
    kb = [
        [InlineKeyboardButton("\U0001F680 USA Business Setup \u00b7 $1,500", callback_data="business")],
        [InlineKeyboardButton("\U0001F4B3 ITIN + Banking \u00b7 $1,299", callback_data="banking")],
        [InlineKeyboardButton("\U0001F3A8 \u0421\u0442\u0432\u043e\u0440\u0435\u043d\u043d\u044f \u0441\u0430\u0439\u0442\u0456\u0432", callback_data="sites")],
        [InlineKeyboardButton("\U0001F4DD \u0417\u0430\u043b\u0438\u0448\u0438\u0442\u0438 \u0437\u0430\u044f\u0432\u043a\u0443", callback_data="apply")],
        [InlineKeyboardButton("\U0001F4E9 \u041a\u043e\u043d\u0442\u0430\u043a\u0442\u0438", callback_data="contact")],
        [InlineKeyboardButton("\u2139\uFE0F \u0417\u0430\u0441\u0442\u0435\u0440\u0435\u0436\u0435\u043d\u043d\u044f", callback_data="legal")],
    ]
    return InlineKeyboardMarkup(kb)

def prog_menu():
    kb = [
        [InlineKeyboardButton("\U0001F4DD \u0417\u0430\u043b\u0438\u0448\u0438\u0442\u0438 \u0437\u0430\u044f\u0432\u043a\u0443", callback_data="apply")],
        [InlineKeyboardButton("\U0001F3E0 \u0413\u043e\u043b\u043e\u0432\u043d\u0435 \u043c\u0435\u043d\u044e", callback_data="main")],
    ]
    return InlineKeyboardMarkup(kb)

def contact_menu():
    kb = [
        [InlineKeyboardButton("\U0001F4AC \u0414\u0438\u0440\u0435\u043a\u0442", url="https://t.me/" + CONTACT)],
        [InlineKeyboardButton("\U0001F4F8 Instagram", url=INSTAGRAM)],
        [InlineKeyboardButton("\U0001F4F1 WhatsApp", url=WHATSAPP)],
        [InlineKeyboardButton("\U0001F310 \u0421\u0430\u0439\u0442", url=WEBSITE_USA)],
        [InlineKeyboardButton("\U0001F3E0 \u0413\u043e\u043b\u043e\u0432\u043d\u0435 \u043c\u0435\u043d\u044e", callback_data="main")],
    ]
    return InlineKeyboardMarkup(kb)

async def start(update, context):
    await update.message.reply_text(TEXTS["main"], reply_markup=main_menu(), parse_mode="Markdown")

async def button(update, context):
    q = update.callback_query
    await q.answer()
    d = q.data
    if d == "main":
        await q.edit_message_text(TEXTS["main"], reply_markup=main_menu(), parse_mode="Markdown")
    elif d == "contact":
        await q.edit_message_text("\U0001F4E9 *\u041a\u043e\u043d\u0442\u0430\u043a\u0442\u0438*\n\n\u0422\u0435\u043b\u0435\u0444\u043e\u043d: " + PHONE,
                                  reply_markup=contact_menu(), parse_mode="Markdown")
    elif d == "legal":
        await q.edit_message_text(TEXTS["legal"], reply_markup=prog_menu(), parse_mode="Markdown")
    elif d in ("business", "banking", "sites"):
        await q.edit_message_text(TEXTS[d], reply_markup=prog_menu(), parse_mode="Markdown", disable_web_page_preview=True)

async def apply_start(update, context):
    q = update.callback_query
    await q.answer()
    kb = ReplyKeyboardMarkup(
        [["USA Business Setup ($1,500)"], ["ITIN + Banking ($1,299)"],
         ["\u0421\u0442\u0432\u043e\u0440\u0435\u043d\u043d\u044f \u0441\u0430\u0439\u0442\u0456\u0432"], ["\u0406\u043d\u0448\u0435"]],
        resize_keyboard=True, one_time_keyboard=True)
    await q.message.reply_text("\U0001F4DD \u0417\u0430\u044f\u0432\u043a\u0430 (1/3)\n\n\u042f\u043a\u0430 \u043f\u0440\u043e\u0433\u0440\u0430\u043c\u0430 \u0446\u0456\u043a\u0430\u0432\u0438\u0442\u044c?", reply_markup=kb)
    return CHOOSING_PROGRAM

async def got_program(update, context):
    context.user_data["program"] = update.message.text
    await update.message.reply_text("(2/3) \u042f\u043a \u0432\u0430\u0441 \u0437\u0432\u0430\u0442\u0438?", reply_markup=ReplyKeyboardRemove())
    return TYPING_NAME

async def got_name(update, context):
    context.user_data["name"] = update.message.text
    await update.message.reply_text("(3/3) \u0417\u0430\u043b\u0438\u0448\u0442\u0435 \u043a\u043e\u043d\u0442\u0430\u043a\u0442 (\u0442\u0435\u043b\u0435\u0444\u043e\u043d/email/@username)")
    return TYPING_CONTACT

async def got_contact(update, context):
    context.user_data["contact"] = update.message.text
    u = update.effective_user
    msg = ("\U0001F514 *\u041d\u041e\u0412\u0410 \u0417\u0410\u042f\u0412\u041a\u0410!*\n\n"
           "\U0001F4CC \u041f\u0440\u043e\u0433\u0440\u0430\u043c\u0430: " + context.user_data.get("program", "-") + "\n"
           "\U0001F464 \u0406\u043c\u2019\u044f: " + context.user_data.get("name", "-") + "\n"
           "\U0001F4DE \u041a\u043e\u043d\u0442\u0430\u043a\u0442: " + context.user_data.get("contact", "-") + "\n"
           "\U0001F194 @" + (u.username if u.username else "-"))
    try:
        await context.bot.send_message(chat_id=ADMIN_ID, text=msg, parse_mode="Markdown")
    except Exception as e:
        print("admin send err:", e)
    await update.message.reply_text("\u2705 \u0414\u044f\u043a\u0443\u044e! \u0417\u0430\u044f\u0432\u043a\u0443 \u043f\u0440\u0438\u0439\u043d\u044f\u0442\u043e. \u042f \u0437\u0432\u2019\u044f\u0436\u0443\u0441\u044f \u043d\u0430\u0439\u0431\u043b\u0438\u0436\u0447\u0438\u043c \u0447\u0430\u0441\u043e\u043c \U0001F49B",
                                    reply_markup=main_menu(), parse_mode="Markdown")
    context.user_data.clear()
    return ConversationHandler.END

async def cancel(update, context):
    await update.message.reply_text("\u0421\u043a\u0430\u0441\u043e\u0432\u0430\u043d\u043e.", reply_markup=ReplyKeyboardRemove())
    return ConversationHandler.END

def main():
    app = Application.builder().token(TOKEN).build()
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
    print("Bot started!")
    app.run_polling()

if __name__ == "__main__":
    main()
