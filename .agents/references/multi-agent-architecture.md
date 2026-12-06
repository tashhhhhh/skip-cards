# Multi-Agent Orchestration Playbook (`skip-cards`)

Standard Orchestrator-Worker + Independent Verifier topology governed by `control-center`:

1. **Coordinator (Main Agent)**: Owns user communication, planning, synthesis, and git/PR actions.
2. **Researcher (`.agents/agents/researcher.md`)**: Read-only context firewall returning bounded `<=400`-token briefs.
3. **Implementer (`.agents/agents/implementer.md`)**: Scoped worker editing explicitly assigned files and running real verification commands.
4. **Verifier (`.agents/agents/verifier.md`)**: Fresh-context adversarial reviewer running `.agents/skills/pr-reviewer/SKILL.md` before PR creation or merge.
5. **Memory Steward (`.agents/agents/memory-steward.md`)**: Routes durable lessons via `never-forget` / `memory-capture` and writes `.agents/HANDOFF.md` before compaction or session close.
