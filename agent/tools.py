"""Tool system: every ability the agent has is a small function registered here.

To add a new ability later (calendar, email, notes...), write a function,
decorate it with @registry.tool(...), and the agent can use it. Nothing
else needs to change.
"""
import datetime
import pathlib
import re

import requests
from bs4 import BeautifulSoup

REPORTS_DIR = pathlib.Path(__file__).resolve().parent.parent / "data" / "reports"


class ToolRegistry:
    def __init__(self):
        self._tools = {}

    def tool(self, name, description, input_schema):
        """Decorator that registers a function as a tool."""
        def decorator(func):
            self._tools[name] = {
                "schema": {
                    "name": name,
                    "description": description,
                    "input_schema": input_schema,
                },
                "func": func,
            }
            return func
        return decorator

    def schemas(self):
        return [t["schema"] for t in self._tools.values()]

    def has(self, name):
        return name in self._tools

    def call(self, name, args):
        try:
            return str(self._tools[name]["func"](**args))
        except Exception as e:  # report errors to the model instead of crashing
            return f"Tool error: {e}"


registry = ToolRegistry()


@registry.tool(
    name="fetch_url",
    description="Download a web page and return its readable text. "
                "Use this to read a source in full after finding it.",
    input_schema={
        "type": "object",
        "properties": {"url": {"type": "string", "description": "Full URL starting with http"}},
        "required": ["url"],
    },
)
def fetch_url(url: str) -> str:
    resp = requests.get(url, timeout=15, headers={"User-Agent": "chief-of-staff-agent/0.1"})
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    for tag in soup(["script", "style", "nav", "footer", "header"]):
        tag.decompose()
    text = " ".join(soup.get_text(separator=" ").split())
    return text[:8000]


@registry.tool(
    name="save_report",
    description="Save a finished research report as a Markdown file. "
                "Call this once, at the end, with the complete report text.",
    input_schema={
        "type": "object",
        "properties": {
            "title": {"type": "string", "description": "Short report title"},
            "content": {"type": "string", "description": "Full report in Markdown"},
        },
        "required": ["title", "content"],
    },
)
def save_report(title: str, content: str) -> str:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:60] or "report"
    path = REPORTS_DIR / f"{datetime.date.today()}-{slug}.md"
    path.write_text(f"# {title}\n\n{content}\n", encoding="utf-8")
    return f"Saved to {path}"
