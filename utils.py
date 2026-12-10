"""Utility helpers for banner display, user input, and response formatting."""

import re
import textwrap

BANNER_WIDTH = 40
BANNER_TITLE = "PYTHON AI CHATBOT"
WRAP_WIDTH = 40
NUMBERED_ITEM_PATTERN = re.compile(r"^\d+[.)]\s+")


def print_banner(title: str = BANNER_TITLE, width: int = BANNER_WIDTH) -> None:
    """Print a 40-character '=' bordered banner with a centered title."""
    border = "=" * width
    print(border)
    print(title.center(width).rstrip())
    print(border)


def get_user_name() -> str:
    """Prompt once for the user's name, defaulting to 'User' if empty."""
    name = input("Enter your name: ").strip()
    return name or "User"


def get_user_input(prompt: str) -> str:
    """Prompt the user and return stripped input."""
    return input(prompt).strip()


def format_response(text: str, width: int = WRAP_WIDTH) -> str:
    """Wrap prose paragraphs to ~40 chars while keeping numbered lists one item per line."""
    cleaned = text.strip()
    if not cleaned:
        return ""

    formatted_blocks: list[str] = []
    prose_buffer: list[str] = []

    def flush_prose() -> None:
        if prose_buffer:
            paragraph = " ".join(prose_buffer)
            formatted_blocks.append(textwrap.fill(paragraph, width=width))
            prose_buffer.clear()

    for raw_line in cleaned.splitlines():
        line = raw_line.strip()

        if not line:
            flush_prose()
            if formatted_blocks and formatted_blocks[-1] != "":
                formatted_blocks.append("")
            continue

        if NUMBERED_ITEM_PATTERN.match(line):
            flush_prose()
            formatted_blocks.append(line)
        else:
            prose_buffer.append(line)

    flush_prose()

    # Remove any trailing blank lines.
    while formatted_blocks and formatted_blocks[-1] == "":
        formatted_blocks.pop()

    return "\n".join(formatted_blocks)
