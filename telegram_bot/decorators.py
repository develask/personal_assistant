
from functools import wraps
import logging

from telegram import Update
from telegram.ext import ContextTypes

from telegram_bot.database import is_user_authorized

logger = logging.getLogger(__name__)

def restricted(func):
    """
    Decorator to restrict access to a handler to authorized users from the database.
    """
    @wraps(func)
    async def wrapped(update: Update, context: ContextTypes.DEFAULT_TYPE, *args, **kwargs):
        user_id = update.effective_user.id

        if not is_user_authorized(user_id):
            logger.warning(f"Unauthorized access denied for user_id {user_id}.")
            await update.message.reply_text("Sorry, you are not authorized to use this bot.")
            return
        
        logger.info(f"Authorized access for user_id {user_id}.")
        return await func(update, context, *args, **kwargs)
    return wrapped
