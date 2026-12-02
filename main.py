"""Command-line interface.

  python main.py                      chat with the agent
  python main.py research "a topic"   run a full research report
  python main.py tasks                show your open tasks
  python main.py brief ["topics"]     tasks + news in one morning brief
  python main.py latest               show the most recent saved brief
In chat you can also type:  /research a topic   or   /brief
"""
import sys

sys.stdout.reconfigure(errors="replace")  # never crash on odd characters

from dotenv import load_dotenv

load_dotenv()

from agent import Agent
from agent.brief import run_brief
from agent.productivity import list_tasks
from agent.research import run_research
from agent.tools import REPORTS_DIR, registry


def main():
    if len(sys.argv) == 2 and sys.argv[1] == "tasks":
        print(list_tasks("open"))
        return

    if len(sys.argv) == 2 and sys.argv[1] == "latest":
        briefs = sorted(REPORTS_DIR.glob("*-daily-brief.md"))
        print(briefs[-1].read_text(encoding="utf-8") if briefs else "No briefs yet.")
        return

    if len(sys.argv) >= 2 and sys.argv[1] == "brief":
        print(run_brief(" ".join(sys.argv[2:])))
        return

    if len(sys.argv) > 2 and sys.argv[1] == "research":
        print(run_research(" ".join(sys.argv[2:])))
        return

    agent = Agent(registry)
    print("Chief of Staff agent ready. Type 'quit' to exit, '/research <topic>' for a report, '/brief' for your morning brief.\n")
    while True:
        user_input = input("you > ").strip()
        if user_input.lower() in {"quit", "exit"}:
            break
        if not user_input:
            continue
        if user_input == "/brief" or user_input.startswith("/brief "):
            print("\n" + run_brief(user_input[len("/brief"):].strip()) + "\n")
            continue
        if user_input.startswith("/research "):
            print("\n" + run_research(user_input[len("/research "):]) + "\n")
            continue
        print("\n" + agent.run(user_input) + "\n")


if __name__ == "__main__":
    main()
