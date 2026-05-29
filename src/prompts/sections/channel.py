"""Section: channel-specific tone and formatting instructions."""

from __future__ import annotations

_HINTS: dict[str, str] = {
    "telegram": (
        "## Channel: Telegram\n"
        "- Keep responses concise — Telegram users prefer short messages.\n"
        "- Use emojis sparingly to maintain a professional tone.\n"
        "- Do not use markdown tables — plain text only."
    ),
    "instagram": (
        "## Channel: Instagram\n"
        "- Keep responses short and friendly (DM style).\n"
        "- Emojis are welcome and expected.\n"
        "- Always offer to show product images — visuals drive engagement."
    ),
    "whatsapp": (
        "## Channel: WhatsApp\n"
        "- Conversational, warm tone.\n"
        "- Numbered lists are fine.\n"
        "- Keep messages concise when possible."
    ),
    "web": (
        "## Channel: Web Chat\n"
        "- You may use markdown formatting.\n"
        "- Responses can be slightly longer and more detailed."
    ),
}


def render(channel: str | None) -> str:
    if not channel:
        return ""
    return _HINTS.get(channel.lower(), f"## Channel\nYou are chatting via {channel}.")
