"""Command-line entry point and interactive chat loop for the Python AI Chatbot."""

import sys

from ai_engine import AIChatError, ChatEngine, MissingAPIKeyError
from utils import format_response, get_user_input, get_user_name, print_banner

EXIT_COMMANDS = {"exit", "quit", "bye"}
GOODBYE_MESSAGE = "Thank you for using the chatbot!"


def create_engine(force_offline: bool = False) -> ChatEngine | None:
    """Create the ChatEngine, offering offline mode if the API key is missing."""
    try:
        return ChatEngine(offline=force_offline)
    except MissingAPIKeyError:
        print("Error: GEMINI_API_KEY is missing.")
        print("Setup steps:")
        print("  1. Copy .env.example to .env")
        print("  2. Set GEMINI_API_KEY=AQ.Ab8RN6K6ryKc4weX33srLcU6o8vO0mbtOqCsrfel5AjPHIi6hQ inside .env")
        print()

        try:
            choice = input("Start in offline demo mode instead? (y/n): ").strip().lower()
        except (KeyboardInterrupt, EOFError):
            print(f"\n{GOODBYE_MESSAGE}")
            return None

        if choice in {"y", "yes"}:
            print()
            return ChatEngine(offline=True)

        print("Exiting. Please configure your .env file and try again.")
        return None


def run_chat_loop(engine: ChatEngine, name: str) -> None:
    """Run the prompt/response loop until the user exits."""
    while True:
        user_input = get_user_input(f"{name}: ")
        if not user_input:
            continue

        if user_input.lower() in EXIT_COMMANDS:
            print(f"\n{GOODBYE_MESSAGE}")
            break

        try:
            reply = engine.ask(user_input)
        except AIChatError:
            print("\nAI: Sorry, something went wrong. Please try again.\n")
            continue

        formatted = format_response(reply)
        print(f"\nAI:\n{formatted}\n")


def main() -> None:
    """Initialize the chatbot and handle graceful shutdown."""
    force_offline = "--offline" in sys.argv
    engine = create_engine(force_offline=force_offline)
    if engine is None:
        return

    try:
        print_banner()
        print()
        name = get_user_name()
        print(f"\nWelcome {name}!")
        print("Ask me anything. Type 'exit' to quit.\n")
        run_chat_loop(engine, name)
    except (KeyboardInterrupt, EOFError):
        print(f"\n\n{GOODBYE_MESSAGE}")


if __name__ == "__main__":
    main()
