# PriceSentry for Dify

PriceSentry gives Dify agents, Chatflows and Workflows read-only competitor price, stock-out and MAP price-floor data for ecommerce catalog teams. The plugin calls the fixed HTTPS API at `https://pricesentry.listingrail.com` and exposes six tools: two keyless tools for checking up to 5 competitor product URLs and reading current plans, and four account tools that use an optional PriceSentry API key to read tracked SKUs, price history, MAP exceptions and monitoring health.

The plugin is for ecommerce operators, catalog managers, pricing analysts and agencies who want competitor price and stock signals inside Dify without building a scraper or repricing engine.

## Setup

1. Install **PriceSentry** from the Dify Marketplace.
2. Add any of the six tools to an Agent, Chatflow or Workflow.
3. Leave the API key field blank to use `check_competitor_urls` and `list_plans`, or paste an optional PriceSentry API key from `https://pricesentry.listingrail.com/app#api-key` to use `list_tracked_items`, `get_price_history`, `list_map_exceptions` and `get_monitoring_health`.

## Credentials

- **API key:** optional. The keyless tools work with no account and no key.
- `check_competitor_urls` checks 1 to 5 public product URLs per call and returns the advertised price, currency, stock state, matched variant, fetch status and timestamp. Checkout-only discounts are excluded and flagged.
- `list_plans` returns the current PriceSentry plans, SKU limits, monthly and annual prices, trial length, free checker limit and API surcharge.
- An API key unlocks the four read-only account tools. Create a 14-day no-card trial at `https://pricesentry.listingrail.com/signup`, then copy the key from `https://pricesentry.listingrail.com/app#api-key`.
- The key is sent only in the `Authorization: Bearer` header to `pricesentry.listingrail.com`. The plugin does not log, store or return it.
- Paid plans: Starter $49/mo or $490/yr (500 SKUs, 90-day history), Growth $129/mo or $1,290/yr (2,500 SKUs, 365-day history), and Scale $249/mo or $2,490/yr (10,000 SKUs, 730-day history). Annual prepay is 10 months for 12 months. Every paid plan includes 4 checks per day, REST and MCP API access at $0 surcharge, email, Slack and HMAC-signed webhook alerts, and MAP exception flags for human review.

## Connection requirements

Outbound HTTPS access to `pricesentry.listingrail.com` on port 443 is required. No other host is contacted by the plugin. Requests time out after 30 seconds, use only the Python standard library, and send JSON to the fixed API paths listed below. The package declares only `pricesentry.listingrail.com` under `network.domains`. Prompts, conversation history and Dify workspace data stay in Dify; only the tool parameters you pass are sent to PriceSentry.

## Tools

| Tool | API key | What it does |
| --- | --- | --- |
| `check_competitor_urls` | No | Check 1 to 5 public competitor product URLs now. Returns advertised price, currency, stock state (`in_stock`, `sold_out` or `unknown`), matched variant, fetch status, timestamp and checkout discount flag. |
| `list_plans` | No | Return the canonical PriceSentry plans, SKU limits, monthly and annual prices, trial days, free checker limit and API surcharge. |
| `list_tracked_items` | Yes | List tracked competitor SKUs with last good price, last good stock state, status and health fields. Optionally filter by `status` (`all`, `active`, `paused_mismatch` or `paused_broken`). |
| `get_price_history` | Yes | Return historical price, stock-state and MAP observations for one tracked item or all recent observations, up to 200 rows per call. |
| `list_map_exceptions` | Yes | Return confirmed in-stock MAP price-floor exceptions flagged for human review, up to 200 rows per call. PriceSentry never auto-reprices. |
| `get_monitoring_health` | Yes | Return counts of healthy, failing, paused and review-flagged items, failing URLs grouped by domain with last good observations kept separate, and recent monitoring runs. |

## Usage examples

