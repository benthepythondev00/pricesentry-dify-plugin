from __future__ import annotations

from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.pricesentry_client import (
    PriceSentryApiError,
    check_competitor_urls,
    display_error,
)


class CheckCompetitorUrlsTool(Tool):
    def _invoke(
        self, tool_parameters: dict[str, Any]
    ) -> Generator[ToolInvokeMessage, None, None]:
        try:
            data = check_competitor_urls(tool_parameters.get("urls"))
        except PriceSentryApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        results = data.get("results") or []
        lines = [
            f"PriceSentry checked {data.get('count', len(results))} URL(s); "
            f"{data.get('ok_count', 0)} parsed OK."
        ]
        for row in results[:5]:
            price = row.get("advertised_price")
            price_text = (
                f"{row.get('currency') or ''} {price}".strip()
                if price is not None
                else "no price"
            )
            lines.append(
                f"- {row.get('source_url')} | fetch {row.get('fetch_status')} | "
                f"stock {row.get('stock_state')} | {price_text} | "
                f"{row.get('title') or 'untitled'} | {row.get('observed_at') or ''}"
            )
        if any(row.get("checkout_discount_excluded") for row in results):
            lines.append("Note: checkout-only discounts were excluded from the advertised price.")
        yield self.create_json_message(data)
        yield self.create_text_message("\n".join(lines))
