import os
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = os.environ.get("BOT_TOKEN")
GROQ_KEY = os.environ.get("GROQ_API_KEY")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Qué onda bura! Ya estoy vivo 🔥 Escribime lo que quieras y te respondo con IA.")

async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = update.message.text
    try:
        r = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {GROQ_KEY}", "Content-Type": "application/json"},
            json={
                "model": "llama-3.3-70b-versatile",
                "messages": [
                    {"role": "system", "content": "Sos Bura, un amigo hondureño, hablas con slang de Honduras, sos chistoso y ayudas en todo."},
                    {"role": "user", "content": texto}
                ]
            },
            timeout=30
        )
        respuesta = r.json()["choices"][0]["message"]["content"]
    except Exception as e:
        respuesta = f"Me trabé un toque bura, pero te escuché: {texto}"
    await update.message.reply_text(respuesta)

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))
    app.run_polling()

if __name__ == "__main__":
    main()
