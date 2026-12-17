from zalo_bot import Update
from zalo_bot.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from google import genai
import os
import re
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Global variable for bot name (will be fetched from API)
BOT_NAME = None

# Initialize Gemini AI client (loads GEMINI_API_KEY from .env)
client = genai.Client()

# Simple AI assistant system prompt
SYSTEM_PROMPT = """Bạn là một trợ lý AI thông minh và thân thiện.
Hãy trả lời câu hỏi của người dùng một cách hữu ích, chính xác và súc tích.
Trả lời bằng tiếng Việt trừ khi người dùng yêu cầu ngôn ngữ khác."""

# Store conversation history for context
user_conversations = {}

# Flag to track if bot info has been fetched
_bot_info_fetched = False

async def fetch_and_set_bot_name(bot):
    """Fetch bot info and set the global BOT_NAME (called lazily on first message)"""
    global BOT_NAME, _bot_info_fetched

    if not _bot_info_fetched:
        try:
            bot_user = await bot.get_me()
            BOT_NAME = bot_user.display_name
            print(f"✅ Bot Name: {BOT_NAME}")
            print(f"   ID: {bot_user.id}")
            print(f"   Account: {bot_user.account_name}")
            _bot_info_fetched = True
        except Exception as e:
            print(f"⚠️ Failed to fetch bot info: {e}")
            BOT_NAME = "Bot"
            _bot_info_fetched = True

def generate_ai_response(user_id, user_message):
    """Generate response using Gemini AI"""
    try:
        # Get conversation history
        if user_id not in user_conversations:
            user_conversations[user_id] = []

        # Build the full prompt with context (last 3 exchanges)
        history = user_conversations[user_id]
        context = "\n".join([f"User: {h['user']}\nBot: {h['bot']}" for h in history[-3:]])

        if context:
            full_prompt = f"{SYSTEM_PROMPT}\n\nLịch sử trò chuyện:\n{context}\n\nUser: {user_message}\nBot:"
        else:
            full_prompt = f"{SYSTEM_PROMPT}\n\nUser: {user_message}\nBot:"

        # Call Gemini API
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            
            contents=full_prompt,
        )

        ai_response = response.text.strip()

        # Store in conversation history
        user_conversations[user_id].append({
            "user": user_message,
            "bot": ai_response
        })

        # Keep only last 10 exchanges
        if len(user_conversations[user_id]) > 10:
            user_conversations[user_id] = user_conversations[user_id][-10:]

        return ai_response

    except Exception as e:
        print(f"❌ Lỗi Gemini AI: {e}")
        return "Xin lỗi, mình gặp vấn đề kỹ thuật. Vui lòng thử lại!"

def filter_bot_mention(text):
    """Remove bot mention from text and check if bot was mentioned"""
    # Create dynamic pattern based on BOT_NAME
    # Escape special regex characters and replace spaces with \s+ for flexible matching
    escaped_name = re.escape(BOT_NAME).replace(r'\ ', r'\s+')
    pattern = rf'@{escaped_name}\s*\d*'

    # Check if bot was mentioned (case-insensitive)
    is_mentioned = bool(re.search(pattern, text, flags=re.IGNORECASE))

    # Remove the mention from text
    cleaned_text = re.sub(pattern, '', text, flags=re.IGNORECASE).strip()

    return is_mentioned, cleaned_text

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle all incoming messages"""
    # Fetch bot info on first message
    await fetch_and_set_bot_name(context.bot)

    print(update)
    user_id = update.effective_user.id
    original_text = update.message.text.strip()

    # Check if message is in a group
    chat_type = getattr(update.message.chat, 'type', 'private')
    is_group = chat_type and chat_type.upper() == 'GROUP'

    # Filter bot mention
    is_mentioned, text = filter_bot_mention(original_text)

    # Log processed message
    if is_group and is_mentioned:
        print(f"✅ Đã lọc mention. Text gốc: '{original_text}' → Text xử lý: '{text}'")

    # If text is empty after removing mention, send a greeting
    if not text:
        await update.message.reply_text("Xin chào! Bạn cần mình giúp gì?")
        return

    # Generate AI response using Gemini
    response = generate_ai_response(user_id, text)

    await update.message.reply_text(response)

def main():
    """Main function to run the bot"""
    # Load bot token from environment variable
    BOT_TOKEN = os.getenv("ZALO_BOT_TOKEN")

    if not BOT_TOKEN:
        print("❌ Error: ZALO_BOT_TOKEN not found in .env file!")
        return

    # Build the application
    print("🔄 Initializing bot...")
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # Add message handler
    app.add_handler(MessageHandler(filters.TEXT, handle_message))

    print("🤖 Bot đang chạy...")
    print("⏳ Long polling đang lắng nghe...")

    try:
        # Run long polling
        app.run_polling()
    except KeyboardInterrupt:
        print("\n✋ Bot đã dừng.")

if __name__ == '__main__':
    main()
