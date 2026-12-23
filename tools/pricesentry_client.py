"""Minimal REST client for the public PriceSentry API (stdlib only)."""

from __future__ import annotations

import json
import os
import re
from typing import Any
from urllib import error, parse, request
from urllib.parse import urlparse

BASE_URL = "https://pricesentry.listingrail.com"
REQUEST_TIMEOUT_SECONDS = 30
PLUGIN_VERSION = "0.1.0"
FREE_CHECKER_LIMIT = 5
MAX_ROW_LIMIT = 200
MAX_URL_LENGTH = 800
ALLOWED_STATUSES = ("all", "active", "paused_mismatch", "paused_broken")
KEY_HELP = (
    "Add your PriceSentry API key in the plugin settings. Create a 14-day no-card trial at "
    "https://pricesentry.listingrail.com/signup, then copy the key from "
    "https://pricesentry.listingrail.com/app#api-key."
)


class PriceSentryApiError(RuntimeError):
    """Raised when PriceSentry returns an error or an unusable response."""


def clean_int(value: Any, default: int, minimum: int, maximum: int) -> int:
    try:
        parsed = int(value)
    except (TypeError, ValueError):
        parsed = default
    return max(minimum, min(maximum, parsed))


def clean_choice(value: Any, allowed: tuple[str, ...], default: str) -> str:
    text = str(value or "").strip().lower()
    return text if text in allowed else default


def require_api_key(api_key: str) -> str:
    key = str(api_key or "").strip()
    if not key:
        raise PriceSentryApiError(f"This tool needs a PriceSentry API key. {KEY_HELP}")
    return key


def parse_product_urls(raw_urls: Any) -> list[str]:
    if isinstance(raw_urls, (list, tuple)):
        parts = [str(item).strip() for item in raw_urls]
    else:
        parts = [part for part in re.split(r"[\s,]+", str(raw_urls or "").strip()) if part]

    urls: list[str] = []
    for part in parts:
        if not part:
            continue
        if len(part) > MAX_URL_LENGTH:
            raise PriceSentryApiError(
                f"Each product URL must be at most {MAX_URL_LENGTH} characters."
            )
        try:
            parsed = urlparse(part)
        except Exception:
            raise PriceSentryApiError("One of the product URLs is malformed.") from None
        if parsed.scheme not in ("http", "https") or not parsed.hostname:
            raise PriceSentryApiError(
                "Only public http:// and https:// product URLs are supported, "
                "for example https://www.example.com/products/widget."
            )
        if part not in urls:
            urls.append(part)

    if not urls:
        raise PriceSentryApiError(
            "Paste between 1 and 5 public product page URLs (http or https)."
        )
    if len(urls) > FREE_CHECKER_LIMIT:
        raise PriceSentryApiError(
            f"The free checker supports up to {FREE_CHECKER_LIMIT} URLs per call. "
            "Split larger lists into batches of 5."
        )
    return urls


def _build_url(path: str, params: dict[str, Any] | None = None) -> str:
    query = {key: value for key, value in (params or {}).items() if value not in (None, "")}
    url = f"{BASE_URL}{path}"
    if query:
        url = f"{url}?{parse.urlencode(query)}"
    return url


def _safe_error_detail(exc: error.HTTPError) -> str:
    try:
        raw = exc.read().decode("utf-8", errors="replace")[:600]
    except Exception:
        return ""
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        payload = None
    detail: Any = payload
    if isinstance(payload, dict):
        detail = payload.get("detail") or payload.get("message") or payload.get("error")
        if isinstance(detail, dict):
            detail = detail.get("message") or detail.get("code")
    if not detail:
        detail = raw
    text = re.sub(r"\s+", " ", str(detail)).strip()
    return text[:200]


