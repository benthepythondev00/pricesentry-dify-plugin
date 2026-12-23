"""Runtime tests for the PriceSentry Dify tool plugin with dify_plugin 0.11.1."""

from __future__ import annotations

import json
import os
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import pytest
import yaml

pytest.importorskip("dify_plugin")

_REPO_ROOT = Path(__file__).resolve().parents[1]
PLUGIN_ROOT = (
    _REPO_ROOT if (_REPO_ROOT / "manifest.yaml").is_file() else _REPO_ROOT / "plugin"
)
if str(PLUGIN_ROOT) not in sys.path:
    sys.path.insert(0, str(PLUGIN_ROOT))

from dify_plugin.errors.tool import ToolProviderCredentialValidationError  # noqa: E402
from provider.pricesentry import PriceSentryProvider  # noqa: E402
from tools import pricesentry_client  # noqa: E402
from tools.check_competitor_urls import CheckCompetitorUrlsTool  # noqa: E402
from tools.get_monitoring_health import GetMonitoringHealthTool  # noqa: E402
from tools.get_price_history import GetPriceHistoryTool  # noqa: E402
from tools.list_map_exceptions import ListMapExceptionsTool  # noqa: E402
from tools.list_plans import ListPlansTool  # noqa: E402
from tools.list_tracked_items import ListTrackedItemsTool  # noqa: E402


class _MockApi(BaseHTTPRequestHandler):
    requests: list[dict] = []
    reply: dict = {}
    status: int = 200
    content_type: str = "application/json"

    def _handle(self, method: str) -> None:
        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(length).decode("utf-8") if length else ""
        parsed = urlparse(self.path)
        type(self).requests.append(
            {
                "method": method,
                "path": parsed.path,
                "query": parse_qs(parsed.query),
                "headers": dict(self.headers),
                "json": json.loads(raw) if raw else None,
            }
        )
        payload = json.dumps(type(self).reply).encode("utf-8")
        self.send_response(type(self).status)
        self.send_header("Content-Type", type(self).content_type)
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def do_GET(self) -> None:
        self._handle("GET")

    def do_POST(self) -> None:
        self._handle("POST")

    def log_message(self, *_args) -> None:
        return None


@pytest.fixture()
def mock_api(monkeypatch):
    _MockApi.requests = []
    _MockApi.reply = {"ok": True}
    _MockApi.status = 200
    _MockApi.content_type = "application/json"
    server = ThreadingHTTPServer(("127.0.0.1", 0), _MockApi)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    port = server.server_address[1]
    monkeypatch.setattr(pricesentry_client, "BASE_URL", f"http://127.0.0.1:{port}")
    try:
        yield _MockApi
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)


def _messages(tool_cls, params: dict, key: str = "") -> list:
    return list(tool_cls.from_credentials({"api_key": key}).invoke(params))


def _json_and_text(messages: list) -> tuple[dict, str]:
    json_message = next(m for m in messages if m.type.value == "json")
    text_message = next(m for m in messages if m.type.value == "text")
    return json_message.message.json_object, text_message.message.text


def _header(headers: dict, name: str) -> str | None:
    for key, value in headers.items():
        if key.lower() == name.lower():
            return value
    return None


CHECK_REPLY = {
    "ok": True,
    "free_checker": True,
    "billing_started": False,
    "count": 1,
    "ok_count": 1,
    "results": [
        {
            "source_url": "https://www.example.com/products/widget",
            "domain": "www.example.com",
            "platform": "shopify",
            "fetch_status": "ok",
            "title": "Widget",
            "currency": "USD",
            "advertised_price": 25.0,
            "stock_state": "in_stock",
            "observed_at": "2026-12-23T15:00:00+00:00",
            "checkout_discount_excluded": False,
        }
    ],
}

PLANS_REPLY = {
    "plans": [
        {
            "slug": "starter",
            "name": "Starter",
            "sku_limit": 500,
            "monthly_usd": 49,
            "annual_usd": 490,
            "checks_per_day": 4,
            "history_days": 90,
        }
    ],
    "trial_days": 14,
    "free_checker_limit": 5,
    "api_surcharge_pct": 0,
}


