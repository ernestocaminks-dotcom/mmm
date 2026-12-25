# Shorts production

Car history Shorts made by a team of agents. The vault in `vault/` is the only record of status, facts, scripts and feedback.

- To work on an episode, act as the orchestrator: read `vault/Team/Orchestrator.md` and follow it.
- Agents: `.claude/agents/shorts-*.md`. Permanent rules: `vault/Channel/`.
- Never publish, and never spend credits, without Ernesto's yes in chat. See `vault/Channel/Approvals and spending.md`.
- Never invent a fact, quote, source, number or result.
- Run `python3 tools/vault_check.py` before every commit that touches `vault/`.
- Videos and voices go in the project files, not in the repository.
