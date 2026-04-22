import json
from dotenv import load_dotenv
load_dotenv()

from agent import AutoStreamAgent

with open("data.json") as f:
    data = json.load(f)

agent = AutoStreamAgent(data)

print("🤖 AutoStream Agent Ready!\n(type 'exit' to quit)\n")

while True:
    user_input = input("User: ")

    if user_input.lower() == "exit":
        break

    response = agent.handle_input(user_input)
    print("Agent:", response)