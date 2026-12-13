import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(Path(__file__).resolve().parent / ".env")
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"]
)
MODEL = "openrouter/free"

system_context = input("Enter system context (or leave blank for default): ")

if not system_context.strip():
    system_context = "You are a helpful assistant for Aloha Bikes."
    messages = [{"role": "system", "content": system_context}]
    print("Welcome to your custom chatbot. Type your messages below. Type 'exit', 'quit', or 'bye' to end the chat.")

messages = [{"role": "system", "content": "You are a helpful assistant for Aloha Bikes."}]

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit", "bye"]:
        print("Exiting the chat. Goodbye!")
        break
    if not user_input.strip():
        print("Please enter a message.")
        continue
    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages
    )

    reply = response.choices[0].message.content
    print(f"Assistant: {reply}")
    messages.append({"role": "assistant", "content": reply})
    # 1. Exit if the user types quit
    # 2. Append the user's message to messages
    # 3. Call client.chat.completions.create() with the full messages list
    # 4. Print the reply
    # 5. Append the reply as an assistant message