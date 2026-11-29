# AI Content Factory

Use this file as the shared project instructions for contributors and coding agents.

- Keep production logic in `src/content_factory/`. Keep coding-agent setup out of runtime imports and dependencies.
- Put channel-specific settings in `config/channels/` and source brand assets in `assets/brands/` by channel ID. Keep secrets and generated media out of version control.
- Edit reusable skills in `skills/`. Regenerate Codex discovery files with `python scripts/sync_skills.py` and verify them with `python scripts/sync_skills.py --check`.
- Keep provider integrations behind application interfaces. Verify supported capabilities before introducing an integration.
- Enforce publishing approval and spending controls in the application before enabling live operations. Preserve channel isolation in data access, credentials and reporting.
- Use local fixtures or test providers for automated checks. Ask before installing external dependencies or connecting accounts.
- Keep changes scoped to the active phase. See `docs/architecture.md` and `docs/roadmap.md` for the design and implementation order.
