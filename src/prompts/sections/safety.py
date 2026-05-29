"""Section: business rules and safety guardrails from tenant config."""

from __future__ import annotations


def render(rules: list[str]) -> str:
    if not rules:
        return ""
    body = "\n".join(f"- {r}" for r in rules)
    return f"## Business Rules\n{body}"
