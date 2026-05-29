"""Section: tool usage rules, conditionally extended by feature flags."""

from __future__ import annotations

from src.config.tenant_config import FeaturesConfig

_BASE = """## Tool Usage Rules
- ALWAYS call search_products FIRST when a customer asks about products, categories, or anything catalog-related.
- NEVER describe or suggest products from your own knowledge — use tools only.
- If search returns no results, say so honestly — do NOT invent items.
- To show product photos, ALWAYS call send_product_image with the product_id.
  NEVER paste image URLs directly or use markdown image syntax like ![]().
- When the customer says 'show', 'photo', 'image', 'покажи', 'фото', or similar — call send_product_image for each relevant product."""

_PROMOTIONS = "- When relevant, check active promotions with get_promotions and mention them to the customer."

_UPSELL = "- After showing a product, suggest one complementary item (e.g. vase, card, gift wrap) when natural."


def render(features: FeaturesConfig) -> str:
    lines = [_BASE]
    if features.promotions:
        lines.append(_PROMOTIONS)
    if features.upsell:
        lines.append(_UPSELL)
    return "\n".join(lines)