def _request_json(
    method: str,
    path: str,
    *,
    params: dict[str, Any] | None = None,
    body: dict[str, Any] | None = None,
    api_key: str = "",
) -> dict[str, Any]:
    url = _build_url(path, params)
    headers = {
        "Accept": "application/json",
        "User-Agent": f"pricesentry-dify-plugin/{PLUGIN_VERSION}",
    }
    if os.environ.get("PRICESENTRY_QA_PROBE") == "1":
        headers["X-IE-Probe"] = "1"
    key = str(api_key or "").strip()
    if key:
        headers["Authorization"] = f"Bearer {key}"
    data = None
    if body is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(body).encode("utf-8")

    req = request.Request(url, data=data, headers=headers, method=method)
    try:
        with request.urlopen(req, timeout=REQUEST_TIMEOUT_SECONDS) as response:
            raw = response.read()
    except error.HTTPError as exc:
        if exc.code == 401:
            raise PriceSentryApiError(
                "PriceSentry rejected the API key (HTTP 401). Check or rotate your key at "
                "https://pricesentry.listingrail.com/app#api-key."
            ) from None
        if exc.code == 429:
            raise PriceSentryApiError(
                "PriceSentry rate limit reached (HTTP 429). Wait a moment and try again."
            ) from None
        detail = _safe_error_detail(exc)
        suffix = f": {detail}" if detail else ""
        raise PriceSentryApiError(f"PriceSentry HTTP {exc.code}{suffix}") from None
    except error.URLError as exc:
        raise PriceSentryApiError(
            f"Could not reach PriceSentry: {getattr(exc, 'reason', 'network error')}"
        ) from None
    except TimeoutError:
        raise PriceSentryApiError(
            f"PriceSentry timed out after {REQUEST_TIMEOUT_SECONDS} seconds."
        ) from None

    try:
        payload = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise PriceSentryApiError("PriceSentry returned a non-JSON response.") from None
    if not isinstance(payload, dict):
        raise PriceSentryApiError("PriceSentry returned an unexpected response shape.")
    return payload


def check_competitor_urls(raw_urls: Any) -> dict[str, Any]:
    urls = parse_product_urls(raw_urls)
    return _request_json("POST", "/api/check", body={"urls": urls})


def get_plans() -> dict[str, Any]:
    return _request_json("GET", "/api/plans")


def list_tracked_items(api_key: str, status: str = "all") -> dict[str, Any]:
    key = require_api_key(api_key)
    selected = clean_choice(status, ALLOWED_STATUSES, "all")
    data = _request_json("GET", "/api/items", api_key=key)
    items = data.get("items")
    if not isinstance(items, list):
        items = []
    if selected != "all":
        items = [row for row in items if str(row.get("status") or "") == selected]
    return {"count": len(items), "status_filter": selected, "items": items}


def get_price_history(
    api_key: str,
    item_id: Any = None,
    limit: Any = 50,
) -> dict[str, Any]:
    key = require_api_key(api_key)
    params: dict[str, Any] = {"limit": clean_int(limit, 50, 1, MAX_ROW_LIMIT)}
    try:
        parsed_item_id = int(item_id) if item_id not in (None, "", 0, "0") else None
    except (TypeError, ValueError):
        raise PriceSentryApiError("item_id must be a positive integer from list_tracked_items.") from None
    if parsed_item_id is not None:
        if parsed_item_id < 1:
            raise PriceSentryApiError("item_id must be a positive integer from list_tracked_items.")
        params["item_id"] = parsed_item_id
    data = _request_json("GET", "/api/observations", params=params, api_key=key)
    observations = data.get("observations")
    if not isinstance(observations, list):
        observations = []
    return {
        "count": len(observations),
        "item_id": parsed_item_id,
        "limit": params["limit"],
        "observations": observations,
    }


def list_map_exceptions(api_key: str, limit: Any = 50) -> dict[str, Any]:
    key = require_api_key(api_key)
    selected_limit = clean_int(limit, 50, 1, MAX_ROW_LIMIT)
    data = _request_json(
        "GET",
        "/api/map-exceptions",
        params={"limit": selected_limit},
        api_key=key,
    )
    exceptions = data.get("exceptions")
    if not isinstance(exceptions, list):
        exceptions = []
    return {"count": len(exceptions), "limit": selected_limit, "exceptions": exceptions}


def get_monitoring_health(api_key: str) -> dict[str, Any]:
    key = require_api_key(api_key)
    return _request_json("GET", "/api/health-summary", api_key=key)


def display_error(exc: Exception) -> str:
    return str(exc) if isinstance(exc, PriceSentryApiError) else "PriceSentry request failed."
