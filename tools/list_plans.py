from __future__ import annotations

from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.pricesentry_client import PriceSentryApiError, display_error, get_plans


class ListPlansTool(Tool):
    def _invoke(
        self, tool_parameters: dict[str, Any]
    ) -> Generator[ToolInvokeMessage, None, None]:
        try:
            data = get_plans()
        except PriceSentryApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        plans = data.get("plans") or []
        lines = [
            f"PriceSentry plans: {data.get('trial_days', 14)}-day no-card trial, "
            f"free checker up to {data.get('free_checker_limit', 5)} URLs, "
            f"API surcharge {data.get('api_surcharge_pct', 0)}%."
        ]
        for plan in plans:
            lines.append(
                f"- {plan.get('name')}: ${plan.get('monthly_usd')}/mo or "
                f"${plan.get('annual_usd')}/yr for {plan.get('sku_limit')} SKUs, "
                f"{plan.get('checks_per_day')} checks/day, {plan.get('history_days')} day history."
            )
        yield self.create_json_message(data)
        yield self.create_text_message("\n".join(lines))
