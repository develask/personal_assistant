
import logging
import os

from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

from telegram_bot.database import init_db, save_message, delete_user_history
from telegram_bot.decorators import restricted

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)


@restricted
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Sends a message when the command /start is issued."""
    await update.message.reply_text("Hi! I am your personal assistant. How can I help you today?")


@restricted
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Sends a message when the command /help is issued."""
    await update.message.reply_text("This is a personal assistant bot. You can interact with me by sending messages.")


@restricted
async def delete_history_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Deletes the conversation history for the user."""
    user_id = update.message.from_user.id
    if delete_user_history(user_id):
        response = "Your conversation history has been deleted."
    else:
        response = "There was an error deleting your conversation history."
    await update.message.reply_text(response)


@restricted
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handles the user's message, saves it, gets a response, saves it, and replies."""
    user_id = update.message.from_user.id
    user_message = update.message.text
    logger.info(f"Received message from user {user_id}: {user_message}")

    # Save user message to DB
    save_message(user_id, 'user', user_message)

    # TODO: Integrate with the agent module
    # For now, just echo the message
    response = f"Echo: {user_message}"

    # Save bot response to DB
    save_message(user_id, 'assistant', response)

    await update.message.reply_text(response)


def main() -> None:
    """Start the bot."""
    # Initialize the database
    init_db()

    # Get the token from environment variables
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        logger.error("TELEGRAM_BOT_TOKEN environment variable not set.")
        return

    # Create the Application and pass it your bot's token.
    application = Application.builder().token(token).build()

    # on different commands - answer in Telegram
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("delete_history", delete_history_command))

    # on non command i.e message - handle the message from user
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # Run the bot until the user presses Ctrl-C
    application.run_polling()


if __name__ == "__main__":
    main()
