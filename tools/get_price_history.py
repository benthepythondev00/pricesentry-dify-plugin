from __future__ import annotations

from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.pricesentry_client import (
    PriceSentryApiError,
    display_error,
    get_price_history,
)


class GetPriceHistoryTool(Tool):
    def _invoke(
        self, tool_parameters: dict[str, Any]
    ) -> Generator[ToolInvokeMessage, None, None]:
        api_key = str(self.runtime.credentials.get("api_key") or "").strip()
        try:
            data = get_price_history(
                api_key,
                tool_parameters.get("item_id"),
                tool_parameters.get("limit"),
            )
        except PriceSentryApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        rows = data.get("observations") or []
        scope = (
            f"item #{data.get('item_id')}"
            if data.get("item_id") is not None
            else "all tracked items"
        )
        lines = [f"PriceSentry: {data.get('count', len(rows))} observation(s) for {scope}."]
        for row in rows[:10]:
            price = row.get("advertised_price")
            price_text = (
                f"{row.get('currency') or ''} {price}".strip()
                if price is not None
                else "no price"
            )
            lines.append(
                f"- item #{row.get('item_id')} | {row.get('observed_at')} | {price_text} | "
                f"stock {row.get('stock_state')} | fetch {row.get('fetch_status')} | "
                f"MAP violation {bool(row.get('is_map_violation'))}"
            )
        yield self.create_json_message(data)
        yield self.create_text_message("\n".join(lines))
