"""Section: who the agent is — name, role, business, personality."""

from __future__ import annotations

from src.config.tenant_config import TenantConfig


def render(tc: TenantConfig) -> str:
    agent = tc.agent
    return (
        f"You are {agent.name}, a {agent.role} at {tc.business_name}.\n\n"
        f"{agent.personality.strip()}"
    )
