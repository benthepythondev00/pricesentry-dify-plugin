from __future__ import annotations

from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from tools.pricesentry_client import PriceSentryApiError, display_error, list_tracked_items


class PriceSentryProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        api_key = str(credentials.get("api_key") or "").strip()
        if not api_key:
            return None
        try:
            list_tracked_items(api_key)
        except PriceSentryApiError as exc:
            raise ToolProviderCredentialValidationError(
                "Could not validate the PriceSentry API key: "
                f"{display_error(exc)} Leave the field blank for the keyless checker and plans tools."
            ) from None
