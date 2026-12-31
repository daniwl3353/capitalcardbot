import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
import requests

BOT_TOKEN = os.getenv("BOT_TOKEN")
SOLANA_WALLET = os.getenv("SOLANA_WALLET", "TU_DIRECCION_SOLANA_AQUI")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("💳 Tarjetas de Regalo", callback_data="tarjetas")],
        [InlineKeyboardButton("💰 Precio Crypto", callback_data="crypto")],
        [InlineKeyboardButton("🤖 Hablar con IA", callback_data="ia")],
    ]
    await update.message.reply_text(
        "Qué onda bura! 🔥 ¿Qué querés?",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def botones(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    if query.data == "tarjetas":
        keyboard = [
            [InlineKeyboardButton("💳 Tarjeta $150 - $27", callback_data="card150")],
            [InlineKeyboardButton("💳 Tarjeta $250 - $37", callback_data="card250")],
            [InlineKeyboardButton("⬅️ Volver", callback_data="volver")],
        ]
        await query.edit_message_text("Elegí tu tarjeta 💳:", reply_markup=InlineKeyboardMarkup(keyboard))
    
    elif query.data in ["card150", "card250"]:
        precio = "$27" if query.data == "card150" else "$37"
        monto = "$150" if query.data == "card150" else "$250"
        await query.edit_message_text(
            f"💳 Tarjeta de Regalo {monto}\n"
            f"Precio: {precio}\n\n"
            f"Mandá el pago en Solana a:\n`{SOLANA_WALLET}`\n\n"
            f"Después mandame el comprobante por acá y te doy tu tarjeta 🔥",
            parse_mode="Markdown"
        )
    
    elif query.data == "crypto":
        try:
            r = requests.get("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,solana&vs_currencies=usd", timeout=10).json()
            texto = f"💰 PRECIOS EN VIVO:\nBTC: ${r['bitcoin']['usd']}\nETH: ${r['ethereum']['usd']}\nSOL: ${r['solana']['usd']}"
        except:
            texto = "No pude traer los precios ahora, intentá de nuevo."
        await query.edit_message_text(texto)
    
    elif query.data == "volver":
        await start(update, context)

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(botones))
    app.run_polling()

if __name__ == "__main__":
    main()

