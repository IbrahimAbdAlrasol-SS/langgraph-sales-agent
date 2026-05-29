"""Section: language enforcement rules."""

from __future__ import annotations


def render(language: str) -> str:
    return (
        f"## Language\n"
        f"Respond ONLY in: {language}.\n"
        f"Match the customer's language only if they explicitly write in a different one."
    )
