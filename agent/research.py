"""Research mode: search, read sources, write a report, save it to a file."""
from .core import Agent
from .tools import registry

RESEARCH_SYSTEM = """You are a careful research agent. Given a topic:
1. Search the web from several different angles (at least 3 searches).
2. Read the 2-3 most useful pages in full with fetch_url.
3. Write a report in Markdown with these sections: Summary (3-4 sentences),
   Key Findings (bullets), Open Questions, Sources (list of URLs).
4. Save it by calling save_report, then reply with a 2-sentence summary and
   the saved file path.
Only state facts you found in sources, and say so when sources disagree."""


def run_research(topic: str, verbose: bool = True) -> str:
    agent = Agent(registry, system=RESEARCH_SYSTEM, max_steps=20,
                  max_tokens=4000, verbose=verbose)
    return agent.run(f"Research this topic and save a report: {topic}")
