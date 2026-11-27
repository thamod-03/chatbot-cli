import os
from dotenv import load_dotenv
from openai import OpenAI
import tiktoken

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
base_url = os.getenv("OPENAI_API_BASE_URL")
model = os.getenv("OPENAI_MODEL", "openai/gpt-oss-20b")

if not api_key:
  raise RuntimeError("OPENAI_API_KEY is not set")

class ChatBot:
  def __init__(self):
    self.llm = OpenAI(api_key=api_key, base_url=base_url or None)
    self.messages = [
      {
        'role': "system",
        'content': "You are a helpful assistant. your name is ChatBot. Introduce yourself in the first message. give short and helpful answers. If you don't know the answer, say 'I don't know'."
      }
    ]
    self.total_tokens = 0
    self.input_tokens = 0
    self.output_tokens = 0

    self.iteration = 0

  def trim_messages(self, max_number=4):
    if len(self.messages) > max_number:
      return

    system_messages = [msg for msg in self.messages if msg['role'] == 'system']
    other_messages = [msg for msg in self.messages if msg['role'] != 'system']

    trimmed_messages = other_messages[-max_number:]
    self.messages = [*system_messages, *trimmed_messages]

  def summarize_messages(self):
    if self.iteration % 5 != 0:
      return

    system_messages = [msg for msg in self.messages if msg['role'] == 'system']
    other_messages = [msg for msg in self.messages if msg['role'] != 'system']

    early_messages, last_messages = (other_messages[0:5], other_messages[5:])

    response = self.llm.chat.completions.create(
      model=model,
      messages=[
        {
          "role": "system",
          "content": "Summarize these messages consisely, keeping keyfacts and decisions."
        }, *early_messages
      ]
    )

    summarized_message = {
      "role": "system",
      "content": f"Summary of last five messages: {response.choices[0].message.content}"
    }

    self.messages = [*system_messages, summarized_message, *last_messages]

    return summarized_message

  def bot(self, message):
    self.messages.append({"role": "user", "content": message})

    response = self.llm.chat.completions.create(
      model=model,
      messages=self.messages,
      stream=True
    )

    response_text = ""

    for chunk in response:
      if chunk.choices:
        delta = chunk.choices[0].delta.content
        if delta:
          print(delta, end="", flush=True)
          response_text += delta
      if chunk.usage:
        self.input_tokens += chunk.usage.prompt_tokens
        self.output_tokens += chunk.usage.completion_tokens
        self.total_tokens += chunk.usage.total_tokens

    print()

    self.messages.append({"role": "assistant", "content": response_text})

    self.trim_messages(max_number=4)
    self.summarize_messages()

    return response_text

  def chat(self):
    encoding = tiktoken.get_encoding("cl100k_base")
    while True:
      self.iteration += 1
      try:
        user_input = input("Ask something: (type 'q' to terminate / 's' to summarize): ").strip()
      except (EOFError, KeyboardInterrupt):
        print("\nTerminating the chat...")
        break

      if user_input.lower() == "q":
        print("Terminating the chat...")
        self.report()
        break

      if user_input.lower() == "s":
        print(self.summarize_messages())
        continue

      token_count = len(encoding.encode(user_input))
      if token_count > 10:
        print(f"Input exceeds 10 tokens (actual: {token_count}). Please enter a shorter message.")
        continue

      self.bot(user_input)

  def report(self):
    print(f"Total input tokens: {self.input_tokens}")
    print(f"Total output tokens: {self.output_tokens}")
    print(f"Total tokens used: {self.total_tokens}")

def main():
  print("Welcome to the Chat Bot!")
  bot = ChatBot()
  bot.chat()

if __name__ == "__main__":
  main()
