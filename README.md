# Chat Bot

A simple command-line chatbot built with Python and the OpenAI-compatible API.

## Requirements

- Python 3.14
- Pipenv
- An API key for your OpenAI-compatible provider

## Setup

```powershell
pipenv sync
```

Set the following values in `.env`:

```env
OPENAI_API_KEY=your_api_key
OPENAI_API_BASE_URL=https://api.groq.com/openai/v1
OPENAI_MODEL=openai/gpt-oss-20b
```

`OPENAI_API_BASE_URL` is optional for providers using the standard OpenAI endpoint.

## Run

```powershell
pipenv run python chat_bot.py
```

Enter a message at the prompt. Type `q` or press `Ctrl+C` to exit.

## Security

Never commit `.env` or share API keys. Revoke and replace any key that has been exposed.
