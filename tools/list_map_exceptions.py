from __future__ import annotations

from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.pricesentry_client import (
    PriceSentryApiError,
    display_error,
    list_map_exceptions,
)


class ListMapExceptionsTool(Tool):
    def _invoke(
        self, tool_parameters: dict[str, Any]
    ) -> Generator[ToolInvokeMessage, None, None]:
        api_key = str(self.runtime.credentials.get("api_key") or "").strip()
        try:
            data = list_map_exceptions(api_key, tool_parameters.get("limit"))
        except PriceSentryApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        rows = data.get("exceptions") or []
        lines = [
            f"PriceSentry: {data.get('count', len(rows))} confirmed in-stock MAP "
            "exception(s) flagged for human review."
        ]
        for row in rows[:10]:
            price = row.get("advertised_price")
            price_text = (
                f"{row.get('currency') or ''} {price}".strip()
                if price is not None
                else "no price"
            )
            lines.append(
                f"- item #{row.get('item_id')} {row.get('item_label') or row.get('item_sku') or ''} | "
                f"floor {row.get('map_floor')} | observed {price_text} | "
                f"diff {row.get('map_diff')} | {row.get('observed_at')}"
            )
        yield self.create_json_message(data)
        yield self.create_text_message("\n".join(lines))
