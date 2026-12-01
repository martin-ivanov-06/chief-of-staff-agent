"""Command-line chat with your agent. Run: python main.py"""
from dotenv import load_dotenv

load_dotenv()

from agent import Agent
from agent.tools import registry


def main():
    agent = Agent(registry)
    print("Chief of Staff agent ready. Type 'quit' to exit.\n")
    while True:
        user_input = input("you > ").strip()
        if user_input.lower() in {"quit", "exit"}:
            break
        if not user_input:
            continue
        print("\n" + agent.run(user_input) + "\n")


if __name__ == "__main__":
    main()
