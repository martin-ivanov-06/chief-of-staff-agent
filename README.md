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
- [x] Daily brief (on demand)
- [x] Automatic morning brief (Windows Task Scheduler)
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
python main.py brief                 # morning brief: tasks + news
python main.py brief "topic, topic"  # brief with your own news topics
python main.py latest                # show the most recent brief
```

Optional: set `BRIEF_TOPICS=topic one, topic two` in `.env` to choose default news topics.

## Automatic morning brief (Windows)
`run_brief.bat` runs the brief and appends output to `data\brief-log.txt`.
Schedule it for 08:00 every day:
```
schtasks /create /tn "Chief of Staff Brief" /tr "D:\Projects\chief-of-staff-agent\run_brief.bat" /sc daily /st 08:00
schtasks /run /tn "Chief of Staff Brief"      # test it now
schtasks /delete /tn "Chief of Staff Brief" /f   # remove it
```
Read the result with `python main.py latest`. The computer must be on and
the drive connected at the scheduled time.

## Structure
```
main.py          command-line interface
run_brief.bat    runs the brief (for Task Scheduler)
agent/core.py    the agent loop
agent/tools.py   tool registry + tools
agent/research.py research mode (search, read, write, save)
agent/productivity.py task list tools
agent/brief.py    daily brief (tasks + news)
```

## Adding a tool
Write a function in `agent/tools.py`, decorate it with `@registry.tool(...)`.
The agent discovers it automatically.
