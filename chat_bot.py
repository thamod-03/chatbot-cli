import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
base_url = os.getenv("OPENAI_API_BASE_URL")
model = os.getenv("OPENAI_MODEL", "openai/gpt-oss-20b")

if not api_key:
  raise RuntimeError("OPENAI_API_KEY is not set")

llm = OpenAI(api_key=api_key, base_url=base_url or None)

messages = [
  {
    'role': "system",
    'content': "You are a helpful assistant. your name is ChatBot. Introduce yourself in the first message. give short and helpful answers. If you don't know the answer, say 'I don't know'."
  }
]

def bot(message):
  messages.append({"role": "user", "content": message})

  response = llm.chat.completions.create(
    model=model,
    messages=messages
  )

  response_text = response.choices[0].message.content

  messages.append({"role": "assistant", "content": response_text})

  return response_text


def chat():
  while True:
    try:
      user_input = input("Ask something: (type 'q' to terminate): ").strip()
    except (EOFError, KeyboardInterrupt):
      print("\nTerminating the chat...")
      break

    if user_input.lower() == "q":
      print("Terminating the chat...")
      break

    bot_answer = bot(user_input)
    print(bot_answer)

def main():
  print("Welcome to the Chat Bot!")
  chat()

if __name__ == "__main__":
  main()
