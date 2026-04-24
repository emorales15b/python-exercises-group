from telegram import Update

from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = "8663841391:AAEHI39C_3KMg-XlQnt-p0kMRPuP0Npo9s0"

async def responder(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = update.message.text

    if texto.startswith("Alex"):
        contenido = texto.replace("Alex", "").strip()

        with open("notas.txt", "w") as archivo:
            archivo.write(contenido)

        await update.message.reply_text("Nota guardada exitosamente Alex!.")
    else:
        await update.message.reply_text("Por favor, comienza tu mensaje con 'Alex' para guardar una nota.")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT, responder))

app.run_polling()