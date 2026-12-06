## Summary
- <!-- What changed and why -->

## Verification
### Ran here
- [ ] `python3 tests/test_repo_invariants.py`
- [ ] Fresh-context verifier review (`.agents/skills/pr-reviewer/SKILL.md`)

### Not verified here
- <!-- List untested environments, OSes, or target devices -->

## Invariants & Hygiene Checklist
- [ ] `AGENTS.md` stays `<=150` lines with no shadowing `CLAUDE.md`
- [ ] No symlinks under `.agents/` and zero committed secrets
- [ ] Durable lessons/invariants captured via `never-forget` / `memory-capture`
