# Python AI Chatbot

A beginner-friendly Python command-line AI chatbot powered by the Google Gemini API (`google-genai`), with conversation memory and an offline fallback demo mode.

## Project Structure

```text
chatbot/
├── main.py            # entry point and chat loop
├── ai_engine.py       # Gemini client + chat session + fallback logic
├── utils.py           # banner, text wrapping, input helpers
├── .env.example       # GEMINI_API_KEY=your_key_here
├── requirements.txt   # google-genai, python-dotenv
└── README.md          # setup + run instructions + sample output
```

## Setup & Run (Windows)

1. Open a terminal in the `chatbot` folder.
2. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
4. Configure your API key:
   ```powershell
   copy .env.example .env
   ```
   Open `.env` and replace `your_key_here` with your Google Gemini API key.
   Optionally set `GEMINI_MODEL` in `.env` (defaults to `gemini-3.5-flash-lite`).
5. Run the chatbot:
   ```powershell
   python main.py
   ```
   If no API key is configured, the program shows setup instructions and lets you choose offline demo mode (`y`) or exit (`n`). You can also launch offline mode directly with `python main.py --offline`.

## Sample Output

```text
========================================
           PYTHON AI CHATBOT
========================================

Enter your name: Sakthi

Welcome Sakthi!
Ask me anything. Type 'exit' to quit.

Sakthi: What is Generative AI?

AI:
Generative AI is a type of artificial
intelligence that creates new content
such as text, images, audio and code.

Sakthi: Give me three real-world applications.

AI:
1. AI chatbots
2. Image generation
3. Code generation

Sakthi: exit

Thank you for using the chatbot!
```
