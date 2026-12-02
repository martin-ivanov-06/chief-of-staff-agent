"""Command-line interface.

  python main.py                      chat with the agent
  python main.py research "a topic"   run a full research report
  python main.py tasks                show your open tasks
In chat you can also type:  /research a topic
"""
import sys

from dotenv import load_dotenv

load_dotenv()

from agent import Agent
from agent.productivity import list_tasks
from agent.research import run_research
from agent.tools import registry


def main():
    if len(sys.argv) == 2 and sys.argv[1] == "tasks":
        print(list_tasks("open"))
        return

    if len(sys.argv) > 2 and sys.argv[1] == "research":
        print(run_research(" ".join(sys.argv[2:])))
        return

    agent = Agent(registry)
    print("Chief of Staff agent ready. Type 'quit' to exit, '/research <topic>' for a report.\n")
    while True:
        user_input = input("you > ").strip()
        if user_input.lower() in {"quit", "exit"}:
            break
        if not user_input:
            continue
        if user_input.startswith("/research "):
            print("\n" + run_research(user_input[len("/research "):]) + "\n")
            continue
        print("\n" + agent.run(user_input) + "\n")


if __name__ == "__main__":
    main()