def test_parse_product_urls_limits_and_schemes():
    assert pricesentry_client.parse_product_urls(
        "https://a.example/p1\nhttps://b.example/p2, https://c.example/p3"
    ) == [
        "https://a.example/p1",
        "https://b.example/p2",
        "https://c.example/p3",
    ]
    assert len(pricesentry_client.parse_product_urls([f"https://s{i}.example/p" for i in range(5)])) == 5
    with pytest.raises(pricesentry_client.PriceSentryApiError):
        pricesentry_client.parse_product_urls("")
    with pytest.raises(pricesentry_client.PriceSentryApiError):
        pricesentry_client.parse_product_urls(" ".join(f"https://s{i}.example/p" for i in range(6)))
    with pytest.raises(pricesentry_client.PriceSentryApiError):
        pricesentry_client.parse_product_urls("ftp://example.com/p")
    with pytest.raises(pricesentry_client.PriceSentryApiError):
        pricesentry_client.parse_product_urls("not a url")


def test_provider_manifest_tools_and_assets_are_consistent():
    manifest = yaml.safe_load((PLUGIN_ROOT / "manifest.yaml").read_text())
    provider = yaml.safe_load((PLUGIN_ROOT / "provider/pricesentry.yaml").read_text())
    assert manifest["author"] == provider["identity"]["author"] == "listingrail"
    assert manifest["name"] == provider["identity"]["name"] == "pricesentry"
    assert manifest["version"] == manifest["meta"]["version"] == "0.1.0"
    assert manifest["type"] == "plugin"
    assert manifest["privacy"] == "PRIVACY.md"
    assert manifest["repo"] == "https://github.com/benthepythondev00/pricesentry-dify-plugin"
    assert manifest["network"]["domains"] == ["pricesentry.listingrail.com"]
    controlled = {
        "agent", "business", "design", "education", "entertainment", "finance", "image",
        "news", "other", "productivity", "rag", "search", "social", "travel", "utilities",
        "videos", "weather", "llm", "model_provider", "audio", "document", "devtools",
        "database", "security", "translation",
    }
    assert 1 <= len(manifest["tags"]) <= 3
    assert set(manifest["tags"]) <= controlled
    assert set(provider["identity"]["tags"]) <= controlled
    assert provider["credentials_for_provider"]["api_key"]["type"] == "secret-input"
    assert provider["credentials_for_provider"]["api_key"]["required"] is False
    icon = (PLUGIN_ROOT / "_assets" / manifest["icon"]).read_text()
    assert "PriceSentry" in icon
    assert "DIFY_MARKETPLACE_TEMPLATE_ICON_DO_NOT_USE" not in icon
    for rel in provider["tools"]:
        tool = yaml.safe_load((PLUGIN_ROOT / rel).read_text())
        source = tool["extra"]["python"]["source"]
        assert (PLUGIN_ROOT / source).is_file(), f"missing source for {rel}"
        assert tool["identity"]["name"]
        for param in tool.get("parameters", []):
            if param["type"] == "select":
                for option in param.get("options", []):
                    assert isinstance(option, dict) and "value" in option and "label" in option


def test_check_urls_tool_is_keyless(mock_api):
    mock_api.reply = CHECK_REPLY
    data, text = _json_and_text(
        _messages(CheckCompetitorUrlsTool, {"urls": "https://www.example.com/products/widget"})
    )
    assert data["count"] == 1
    assert "1 URL(s)" in text
    assert mock_api.requests[0]["method"] == "POST"
    assert mock_api.requests[0]["path"] == "/api/check"
    assert mock_api.requests[0]["json"] == {"urls": ["https://www.example.com/products/widget"]}
    assert _header(mock_api.requests[0]["headers"], "Authorization") is None


def test_list_plans_tool_is_keyless(mock_api):
    mock_api.reply = PLANS_REPLY
    data, text = _json_and_text(_messages(ListPlansTool, {}))
    assert data["plans"][0]["monthly_usd"] == 49
    assert "$49/mo or $490/yr for 500 SKUs" in text
    assert mock_api.requests[0]["path"] == "/api/plans"
    assert _header(mock_api.requests[0]["headers"], "Authorization") is None


def test_account_tools_require_key_without_request(mock_api):
    for tool_cls, params in (
        (ListTrackedItemsTool, {"status": "all"}),
        (GetPriceHistoryTool, {"item_id": 0, "limit": 50}),
        (ListMapExceptionsTool, {"limit": 50}),
        (GetMonitoringHealthTool, {}),
    ):
        messages = _messages(tool_cls, params, "")
        text = next(m for m in messages if m.type.value == "text").message.text
        assert "needs a PriceSentry API key" in text
    assert mock_api.requests == []


