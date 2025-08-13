# Telegram Bot Guide

This document provides a complete guide on how to set up, configure, and run the Telegram bot for the Personal Assistant project.

## Getting Started

Follow these instructions to get the project up and running on your local machine.

### Prerequisites

- Python 3.8+
- A Telegram Bot Token. You can get one by talking to the [BotFather](https://t.me/botfather) on Telegram.

### Installation

1.  **Clone the repository (if you haven't already):**
    ```bash
    git clone <repository_url>
    cd personal_assistant
    ```

2.  **Create and activate a virtual environment (recommended):**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install the project dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Configuration

### 1. Set up the Telegram Bot Token

The bot needs a token to authenticate with the Telegram API. Set it as an environment variable:

```bash
export TELEGRAM_BOT_TOKEN="YOUR_TELEGRAM_BOT_TOKEN"
```
Replace `"YOUR_TELEGRAM_BOT_TOKEN"` with the token you got from BotFather.

## User Management

Access to the bot is restricted to a list of authorized users stored in the `conversations.db` database. You need to authorize at least one user (yourself) to be able to interact with the bot.

### 1. Find Your Telegram User ID

To authorize yourself, you first need to know your unique Telegram User ID.

1.  Start the bot (see the next section).
2.  Send any message to your bot on Telegram.
3.  The bot will deny you access, but it will print a log message in your terminal containing your `user_id`. Look for a line like this:
    ```
    WARNING:__main__:Unauthorized access denied for user_id 123456789.
    ```
4.  Your `user_id` is the number at the end (e.g., `123456789`).

### 2. Authorize a User

Use the `manage_users.py` script located in this directory to add your `user_id` to the database. Note that because you are running a script from within a package, you need to use the `-m` flag.

```bash
python -m telegram_bot.manage_users add 123456789
```
(Replace `123456789` with your actual User ID).

### 3. Manage Users

You can use the `manage_users.py` script to `add`, `remove`, or `list` authorized users at any time.

-   **Add a user:** `python -m telegram_bot.manage_users add <USER_ID>`
-   **Remove a user:** `python -m telegram_bot.manage_users remove <USER_ID>`
-   **List all users:** `python -m telegram_bot.manage_users list`

## Running the Bot

Once you have installed the dependencies, configured the token, and authorized at least one user, you can run the bot with the following command from the project's root directory:

```bash
python -m telegram_bot.bot
```

The bot will start polling for new messages. You can stop it by pressing `Ctrl-C`.

## Available Commands

-   `/start`: Displays a welcome message.
-   `/help`: Shows a help message.
-   `/delete_history`: Deletes your entire conversation history from the database.

Any other message will be echoed back by the bot and the conversation will be saved to the database.
