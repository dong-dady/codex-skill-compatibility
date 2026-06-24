#!/usr/bin/env python3
"""Scan installed skills for non-Codex compatibility terms."""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass, asdict
from pathlib import Path


HOME = Path.home()
DEFAULT_ROOTS = [
    HOME / ".agents" / "skills",
    HOME / ".codex" / "skills",
]
SELF_DIR = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class CompatTerm:
    term: str
    category: str
    codex_interpretation: str


TERMS = [
    CompatTerm("TodoWrite", "global-mapping", "Use update_plan when mode/tools allow it."),
    CompatTerm("Task tool", "global-mapping", "Use available Codex subagent tools only with explicit approval."),
    CompatTerm("Agent tool", "global-mapping", "Use available Codex subagent tools only with explicit approval."),
    CompatTerm("subagent_type", "global-mapping", "Treat as a Claude subagent hint, not a Codex schema."),
    CompatTerm("Claude subagent", "global-mapping", "Use Codex subagent equivalent only when available and approved."),
    CompatTerm("AskUserQuestion", "global-mapping", "Use request_user_input when available, otherwise ask directly."),
    CompatTerm("CLAUDE.md", "global-mapping", "Prefer AGENTS.md for Codex instructions."),
    CompatTerm("superpowers:", "global-mapping", "Map to the matching installed skill name without the prefix."),
    CompatTerm("docs/superpowers", "global-mapping", "Legacy docs path; do not create unless project uses it."),
    CompatTerm(".claude", "global-mapping", "Legacy Claude path; prefer .codex or existing project paths."),
    CompatTerm("~/.claude", "global-mapping", "Legacy Claude path; prefer ~/.agents/skills."),
    CompatTerm("~/.Codex", "global-mapping", "Use canonical lowercase ~/.codex paths."),
    CompatTerm("gstack", "rewrite-candidate", "Large gstack workflows may need Codex-native rewrite."),
    CompatTerm("GBrain", "rewrite-candidate", "Gstack-specific service; verify availability before use."),
    CompatTerm("Remotion", "domain-note", "Animation guidance only; visual quality still needs design/render checks."),
]


def iter_skill_files(roots: list[Path]):
    for root in roots:
        if not root.exists():
            continue
        for path in root.rglob("SKILL.md"):
            if "skills.disabled" in path.parts:
                continue
            try:
                path.resolve().relative_to(SELF_DIR)
                continue
            except ValueError:
                pass
            yield path


def scan(roots: list[Path]):
    results = []
    for term in TERMS:
        files = []
        for path in iter_skill_files(roots):
            text = path.read_text(errors="ignore")
            count = text.count(term.term)
            if count:
                files.append({"path": str(path), "count": count})
        if files:
            item = asdict(term)
            item["total_count"] = sum(file["count"] for file in files)
            item["files"] = files
            results.append(item)
    return results


def print_markdown(results) -> None:
    print("| Term | Category | Count | Files | Codex interpretation |")
    print("| --- | --- | ---: | --- | --- |")
    for item in results:
        files = ", ".join(Path(file["path"]).parent.name for file in item["files"][:6])
        if len(item["files"]) > 6:
            files += f", +{len(item['files']) - 6} more"
        print(
            f"| `{item['term']}` | {item['category']} | {item['total_count']} | "
            f"{files} | {item['codex_interpretation']} |"
        )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", action="append", type=Path, help="Skill root to scan. Can repeat.")
    parser.add_argument("--json", action="store_true", help="Emit JSON instead of Markdown.")
    args = parser.parse_args()

    roots = args.root or DEFAULT_ROOTS
    results = scan(roots)
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        print_markdown(results)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
