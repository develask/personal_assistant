
import sqlite3
import logging

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

DB_PATH = "conversations.db"

def init_db():
    """Initializes the database and creates tables if they don't exist."""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        # Create messages table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                sender TEXT NOT NULL,
                message TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        # Create authorized_users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS authorized_users (
                user_id INTEGER PRIMARY KEY
            )
        """)
        conn.commit()
        conn.close()
        logger.info("Database initialized successfully.")
    except sqlite3.Error as e:
        logger.error(f"Database error: {e}")

def save_message(user_id, sender, message):
    """Saves a message to the database."""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO messages (user_id, sender, message)
            VALUES (?, ?, ?)
        """, (user_id, sender, message))
        conn.commit()
        conn.close()
    except sqlite3.Error as e:
        logger.error(f"Failed to save message: {e}")

def delete_user_history(user_id):
    """Deletes all messages for a given user_id."""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM messages WHERE user_id = ?", (user_id,))
        conn.commit()
        conn.close()
        logger.info(f"Deleted history for user_id: {user_id}")
        return True
    except sqlite3.Error as e:
        logger.error(f"Failed to delete history for user_id {user_id}: {e}")
        return False

# --- User Authorization Functions ---

def add_authorized_user(user_id: int):
    """Adds a user to the authorized list."""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("INSERT OR IGNORE INTO authorized_users (user_id) VALUES (?)", (user_id,))
        conn.commit()
        conn.close()
        logger.info(f"Added/updated authorized user: {user_id}")
        return True
    except sqlite3.Error as e:
        logger.error(f"Failed to add authorized user {user_id}: {e}")
        return False

def remove_authorized_user(user_id: int):
    """Removes a user from the authorized list."""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM authorized_users WHERE user_id = ?", (user_id,))
        conn.commit()
        conn.close()
        logger.info(f"Removed authorized user: {user_id}")
        return True
    except sqlite3.Error as e:
        logger.error(f"Failed to remove authorized user {user_id}: {e}")
        return False

def get_authorized_users() -> list[int]:
    """Gets a list of all authorized user IDs."""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT user_id FROM authorized_users")
        user_ids = [item[0] for item in cursor.fetchall()]
        conn.close()
        return user_ids
    except sqlite3.Error as e:
        logger.error(f"Failed to get authorized users: {e}")
        return []

def is_user_authorized(user_id: int) -> bool:
    """Checks if a user is in the authorized list."""
    return user_id in get_authorized_users()
