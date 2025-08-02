
import argparse
import sys

# Add the project root to the python path so we can import the database module
sys.path.insert(0, '.')

from telegram_bot.database import add_authorized_user, remove_authorized_user, get_authorized_users, init_db

def main():
    # Initialize the database first to ensure tables exist
    init_db()

    parser = argparse.ArgumentParser(description="Manage authorized users for the Telegram bot.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # --- Add user command ---
    parser_add = subparsers.add_parser("add", help="Add a new authorized user.")
    parser_add.add_argument("user_id", type=int, help="The Telegram user ID to authorize.")

    # --- Remove user command ---
    parser_remove = subparsers.add_parser("remove", help="Remove an authorized user.")
    parser_remove.add_argument("user_id", type=int, help="The Telegram user ID to unauthorize.")

    # --- List users command ---
    subparsers.add_parser("list", help="List all authorized users.")

    args = parser.parse_args()

    if args.command == "add":
        if add_authorized_user(args.user_id):
            print(f"Successfully authorized user: {args.user_id}")
        else:
            print(f"Error authorizing user: {args.user_id}")

    elif args.command == "remove":
        if remove_authorized_user(args.user_id):
            print(f"Successfully unauthorized user: {args.user_id}")
        else:
            print(f"Error unauthorizing user: {args.user_id}")

    elif args.command == "list":
        users = get_authorized_users()
        if users:
            print("Authorized users:")
            for user in users:
                print(f"- {user}")
        else:
            print("No users are currently authorized.")

if __name__ == "__main__":
    main()
