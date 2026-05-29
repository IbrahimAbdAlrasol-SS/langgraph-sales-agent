"""Assembles the final system prompt from independent sections."""

from __future__ import annotations

from src.config.tenant_config import TenantConfig
from src.prompts.sections import (
    channel as channel_section,
    identity,
    language,
    safety,
    tool_rules,
)


class PromptBuilder:
    """Builds a system prompt by composing ordered sections.

    Each section is independent — it can be tested, modified, or removed
    without touching any other part of the codebase.
    """

    def build(self, tc: TenantConfig, channel: str | None = None) -> str:
        sections = [
            identity.render(tc),
            safety.render(tc.agent.rules),
            tool_rules.render(tc.features),
            channel_section.render(channel),
            language.render(tc.language),
        ]
        return "\n\n".join(s for s in sections if s)
