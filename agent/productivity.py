"""Productivity tools: a simple task list saved in data/tasks.json."""
import datetime
import json
import pathlib

from .tools import registry

TASKS_FILE = pathlib.Path(__file__).resolve().parent.parent / "data" / "tasks.json"
PRIORITY_ORDER = {"high": 0, "medium": 1, "low": 2}


def _load():
    if TASKS_FILE.exists():
        return json.loads(TASKS_FILE.read_text(encoding="utf-8"))
    return []


def _save(tasks):
    TASKS_FILE.parent.mkdir(parents=True, exist_ok=True)
    TASKS_FILE.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def _line(t):
    due = f" (due {t['due']})" if t["due"] else ""
    return f"[{t['id']}] ({t['priority']}) {t['title']}{due}"


@registry.tool(
    name="add_task",
    description="Add a task to the user's task list. When given messy notes, "
                "call this once per clear action item.",
    input_schema={
        "type": "object",
        "properties": {
            "title": {"type": "string", "description": "Short, clear action"},
            "due": {"type": "string", "description": "Due date as YYYY-MM-DD, or empty"},
            "priority": {"type": "string", "enum": ["high", "medium", "low"]},
        },
        "required": ["title"],
    },
)
def add_task(title: str, due: str = "", priority: str = "medium") -> str:
    if priority not in PRIORITY_ORDER:
        priority = "medium"
    tasks = _load()
    task = {
        "id": max((t["id"] for t in tasks), default=0) + 1,
        "title": title,
        "due": due,
        "priority": priority,
        "done": False,
        "created": datetime.date.today().isoformat(),
    }
    tasks.append(task)
    _save(tasks)
    return f"Added {_line(task)}"


@registry.tool(
    name="list_tasks",
    description="Show the user's tasks, most important first.",
    input_schema={
        "type": "object",
        "properties": {"status": {"type": "string", "enum": ["open", "done", "all"]}},
    },
)
def list_tasks(status: str = "open") -> str:
    tasks = _load()
    if status == "open":
        tasks = [t for t in tasks if not t["done"]]
    elif status == "done":
        tasks = [t for t in tasks if t["done"]]
    if not tasks:
        return "No tasks."
    tasks.sort(key=lambda t: (PRIORITY_ORDER[t["priority"]], t["due"] or "9999"))
    return "\n".join(_line(t) for t in tasks)


@registry.tool(
    name="complete_task",
    description="Mark a task as done, using its id number from list_tasks.",
    input_schema={
        "type": "object",
        "properties": {"task_id": {"type": "integer"}},
        "required": ["task_id"],
    },
)
def complete_task(task_id: int) -> str:
    tasks = _load()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            _save(tasks)
            return f"Completed {_line(t)}"
    return f"No task with id {task_id}."
