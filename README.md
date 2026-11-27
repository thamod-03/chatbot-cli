# Chat Bot

A lightweight command-line chatbot built with Python and the OpenAI-compatible API. Responses are streamed directly to the terminal, and prompts are limited to 10 tokens.

## Requirements

- Python 3.14
- Pipenv
- An API key from an OpenAI-compatible provider

## Setup

Install the project dependencies:

```powershell
pipenv sync
```

Create a `.env` file in the project directory:

```env
OPENAI_API_KEY=your_api_key
OPENAI_API_BASE_URL=https://api.groq.com/openai/v1
OPENAI_MODEL=openai/gpt-oss-20b
```

Use the base URL and model required by your provider. `OPENAI_API_BASE_URL` is optional when using the standard OpenAI API endpoint. If `OPENAI_MODEL` is omitted, the application defaults to `openai/gpt-oss-20b`.

## Run

```powershell
pipenv run python chat_bot.py
```

Enter prompts of up to 10 tokens. Type `q` to exit, or press `Ctrl+C`.

## Security

Keep your API key private and do not commit `.env` to version control.
