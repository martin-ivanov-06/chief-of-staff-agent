"""Daily brief: combines your task list with fresh news into one morning summary."""
import os

from .core import Agent
from .tools import registry

BRIEF_SYSTEM = """You are a morning-brief agent. Do this in order:
1. Call list_tasks to see the user's open tasks.
2. Search the web for the latest news on the user's topics (1-2 searches per
   topic, at most 4 searches in total).
3. Write a short Markdown brief (under 400 words) with these sections:
   ## Top priorities - at most 3 tasks: overdue first, then high priority or
      soonest due. Say in a few words why each one matters today.
   ## Also on your list - one line, or "Nothing else" if there is nothing.
   ## News digest - 3 to 5 items, one sentence each, each with its source URL.
   ## Suggested focus - one sentence on how to spend the day.
4. Save it by calling save_report with the title "Daily Brief". Do not repeat
   the title inside the content.
5. Reply with the full brief text so it can be read right away.
Only report news you actually found. If the task list is empty, say so."""


def run_brief(topics: str = "", verbose: bool = True) -> str:
    topics = topics or os.getenv("BRIEF_TOPICS", "AI and technology news")
    agent = Agent(registry, system=BRIEF_SYSTEM, max_steps=12,
                  max_tokens=3000, verbose=verbose)
    return agent.run(f"Create my daily brief. News topics: {topics}")
