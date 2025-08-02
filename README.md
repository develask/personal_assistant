# Personal Assistant Project

This project is a personal assistant that uses a Large Language Model (LLM) to integrate different agents, tools, and a Telegram bot for interaction.

## Project Structure

- `agent/`: Contains the different agent implementations.
  - `react/`: ReAct agent.
  - `selfask/`: Self-Ask agent.
  - `planandexecute/`: Plan and Execute agent.
- `tools/`: Contains the tools that the agents can use.
- `mcps/`: Contains the MCPS components.
- `telegram_bot/`: Contains the Telegram bot implementation. For detailed instructions on how to set up and run the bot, see the **[Telegram Bot Guide](./telegram_bot/README.md)**.
- `manage_users.py`: A command-line script to manage authorized users for the bot.
- `requirements.txt`: Python dependencies.

## Overview

The goal of this project is to create a flexible and powerful personal assistant. The core logic is handled by different types of agents that can be configured to use a variety of tools. The main interface for interacting with the assistant is a Telegram bot.

Access to the bot is restricted to authorized users, and all conversations are saved in a local SQLite database.

## Getting Started

1.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Set up the Telegram Bot:**
    Follow the detailed instructions in the **[Telegram Bot Guide](./telegram_bot/README.md)** to configure the bot token and authorize users.

3.  **Run the Bot:**
    ```bash
    python telegram_bot/bot.py
    ```

## Contributing

[Instructions on how to contribute to the project]
