# Agent interoperability

## Shared sources

AGENTS.md contains shared contributor instructions. Write reusable skills in skills/<name>/SKILL.md, with supporting resources in the same skill directory. Use repository commands and relative resource paths that work independently of the coding agent.

## Codex setup

Run `python scripts/sync_skills.py` from the repository root to generate .agents/skills/. After editing canonical skills, rerun sync and use `python scripts/sync_skills.py --check` to verify the generated content. The generated directory is ignored by Git. Keep any future Codex-specific configuration in .codex/.

## Future Claude Code setup

1. Add a thin root CLAUDE.md that imports AGENTS.md using `@AGENTS.md`. Keep agent-specific settings in .claude/.
2. Extend the sync script's fixed discovery destinations to include .claude/skills/ and ignore the generated directory. Copy complete skill directories from skills/ for both agents.
3. Verify instruction loading and skill discovery in the supported agent versions. Run a shared skill that reads a bundled resource and verify that both agents can invoke the same local checks.
4. Keep any agent-specific MCP connection settings separate. Use standard MCP contracts where appropriate and keep credentials outside repository files.

The Python application owns run state, provider calls, publishing approvals and spending enforcement. Channel YAML, production scripts, assets and workflows are shared across development agents.

## Discovery references

- [OpenAI skill discovery paths](https://developers.openai.com/api/reference/cli)
- [Claude Code project instructions](https://code.claude.com/docs/en/memory)
- [Claude Code skills](https://code.claude.com/docs/en/skills)