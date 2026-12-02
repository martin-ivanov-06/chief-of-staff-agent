# Chief of Staff Agent

A personal AI agent built on the Claude API that combines **productivity**
(email, calendar, tasks) with **research** (search, read, summarize, report).

## Status
- [x] Core agent loop
- [x] Tool system
- [x] Web research (built-in search + page reader)
- [x] Report saving + research mode
- [x] Task list (add, list, complete; notes to tasks)
- [ ] Calendar and email
- [ ] Scheduled daily brief
- [ ] Web dashboard

## Setup
```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env           # then add your API key
python main.py
```

## Usage
```bash
python main.py                       # chat
python main.py research "a topic"    # saves a report to data/reports/
python main.py tasks                 # show open tasks
```

## Structure
```
main.py          command-line interface
agent/core.py    the agent loop
agent/tools.py   tool registry + tools
agent/research.py research mode (search, read, write, save)
agent/productivity.py task list tools
```

## Adding a tool
Write a function in `agent/tools.py`, decorate it with `@registry.tool(...)`.
The agent discovers it automatically.