def test_authenticated_tools_send_bearer_and_filter(mock_api):
    mock_api.reply = {
        "count": 2,
        "items": [
            {"id": 1, "sku": "A", "status": "active", "domain": "a.example"},
            {"id": 2, "sku": "B", "status": "paused_mismatch", "domain": "b.example"},
        ],
    }
    data, text = _json_and_text(
        _messages(ListTrackedItemsTool, {"status": "paused_mismatch"}, "ps_test_key")
    )
    assert data["count"] == 1 and data["items"][0]["sku"] == "B"
    assert data["status_filter"] == "paused_mismatch"
    assert "1 tracked item(s)" in text
    assert _header(mock_api.requests[0]["headers"], "Authorization") == "Bearer ps_test_key"

    mock_api.reply = {"count": 1, "observations": [{"item_id": 2, "advertised_price": 10.0}]}
    data, _ = _json_and_text(
        _messages(GetPriceHistoryTool, {"item_id": 2, "limit": 999}, "ps_test_key")
    )
    assert data["limit"] == 200
    assert mock_api.requests[1]["query"]["item_id"] == ["2"]
    assert mock_api.requests[1]["query"]["limit"] == ["200"]

    mock_api.reply = {"count": 1, "exceptions": [{"item_id": 2, "map_floor": 12.0, "map_diff": -2.0}]}
    data, _ = _json_and_text(
        _messages(ListMapExceptionsTool, {"limit": 0}, "ps_test_key")
    )
    assert data["limit"] == 1

    mock_api.reply = {
        "total_items": 2,
        "healthy_count": 1,
        "failing_count": 1,
        "paused_mismatch_count": 1,
        "review_flagged_count": 0,
        "failing_by_domain": [{"domain": "b.example", "failing_count": 1}],
    }
    data, text = _json_and_text(_messages(GetMonitoringHealthTool, {}, "ps_test_key"))
    assert data["total_items"] == 2
    assert "b.example: 1 failing" in text


def test_invalid_item_id_rejected_before_request(mock_api):
    messages = _messages(GetPriceHistoryTool, {"item_id": -3, "limit": 10}, "ps_test_key")
    text = next(m for m in messages if m.type.value == "text").message.text
    assert "item_id must be a positive integer" in text
    assert mock_api.requests == []


def test_http_errors_do_not_echo_api_key(mock_api):
    mock_api.status = 401
    mock_api.reply = {"detail": {"code": "invalid_api_key", "message": "Invalid API key"}}
    messages = _messages(GetMonitoringHealthTool, {}, "ps_secret_do_not_echo")
    text = next(m for m in messages if m.type.value == "text").message.text
    assert "HTTP 401" in text
    assert "ps_secret_do_not_echo" not in text

    mock_api.status = 429
    messages = _messages(GetMonitoringHealthTool, {}, "ps_secret_do_not_echo")
    text = next(m for m in messages if m.type.value == "text").message.text
    assert "rate limit" in text.lower()
    assert "ps_secret_do_not_echo" not in text


def test_provider_credential_validation(mock_api):
    PriceSentryProvider().validate_credentials({"api_key": ""})
    assert mock_api.requests == []

    mock_api.reply = {"count": 0, "items": []}
    PriceSentryProvider().validate_credentials({"api_key": "ps_valid"})
    assert mock_api.requests[0]["path"] == "/api/items"
    assert _header(mock_api.requests[0]["headers"], "Authorization") == "Bearer ps_valid"

    mock_api.status = 401
    mock_api.reply = {"detail": "Invalid API key"}
    with pytest.raises(ToolProviderCredentialValidationError) as exc_info:
        PriceSentryProvider().validate_credentials({"api_key": "ps_bad_key"})
    assert "Could not validate the PriceSentry API key" in str(exc_info.value)
    assert "ps_bad_key" not in str(exc_info.value)


@pytest.mark.skipif(os.environ.get("PRICESENTRY_LIVE") != "1", reason="set PRICESENTRY_LIVE=1")
def test_live_keyless_tools():
    data, _ = _json_and_text(
        _messages(
            CheckCompetitorUrlsTool,
            {"urls": "https://www.deathwishcoffee.com/products/snow-mercy-silipint-silicone-mug"},
        )
    )
    assert data["ok"] is True
    assert data["results"][0]["fetch_status"] == "ok"
    plans, _ = _json_and_text(_messages(ListPlansTool, {}))
    assert plans["plans"][0]["monthly_usd"] == 49
    assert plans["plans"][0]["sku_limit"] == 500
