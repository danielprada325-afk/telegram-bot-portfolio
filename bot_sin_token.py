from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters


TOKEN = "COLOCA_AQUI_TU_TOKEN"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Hola! Soy el asistente virtual.\n\n"
        "Comandos disponibles:\n"
        "/productos\n"
        "/precios\n"
        "/contacto\n"
        "/ayuda"
    )


async def productos(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Nuestros productos:\n\n"
        "1. Producto A\n"
        "2. Producto B\n"
        "3. Producto C"
    )


async def precios(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Precios:\n\n"
        "Producto A - $10 USD\n"
        "Producto B - $25 USD\n"
        "Producto C - $50 USD"
    )


async def contacto(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Contacto:\n\n"
        "Email: negocio@email.com\n"
        "WhatsApp: +57 300 000 0000"
    )


async def ayuda(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Comandos:\n"
        "/start\n"
        "/productos\n"
        "/precios\n"
        "/contacto\n"
        "/ayuda"
    )


async def mensaje_libre(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("No entendi. Usa /ayuda para ver los comandos.")


if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("productos", productos))
    app.add_handler(CommandHandler("precios", precios))
    app.add_handler(CommandHandler("contacto", contacto))
    app.add_handler(CommandHandler("ayuda", ayuda))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, mensaje_libre))

    print("Bot corriendo...")
    app.run_polling()
