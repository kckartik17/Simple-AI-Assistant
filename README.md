# Simple AI Assistant

A command-line chat assistant that uses an OpenAI-compatible chat completions API and can call tools for the current time and weather.

## Requirements

- Python
- An API key and endpoint for a provider that supports chat completions and tool calling

## Setup

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

   On Windows, activate it with:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

2. Install the dependencies:

   ```bash
   pip install openai python-dotenv requests
   ```

3. Copy `.env.example` to `.env` and set your provider values:

   ```dotenv
   BASE_URL=your-base-url
   API_KEY=your-api-key
   MODEL=your-model
   ```

## Run

```bash
python simple_ai_assistant.py
```

Enter a message at the `You:` prompt. The assistant can use tools to get the current time and weather; if you ask for weather without naming a city, it uses Sonipat. Weather lookup requires an internet connection.

Enter `exit`, `quit`, `bye`, `goodbye`, `stop`, `end`, or `close` to end the chat.
