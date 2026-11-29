# AI Content Factory

AI Content Factory is a Python project for producing and reviewing short-form content across independent brands. Its first channel, HalloMinute, teaches German to international learners at CEFR levels A1–B2.

The first pilot package, [Ordering Coffee in German](content/ch-001/ordering-coffee-in-german/brief.md), includes the script, storyboard, generation prompts and subtitle draft. The reusable production skills live in [skills/](skills/).

## Local checks

Use Python 3.11 or newer. From the repository root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install 'PyYAML>=6,<7'
$env:PYTHONPATH = 'src'
.\.venv\Scripts\python.exe -m content_factory.channel_config config/channels/ch-001.yaml
.\.venv\Scripts\python.exe -m unittest discover -s tests
.\.venv\Scripts\python.exe scripts/sync_skills.py
.\.venv\Scripts\python.exe scripts/sync_skills.py --check
```

## Project files

- [HalloMinute channel brief](config/channels/ch-001.yaml)
- [Architecture](docs/architecture.md)
- [Implementation roadmap](docs/roadmap.md)
- [Agent interoperability](docs/agent-interoperability.md)
- [Shared contributor instructions](AGENTS.md)
