from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from google import genai
from google.genai import types

# Kredensial Asli Anda
TELEGRAM_TOKEN = "8970452202:AAGB8T33NaC05AOYMo2u4g_l9v_yoY3-I_8"
GEMINI_API_KEY = "AIzaSyD_xCuzB8FOL5Yw4PA8GH7WaSIROY6htUM"

ai_client = genai.Client(api_key="AIzaSyD_xCuzB8FOL5Yw4PA8GH7WaSIROY6htUM")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_name = update.effective_user.first_name
    await update.message.reply_text(
        f"Halo {user_name}! Saya adalah Asisten AI gratis Anda.\n"
        "Silakan tanyakan apa saja, saya siap menjawab! 🤖"
    )

async def tanya_gemini(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    chat_id = update.effective_chat.id
    await context.bot.send_chat_action(chat_id=chat_id, action="typing")
    
    try:
        response = ai_client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_message,
            config=types.GenerateContentConfig(
                system_instruction="Kamu adalah asisten AI yang cerdas dan ramah. Jawab semua pertanyaan pengguna dengan jelas menggunakan bahasa Indonesia yang santai."
            )
        )
        await update.message.reply_text(response.text)
    except Exception as e:
        print(f"Error: {e}")
        await update.message.reply_text("Maaf, otak AI saya sedang mengalami gangguan.")

def main():
    app = Application.builder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, tanya_gemini))
    print("Bot AI Gemini gratis sedang berjalan... Tekan Ctrl+C untuk mematikan.")
    app.run_polling()

if __name__ == "__main__":
    main()