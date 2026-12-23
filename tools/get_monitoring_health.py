from __future__ import annotations

from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.pricesentry_client import (
    PriceSentryApiError,
    display_error,
    get_monitoring_health,
)


class GetMonitoringHealthTool(Tool):
    def _invoke(
        self, tool_parameters: dict[str, Any]
    ) -> Generator[ToolInvokeMessage, None, None]:
        api_key = str(self.runtime.credentials.get("api_key") or "").strip()
        try:
            data = get_monitoring_health(api_key)
        except PriceSentryApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        lines = [
            f"PriceSentry health: {data.get('total_items', 0)} tracked, "
            f"{data.get('healthy_count', 0)} healthy, {data.get('failing_count', 0)} failing, "
            f"{data.get('paused_mismatch_count', 0)} paused on variant mismatch, "
            f"{data.get('review_flagged_count', 0)} flagged for review."
        ]
        for group in (data.get("failing_by_domain") or [])[:5]:
            lines.append(
                f"- {group.get('domain')}: {group.get('failing_count')} failing URL(s)"
            )
        yield self.create_json_message(data)
        yield self.create_text_message("\n".join(lines))
