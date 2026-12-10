"""AI engine wrapping the Google Gemini chat session and an offline fallback mode."""

import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

DEFAULT_MODEL = "gemini-3.5-flash-lite"
FALLBACK_MODEL = "gemini-3.5-flash-lite"

SYSTEM_INSTRUCTION = (
    "You are a helpful assistant. Give short, clear answers in plain text, "
    "1 to 3 sentences, or a short numbered list when asked for multiple items. "
    "No markdown symbols like ** or #."
)


class MissingAPIKeyError(Exception):
    """Raised when GEMINI_API_KEY is missing or left as the placeholder value."""


class AIChatError(Exception):
    """Raised when a Gemini API request fails or returns an empty response."""


class ChatEngine:
    """Manages Gemini chat history or rule-based offline responses."""

    def __init__(self, offline: bool = False) -> None:
        self.offline = offline
        self.model_name = DEFAULT_MODEL
        self._last_topic: str | None = None
        self._client: genai.Client | None = None
        self._chat = None

        if not self.offline:
            self._init_gemini()

    def _create_chat(self, model_name: str, history: list[types.Content] | None = None):
        """Create a Gemini chat session for the given model name."""
        return self._client.chats.create(
            model=model_name,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
            ),
            history=history,
        )

    def _init_gemini(self) -> None:
        """Load environment variables and initialize a Gemini chat session."""
        env_path = Path(__file__).resolve().parent / ".env"
        if env_path.exists():
            load_dotenv(dotenv_path=env_path)
        else:
            load_dotenv()

        api_key = os.getenv("GEMINI_API_KEY", "").strip()
        if not api_key or api_key == "your_key_here":
            raise MissingAPIKeyError("GEMINI_API_KEY is not configured.")

        self.model_name = os.getenv("GEMINI_MODEL", "").strip() or DEFAULT_MODEL
        self._client = genai.Client(api_key=api_key)
        self._chat = self._create_chat(self.model_name)

    def ask(self, message: str) -> str:
        """Send a user message and return the plain-text AI reply."""
        if self.offline:
            return self._offline_reply(message)

        try:
            response = self._chat.send_message(message)
        except errors.ClientError as exc:
            # Retry once with FALLBACK_MODEL if the configured model is deprecated/unavailable (404).
            if exc.code == 404 and self.model_name != FALLBACK_MODEL:
                history = list(self._chat.get_history())
                self.model_name = FALLBACK_MODEL
                self._chat = self._create_chat(self.model_name, history=history)
                try:
                    response = self._chat.send_message(message)
                except Exception as retry_exc:
                    raise AIChatError("Failed to get a response from Gemini.") from retry_exc
            else:
                raise AIChatError("Failed to get a response from Gemini.") from exc
        except Exception as exc:
            raise AIChatError("Failed to get a response from Gemini.") from exc

        reply = (response.text or "").strip()
        if not reply:
            raise AIChatError("Gemini returned an empty response.")
        return reply

    def _offline_reply(self, message: str) -> str:
        """Return a canned response when running without an API key."""
        query = message.lower().strip()

        if any(word in query for word in ("hello", "hi", "hey")):
            return (
                "Hello! I am in offline demo mode. Ask me about Generative AI, "
                "machine learning, or Python."
            )

        if "generative ai" in query:
            self._last_topic = "generative_ai"
            return (
                "Generative AI is a type of artificial intelligence that creates "
                "new content such as text, images, audio and code."
            )

        if "machine learning" in query:
            self._last_topic = "machine_learning"
            return (
                "Machine learning is a branch of AI where computers learn patterns "
                "from data instead of following only hardcoded rules."
            )

        if "python" in query:
            self._last_topic = "python"
            return (
                "Python is a popular, beginner-friendly programming language used "
                "for AI, data science, automation, and web development."
            )

        if any(
            word in query
            for word in ("application", "applications", "example", "examples", "uses")
        ):
            if self._last_topic == "machine_learning":
                return "1. Spam filtering\n2. Product recommendations\n3. Fraud detection"
            if self._last_topic == "python":
                return "1. AI and data scripts\n2. Web backends\n3. Task automation"
            return "1. AI chatbots\n2. Image generation\n3. Code generation"

        if "what is ai" in query or "artificial intelligence" in query:
            self._last_topic = "generative_ai"
            return (
                "Artificial intelligence enables computers to perform tasks that "
                "typically require human intelligence, like learning and reasoning."
            )

        return (
            "I am running in offline demo mode with limited answers. Try asking "
            "what Generative AI is, or ask for three real-world applications."
        )
