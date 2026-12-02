"""The agent loop: ask Claude, run any tools it requests, repeat until done."""
import datetime
import os
from anthropic import Anthropic

from .tools import ToolRegistry

MODEL = os.getenv("AGENT_MODEL", "claude-sonnet-5-5")

DEFAULT_SYSTEM = (
    "You are a personal chief-of-staff agent. You research topics carefully, "
    "use your tools when they help, cite the sources you used, and give clear, "
    "concise answers. You also manage the user's task list: when they share "
    "messy notes or things they need to do, turn them into clear tasks with "
    "add_task, guessing sensible due dates and priorities, then confirm what "
    "you added."
)


class Agent:
    def __init__(self, registry: ToolRegistry, system: str = DEFAULT_SYSTEM,
                 use_web_search: bool = True, max_steps: int = 10, verbose: bool = True,
                 max_tokens: int = 2000):
        self.client = Anthropic()  # reads ANTHROPIC_API_KEY from the environment
        self.registry = registry
        self.system = f"{system}\n\nToday's date is {datetime.date.today().isoformat()}."
        self.max_steps = max_steps
        self.max_tokens = max_tokens
        self.verbose = verbose
        self.messages = []  # conversation memory for this session

        self.tools = registry.schemas()
        if use_web_search:
            # Built-in search tool that runs on Anthropic's side
            self.tools.append({"type": "web_search_20250305", "name": "web_search"})

    def run(self, user_input: str) -> str:
        self.messages.append({"role": "user", "content": user_input})

        for _ in range(self.max_steps):
            response = self.client.messages.create(
                model=MODEL,
                max_tokens=self.max_tokens,
                system=self.system,
                tools=self.tools,
                messages=self.messages,
            )
            self.messages.append({"role": "assistant", "content": response.content})

            if response.stop_reason == "pause_turn":
                continue  # server-side search needs more time; keep going

            if response.stop_reason != "tool_use":
                return "".join(b.text for b in response.content if b.type == "text")

            results = []
            for block in response.content:
                if block.type == "tool_use" and self.registry.has(block.name):
                    if self.verbose:
                        print(f"  [tool] {block.name}({block.input})")
                    output = self.registry.call(block.name, block.input)
                    results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": output,
                    })
            self.messages.append({"role": "user", "content": results})

        return "Stopped: reached the maximum number of steps."
