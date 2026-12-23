# Dify Plugin Marketplace submission kit: PriceSentry

Date: 2026-12-23
Destination: Dify Plugin Marketplace (https://marketplace.dify.ai, submission repo https://github.com/langgenius/dify-plugins)
Product: PriceSentry by Listingrail (https://pricesentry.listingrail.com)
Source repository: https://github.com/benthepythondev00/pricesentry-dify-plugin
Plugin package: `dify/pricesentry-0.1.0.difypkg` (submitted at `listingrail/pricesentry/pricesentry-0.1.0.difypkg`)
External submission PR: https://github.com/langgenius/dify-plugins/pull/4460

## Copy

Tagline: Read-only competitor price, stock-out and MAP alerts
Description: Check up to 5 competitor product URLs free, then track 500 SKUs 4x/day for $49/mo with price, stock-out and MAP alerts, price history, and REST plus MCP API included. 14-day no-card trial.
Tags: business, search, productivity
Plugin name: pricesentry
Listing title: PriceSentry
Manifest description: Check competitor product prices and stock free, list plans, and with an optional API key read tracked SKUs, price history, MAP exceptions and monitoring health.
Canonical URL: https://pricesentry.listingrail.com
Categories: E-commerce, competitor price monitoring, stock alerts, MAP monitoring, developer API
Maker: Ben, independent developer behind PriceSentry by Listingrail (hello@listingrail.com)

## Maker intro

PriceSentry is a read-only competitor price, stock-out and MAP alert service for small ecommerce catalog teams. I built it for teams that want scheduled checks and honest alerts without automatic repricing or a separate API surcharge. Paste up to 5 public product URLs on https://pricesentry.listingrail.com with no account and no card to see advertised price, currency, stock state, matched variant and timestamp. Paid plans start at $49/month for 500 SKUs with 4 checks per day, email, Slack and HMAC-signed webhook alerts, read-only MAP exception flags for human review, and REST plus MCP API access on every plan. It never changes merchant prices or inventory.

The Dify plugin exposes six read-only tools for agents, Chatflows and Workflows: `check_competitor_urls` and `list_plans` work with no API key; `list_tracked_items`, `get_price_history`, `list_map_exceptions` and `get_monitoring_health` use an optional workspace API key from the 14-day no-card trial.

## Real product facts (source of truth)

- Plans from `pricesentry/plans.py`: Starter $49/mo or $490/yr for 500 billable SKUs and 90-day history, Growth $129/mo or $1,290/yr for 2,500 SKUs and 365-day history, Scale $249/mo or $2,490/yr for 10,000 SKUs and 730-day history.
- Annual prepay is 10 months charged for 12 months: $490 Starter, $1,290 Growth, $2,490 Scale.
- 14-day no-card trial. Free 5-URL instant checker at https://pricesentry.listingrail.com with no login.
- 4 checks per day on every paid plan; REST API and MCP server included on every plan with $0 API surcharge; contract at https://pricesentry.listingrail.com/openapi.json.
- Read-only guarantee: never edits merchant prices or stock; a failed fetch is never stored as sold-out or a price change; MAP exceptions are flagged for human review only.
- Live production probes on 2026-12-23 with `X-IE-Probe: 1`: `/health` HTTP 200, `/api/plans` HTTP 200, `/openapi.json` HTTP 200, `/mcp/tools` HTTP 200, `POST /api/check` HTTP 200, `/api/items` HTTP 401 with no key and with an invalid key.
- Plugin runtime evidence: `docs/dify/evidence/live-run.json`.

## Assets

- Asset: docs/design-review/pricesentry-checker-1440.png (live free 5-URL checker results, 1440px)
- Asset: docs/design-review/pricesentry-checker-390.png (live free 5-URL checker results, 390px)
- Asset: docs/design-review/pricesentry-watchlist-1440.png (live dashboard watchlist, 1440px)
- Asset: docs/design-review/pricesentry-watchlist-390.png (live dashboard watchlist, 390px)
- Plugin icon: dify/plugin/_assets/icon.svg (64x64 brand mark, ships inside the .difypkg)
- Asset URL: https://pricesentry.listingrail.com/favicon.ico (live SVG favicon, image/svg+xml)
- Asset URL: https://pricesentry.listingrail.com/openapi.json (live public OpenAPI contract)

## Destination rules read on 2026-12-23

- Submission process (https://docs.dify.ai/en/develop-plugin/publishing/marketplace-listing/submit-plugin-to-marketplace): "Submit your plugin for Marketplace review through a pull request to langgenius/dify-plugins." The Marketplace accepts a packaged `.difypkg`, not the source tree. "The primary `README.md` must be in English and explain setup, usage, required APIs or credentials, connection requirements, and the source repository." "Your `PRIVACY.md` or hosted privacy policy must describe what user data the plugin collects, stores, logs, or sends to third parties." "Submit one `.difypkg` per PR." Python plugins must use `dify-plugin >= 0.9.0`. The PR template is https://github.com/langgenius/dify-plugins/blob/main/.github/pull_request_template.md.
- Risk classification (same page): Low risk is fixed documented HTTPS APIs without user-controlled code or URLs; Medium risk includes processing user-provided URLs and sending user content externally; High risk includes arbitrary URL fetching or proxying. "When more than one level could apply, select the higher level." This plugin selects Medium risk because `check_competitor_urls` sends 1 to 5 user-provided public product URLs to the fixed PriceSentry API.
- Repository requirements (https://github.com/langgenius/dify-plugins/blob/main/docs/plugin-submission-requirements.md): valid `manifest.yaml` with author, name, version, plugin type, runner, icon and privacy fields; English README with setup, usage, credentials, connection requirements and source repository; `PRIVACY.md`; minimal pinned dependencies; disclose sensitive capabilities; no secrets, development state or unexplained binaries.
- Curation policy (https://github.com/langgenius/dify-plugins/blob/main/docs/marketplace-curation-policy.md): "Every `manifest.yaml` must declare a non-empty `tags` list, and every tag must be one of the controlled values." "Pick 1-3 tags that describe what the plugin does." "One plugin per directory, one version per directory." Author directory must match the manifest `author` (`listingrail`). Same-author near-duplicates are checked; PriceSentry is a distinct product, domain and API from the other `listingrail` plugins.
- Free eligibility (https://docs.dify.ai/en/develop-plugin/publishing/faq/faq): "Can I monetize my plugin? Not currently. The Marketplace only accepts free plugins." The plugin listing is free. No paid placement, no fee and no signup were required.
- Pending limits: no daily submission cap or pending cap is documented in the current rules. At submission time the account had 2 open PRs (#4456 FeedRail and #4459 FormD Radar), under the job cap of 12 pending; this submission adds 1 pending PR (#4460).

## Duplicate and existing listing check (2026-12-23)

- Marketplace search `POST https://marketplace.dify.ai/api/v1/plugins/search/advanced` for `pricesentry` returned `total: 0`.
- Marketplace detail `GET https://marketplace.dify.ai/api/v1/plugins/listingrail/pricesentry` returned HTTP 404 `{"code":-1,"data":null,"msg":"plugin not found"}`; version `0.1.0` returned HTTP 404 `{"code":-1,"data":null,"msg":"plugin version not found"}`.
- GitHub `search/code?q=pricesentry+repo:langgenius/dify-plugins` returned 0; `search/issues?q=repo:langgenius/dify-plugins+pricesentry` returned 0.
- Existing `listingrail` plugins are different products: `fmcsa_carrierfeed`, `grantpulse`, `managed_data_feeds`, `railwatch` live; `feedrail` (#4456) and `formd_radar` (#4459) open. None provides competitor SKU price, stock-out and MAP alerts for ecommerce catalogs.
- No account was created, no paid placement was requested, and no signup, challenge or fee was bypassed.

## Submission record (2026-12-23)

- External submission PR: https://github.com/langgenius/dify-plugins/pull/4460 (`Add PriceSentry tool plugin 0.1.0`, state open, base main, 1 file added, `listingrail/pricesentry/pricesentry-0.1.0.difypkg`).
- Public source repository: https://github.com/benthepythondev00/pricesentry-dify-plugin (MIT license, 200 on 2026-12-23).
- Package: 24 runtime files, 20,011 bytes, built with `dify plugin package` from dify-plugin-daemon v0.6.20. No tests, docs, caches, secrets, virtualenvs or binaries are inside the package.
- Submission state: submitted and pending Dify review. The Marketplace detail API still returns HTTP 404 until Dify merges the PR and the release pipeline publishes the plugin, so no live listing credit is claimed.

## Local validation and test evidence

- Marketplace toolkit local validator (`validator/validate-difypkg.py` with this PR body): 0 blocking failures, 4 warning categories, all expected and explained in the PR: detected domain `pricesentry.listingrail.com` matches `network.domains`, pinned `dify_plugin==0.11.1` has no known vulnerabilities, one outbound HTTPS call site is disclosed, and `prohibited_financial_activity` matched price and prepayment prose only (the plugin has no payment or transfer capability).
- Plugin runtime tests (`dify/tests/test_plugin.py` with dify_plugin 0.11.1, Python 3.12): 9 passed, 1 live-only test skipped when `PRICESENTRY_LIVE` is unset.
- Live run with dify_plugin runtime and `X-IE-Probe: 1` against https://pricesentry.listingrail.com on 2026-12-23: `check_competitor_urls` returned 2 of 2 public products parsed OK (Death Wish Coffee mug USD 25.00 in_stock; Allbirds Wool Cruiser slip-on USD 110.00 sold_out); `list_plans` returned Starter $49/500 SKUs, Growth $129/2,500 SKUs, Scale $249/10,000 SKUs; invalid API key returned HTTP 401 in the tool and in provider credential validation without echoing the key.
- Local full-stack run against the PriceSentry app in test mode: 4 tracked items listed, price observations returned, 1 confirmed in-stock MAP exception returned, health summary returned 4 tracked items (3 healthy, 1 failing), and the free checker parsed 2 fixture URLs OK.

## Other possible destinations (research only, not submitted in this job)

| Destination | Observed fit or exclusion | Evidence |
|---|---|---|
| dyn_clawhub_openclaw_skills_and_plugins_registry | Skill and plugin registry; needs a packaged skill or plugin, PriceSentry is a hosted API and Dify package; exclude for this job | https://clawhub.ai/ HTTP 200 on 2026-12-23 |
| betalist | Launch directory with signup and paid launch options; research only, not submitted | https://betalist.com/submit HTTP 302 on 2026-12-23 |
| github_marketplace | Needs a published GitHub Action or verified Marketplace app and owner agreement; PriceSentry is a SaaS API; exclude | https://github.com/marketplace HTTP 400 to curl on 2026-12-23 |
| microlaunch | Launch directory with account; research only | https://microlaunch.net/ HTTP 403 to curl on 2026-12-23 |
| pipedream_registry | Already submitted by sibling job #22980 and PR #22981; not this job | https://pipedream.com/apps HTTP 200 on 2026-12-23 |
| skills_sh | Agent skills directory; needs a packaged skill; exclude | https://skills.sh/ HTTP 308 on 2026-12-23 |
| sourceforge | Open-source project hosting; PriceSentry backend is proprietary; exclude | https://sourceforge.net/ HTTP 403 to curl on 2026-12-23 |
| windmill_hub | Windmill script hub; no Windmill script staged; exclude for this job | https://www.windmill.dev/ HTTP 200 on 2026-12-23 |
| launchingnext | Launch directory with account; research only | https://www.launchingnext.com/ HTTP 200 on 2026-12-23 |
| 500tools | Tool directory with submit form; research only | https://500.tools/ HTTP 200 on 2026-12-23 |
| g2_capterra | Review platforms with vendor account and verified reviews; no fake reviews; exclude | https://www.g2.com/ HTTP 403 to curl on 2026-12-23 |
| dyn_google_workspace_marketplace | Needs a Google Workspace add-on OAuth app review; PriceSentry is not a Workspace add-on; exclude | https://workspace.google.com/marketplace HTTP 200 on 2026-12-23 |
| dyn_sourcepost | Site reachable; no verified self-serve component or API listing path for this product; research only | https://sourcepost.ai/ HTTP 200 on 2026-12-23 |
| dyn_stripe_directory | Stripe App marketplace needs a Stripe App package and Stripe review; PriceSentry is not a Stripe App; exclude | https://stripe.com/docs/apps HTTP 301 on 2026-12-23 |
| dyn_otra_city | Site reachable; no verified Dify-style tool plugin fit; research only | https://otra.city/ HTTP 200 on 2026-12-23 |
| dyn_europe_instead | Host did not resolve or connect from the VPS; exclude | https://europe-instead.com/ curl code 000 on 2026-12-23 |
| dyn_plug_and_ship | Host did not resolve or connect from the VPS; exclude | https://www.plugandship.com/ curl code 000 on 2026-12-23 |

## Remaining blocker

- Dify maintainers must review and merge https://github.com/langgenius/dify-plugins/pull/4460, then the Marketplace release pipeline publishes the plugin. Until then the listing is pending, not live.
