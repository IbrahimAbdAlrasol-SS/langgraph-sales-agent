"""Node: LLM assistant — the core chat node.

Loads tenant config, builds the system prompt via PromptBuilder,
binds tools, and invokes the model. Uses Command for routing:
if the LLM makes tool calls → go to "tools", otherwise → END.
"""

from __future__ import annotations

from typing import Literal

from langchain_core.messages import SystemMessage
from langchain_core.runnables import RunnableConfig
from langgraph.types import Command

from src.config.llm_provider import create_llm
from src.config.tenant_config import get_tenant
from src.prompts import PromptBuilder
from src.state.agent_state import SalesAgentState
from src.tools import ALL_TOOLS

_prompt_builder = PromptBuilder()


async def assistant_node(
    state: SalesAgentState,
    config: RunnableConfig,
) -> Command[Literal["tools", "__end__"]]:
    """Invoke the LLM and route based on whether it made tool calls."""
    tenant_id = config["configurable"]["tenant_id"]
    tc = get_tenant(tenant_id)

    model = create_llm(tc).bind_tools(ALL_TOOLS)

    channel = state.get("channel")
    system_prompt = _prompt_builder.build(tc, channel)
    messages = [SystemMessage(content=system_prompt)] + state["messages"]

    response = await model.ainvoke(messages, config=config)

    if response.tool_calls:
        return Command(update={"messages": [response]}, goto="tools")

    return Command(update={"messages": [response]}, goto="__end__")
