# Chief of Staff Agent

A personal AI agent built on the Claude API that combines **productivity**
(email, calendar, tasks) with **research** (search, read, summarize, report).

## Status
- [x] Core agent loop
- [x] Tool system
- [x] Web research (built-in search + page reader)
- [ ] Report saving
- [ ] Productivity module (calendar, email, tasks)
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

## Structure
```
main.py          command-line interface
agent/core.py    the agent loop
agent/tools.py   tool registry + tools
```

## Adding a tool
Write a function in `agent/tools.py`, decorate it with `@registry.tool(...)`.
The agent discovers it automatically.