- "Check these 3 competitor product URLs and tell me the current price and stock state."
- "What does PriceSentry cost for 500 SKUs and is the API included?"
- "List my tracked competitor SKUs that paused on a variant mismatch."
- "Show the last 30 price observations for tracked item 12."
- "Which products are below my MAP floor right now?"
- "Summarize monitoring health and which domains are failing."

### In a workflow

1. Use `check_competitor_urls` with up to 5 public product URLs for an immediate price and stock read, or use `list_tracked_items` to find tracked item IDs.
2. Pass a tracked `item_id` from `list_tracked_items` to `get_price_history` to inspect price and stock changes.
3. Use `list_map_exceptions` for below-floor alerts that need human review.
4. Use `get_monitoring_health` to report failing or paused URLs before relying on the data.
5. Pass the JSON output into an LLM, Slack, email or spreadsheet node. Each tool returns a JSON message with the full API payload and a short text summary.

## Data sources and fields

- PriceSentry fetches public competitor product pages (Shopify product JSON first, HTML fallback) and stores normalized observations. The free checker returns `source_url`, `domain`, `platform`, `fetch_status`, `title`, `matched_variant_title`, `currency`, `advertised_price`, `stock_state`, `checkout_discount_excluded`, `observed_at`, `verified_at`, `http_status` and `raw_error`.
- Tracked items include `id`, `sku`, `label`, `source_url`, `domain`, `status`, `last_good_price`, `last_good_currency`, `last_good_stock_state`, `last_fetch_status`, `last_review_flag`, `last_error`, `consecutive_failures`, `last_checked_at` and optional MAP floor fields.
- Observations include `item_id`, `observed_at`, `currency`, `advertised_price`, `stock_state`, `fetch_status`, `review_flag`, `map_floor`, `map_diff`, `is_map_violation`, `is_price_change`, `is_stock_change` and `raw_error`.
- MAP exceptions join the observation with `item_label` and `item_sku`. Health data includes `total_items`, `healthy_count`, `failing_count`, `paused_mismatch_count`, `review_flagged_count`, `failing_by_domain` and `recent_runs`.
- The REST contract is published at `https://pricesentry.listingrail.com/openapi.json`, and the MCP endpoint at `https://pricesentry.listingrail.com/mcp` exposes the same monitoring capabilities.

## Pricing

The Dify plugin is free. Use `list_plans` for live prices and limits:

- Free checker: up to 5 public product URLs per check, no account or card.
- Starter: $49/mo or $490/yr for 500 billable SKUs.
- Growth: $129/mo or $1,290/yr for 2,500 billable SKUs.
- Scale: $249/mo or $2,490/yr for 10,000 billable SKUs.
- 14-day no-card trial. Annual prepay covers 12 months for 10 monthly payments.

## Limitations

- `check_competitor_urls` accepts at most 5 URLs per call and only public `http://` or `https://` product pages. PriceSentry validates URLs on its server to reject private and loopback hosts.
- A failed fetch is never stored or returned as sold out or as a price change. Inspect `fetch_status` and `review_flag` before acting on a result.
- The plugin is read-only: it does not add or delete tracked items, trigger monitoring runs, or change merchant prices or stock. Use the PriceSentry dashboard or REST API for write actions.
- `list_map_exceptions` flags are for human review only and are not legal advice. Sellers remain responsible for their own MAP policies.
- `list_tracked_items`, `get_price_history`, `list_map_exceptions` and `get_monitoring_health` need an active API key. A key from a trial or paid plan works with the same plan SKU limits.
- Results depend on page availability and format. PriceSentry handles Shopify JSON first and HTML fallback, and pauses on variant mismatch instead of guessing.

## Links

- Website: https://pricesentry.listingrail.com
- Sign up for the 14-day no-card trial: https://pricesentry.listingrail.com/signup
- API and MCP documentation: https://pricesentry.listingrail.com/mcp
- OpenAPI contract: https://pricesentry.listingrail.com/openapi.json
- Source repository: https://github.com/benthepythondev00/pricesentry-dify-plugin
- Privacy policy: https://pricesentry.listingrail.com/privacy
- Contact: hello@listingrail.com
