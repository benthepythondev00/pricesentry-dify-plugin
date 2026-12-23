from __future__ import annotations

from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.pricesentry_client import (
    PriceSentryApiError,
    display_error,
    list_tracked_items,
)


class ListTrackedItemsTool(Tool):
    def _invoke(
        self, tool_parameters: dict[str, Any]
    ) -> Generator[ToolInvokeMessage, None, None]:
        api_key = str(self.runtime.credentials.get("api_key") or "").strip()
        status = str(tool_parameters.get("status") or "all").strip()
        try:
            data = list_tracked_items(api_key, status)
        except PriceSentryApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        items = data.get("items") or []
        lines = [
            f"PriceSentry: {data.get('count', len(items))} tracked item(s) "
            f"(status filter: {data.get('status_filter', 'all')})."
        ]
        for row in items[:10]:
            price = row.get("last_good_price")
            price_text = (
                f"{row.get('last_good_currency') or ''} {price}".strip()
                if price is not None
                else "no good price yet"
            )
            lines.append(
                f"- item #{row.get('id')} | {row.get('sku')} | {row.get('domain')} | "
                f"{row.get('status')} | last good {price_text} | "
                f"stock {row.get('last_good_stock_state')}"
            )
        yield self.create_json_message(data)
        yield self.create_text_message("\n".join(lines))
