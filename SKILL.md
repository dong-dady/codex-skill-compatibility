---
name: codex-skill-compatibility
description: Use when auditing, installing, or adapting imported Claude, Superpowers, gstack, Remotion, or other non-Codex skills; when AGENTS.md needs compact compatibility mappings; or when external skill wording mentions TodoWrite, Task tool, CLAUDE.md, docs/superpowers, .claude, AskUserQuestion, or similar non-Codex terms.
---

# Codex Skill Compatibility

## Overview

Translate external skill wording into Codex-native behavior without bloating global instructions. Add only repeated, cross-skill terms to global `AGENTS.md`; route domain-specific problems to skill rewrites.

## Workflow

1. Inspect the active skill roots:
   - `~/.agents/skills/`
   - `~/.codex/skills/`
   - Project `.codex/skills/` when present.
2. Run the scanner when broad compatibility drift is suspected:
   ```bash
   cd <skill-dir>
   python3 scripts/scan_compat_terms.py
   ```
3. Classify each hit:
   - **global-mapping:** repeated external tool vocabulary Codex can safely translate.
   - **rewrite-candidate:** stale workflow that may mislead agents and should be revised in the source skill.
   - **domain-note:** domain-specific guidance that needs another source of truth or verification step.
4. Update global `AGENTS.md` only for short, stable mappings that apply across many skills.
5. Keep long procedures, edge cases, and tool-specific migrations in the affected skill, not global `AGENTS.md`.

## Default Compatibility Map

| External wording | Codex interpretation |
| --- | --- |
| `TodoWrite`, `todos` | Use `update_plan` when current mode and tools allow it. In Plan Mode, keep checklist state in the conversation or proposed plan. |
| `Task tool`, `Agent tool`, `subagent_type`, `general-purpose`, `Claude subagent` | Use available Codex subagent or multi-agent tools only when exposed and explicitly approved by the user. |
| `AskUserQuestion` | Use `request_user_input` when available; otherwise ask one concise direct question. |
| `CLAUDE.md` | Prefer `AGENTS.md` for Codex project instructions. Read `CLAUDE.md` only for Claude-specific work or when no Codex instructions exist. |
| `superpowers:<skill>` | Use the matching installed skill name without the prefix, if available. |
| `docs/superpowers/...` | Legacy Superpowers path. Do not create it unless the project already uses it or the user asks. |
| `.claude`, `~/.claude`, `~/.Codex` | Prefer canonical Codex paths: `.codex`, `~/.agents/skills/`, and `~/.codex/skills/`. |
| Remotion design expectations | Treat Remotion skills as animation/runtime guidance; use `DESIGN.md`, `design-md`, and render or screenshot checks for visual quality. |

## AGENTS.md Update Rules

- Keep compatibility sections under roughly 12 bullets.
- Add a mapping only when it appears in multiple skills or has caused repeated failures.
- Do not use global `AGENTS.md` to preserve a whole external workflow.
- Never let compatibility mappings override system/developer instructions, current collaboration mode, project `AGENTS.md`, or actual tool availability.

## Common Mistakes

- **Mistake:** Creating `docs/superpowers/` because an imported skill says so.
  **Fix:** Use the project's existing docs path unless the project already uses Superpowers.
- **Mistake:** Treating Claude subagent schemas as Codex tool schemas.
  **Fix:** Use only the subagent tools currently exposed in the session, with explicit user approval.
- **Mistake:** Assuming Remotion best practices solve design taste.
  **Fix:** Pair Remotion implementation rules with design source-of-truth and visual verification.
