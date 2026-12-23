# Listing research: PriceSentry (Dify Plugin Marketplace)

Date: 2026-12-23
Store: Dify Plugin Marketplace (https://marketplace.dify.ai, submission repo https://github.com/langgenius/dify-plugins)

## Search terms
- competitor price: rank before: not found of 26 results (POST https://marketplace.dify.ai/api/v1/plugins/search/advanced query "competitor price", 2026-12-23; top results are Oxylabs, Pangolinfo, AIsa, NeuralVerge, Apify and ScrapeUnblocker, none PriceSentry)
- price monitoring: rank before: not found of 222 results (top results include Oxylabs, Investoday, Apify, NeuralVerge, DianLeiDa and Listingrail RailWatch, none PriceSentry)
- stock alerts: rank before: not found of 59 results (top result Listingrail RailWatch, then FinancialDatasets, Investoday and stock data tools, none PriceSentry)
- MAP monitoring: rank before: not found of 106 results (top results include Pangolinfo SERP, Firecrawl, Anakin, Geekflare and Apify, none PriceSentry)
- Shopify price: rank before: not found of 8 results (Chekun Shopify, Fokals, NeuralVerge, Apify, Glasser, ScrapingRabbit, none PriceSentry)
- ecommerce price: rank before: not found of 18 results (DianLeiDa, Ecommerce Helper, AgentAPIGate, Apify, Pangolinfo, Bright Data, Listingrail RailWatch, none PriceSentry)

## Rivals
- [Apify](https://marketplace.dify.ai/plugin/apify/apify-integration): "Apify is the largest marketplace of tools for web scraping, automation, and data for AI."; free Dify plugin with Apify API token, 6 tools and 1 trigger, 1,157 installs; leads with running 20,000+ scraping Actors and includes an e-commerce price monitoring workflow example, but returns raw actor output and needs the user to build the price/stock comparison.
- [Bright Data Web Scraper](https://marketplace.dify.ai/plugin/idanvilenski/brightdata): "A comprehensive web scraping and data extraction plugin powered by Bright Data with intelligent auto-detection."; free Dify plugin with required Bright Data API token, 3 tools, 6,283 installs; leads with generic scraping, structured data feeds and search engine tools.
- [Firecrawl](https://marketplace.dify.ai/plugin/langgenius/firecrawl): "Firecrawl API integration for web crawling and scraping."; free Dify plugin with required Firecrawl API key, 7 tools, 230,151 installs; leads with web crawling, scraping and URL extraction.
- [Ecommerce Helper](https://marketplace.dify.ai/plugin/tom/ecommerce_helper): "Retrieve product details, promotional offers, pricing, monthly sales, and other relevant data."; free Dify plugin with required EarlyData Taobao/Tmall keys, 2 tools, 765 installs; leads with Taobao/Tmall product detail and monthly sales queries.
- [Pangolinfo Amazon Data Scraper](https://marketplace.dify.ai/plugin/pangolinfo/pangolinfo_amz_data_scraper): "A powerful e-commerce data extraction tool that effortlessly scrapes real-time Amazon product details, keyword rankings, and BSR top lists into structured JSON for your AI agents."; free Dify plugin with required Pangolin API key, 7 tools, 524 installs; leads with Amazon scraping.
- [Listingrail RailWatch](https://marketplace.dify.ai/plugin/listingrail/railwatch): "Search 88 live change-monitor verticals, inspect field-level price, stock, rent and hiring diffs, view sample 1688 factory alerts, read verified plans, and create a free RailWatch monitor."; free Dify plugin with keyless sample tools and optional key, 7 tools, 7 installs; leads with cross-vertical change monitoring and diffs rather than a merchant's own tracked SKUs and MAP floors.

## Applied
- Title: PriceSentry
- Headline: Read-only competitor price, stock-out and MAP alerts (52-char tagline); manifest description: Check competitor product prices and stock free, list plans, and with an optional API key read tracked SKUs, price history, MAP exceptions and monitoring health.
- Description: Check up to 5 competitor product URLs free, then track 500 SKUs 4x/day for $49/mo with price, stock-out and MAP alerts, price history, and REST plus MCP API included. 14-day no-card trial. (188 chars)
- Tags: business, search, productivity (all Dify controlled vocabulary)
- Why: The Dify Marketplace search results for the six buyer terms are dominated by generic scraping engines (Firecrawl, Apify, Bright Data, Oxylabs), Amazon or Taobao extractors (Pangolinfo, Ecommerce Helper) and vertical data feeds (Listingrail RailWatch and Managed B2B Data Feeds). None offers a keyless 5-URL competitor price and stock checker, a read-only tracked-SKU API with price history, or human-review MAP price-floor exceptions. PriceSentry leads with the free no-card checker and the $49/mo 500-SKU plan, and ships a readable icon, an English README with setup/credentials/connection requirements, and a PRIVACY.md.

## Feature baseline
- Multi-tool bundle: baseline (6 of 6 rivals expose multiple tools: Apify 6, Bright Data 3, Firecrawl 7, Ecommerce Helper 2, Pangolinfo 7, RailWatch 7); ours: yes, six tools wired in `provider/pricesentry.yaml`, tested by `dify/tests/test_plugin.py::test_provider_manifest_tools_and_assets_are_consistent`.
- API key credential for account tools: baseline (5 of 6 rivals require an API token or store credential; RailWatch is keyless with no credentials); ours: yes, optional `api_key` secret-input validated only when provided, tested by `dify/tests/test_plugin.py::test_provider_credential_validation` and `tests/test_dify_submission_kit.py::test_plugin_runtime_manifest_and_catalog`.
- Keyless entry tools: differentiator (0 of 6 rivals offers a documented no-key tool; all five scraping rivals require vendor credentials and RailWatch has no credentials schema); ours: yes, `check_competitor_urls` and `list_plans` work with no key, tested by `dify/tests/test_plugin.py::test_check_urls_tool_is_keyless`, `dify/tests/test_plugin.py::test_list_plans_tool_is_keyless`, and the live run in `docs/dify/evidence/live-run.json`.
- Competitor price, stock-out and MAP monitoring: differentiator (0 of 6 rivals tracks a merchant's competitor SKUs with price history, stock state and confirmed MAP price-floor exceptions; the closest are generic scraping tools and RailWatch change monitors); ours: yes, `list_tracked_items`, `get_price_history`, `list_map_exceptions` and `get_monitoring_health`, tested by `dify/tests/test_plugin.py::test_authenticated_tools_send_bearer_and_filter` and the local full-stack run in `docs/dify/evidence/live-run.json`.
- Read-only behavior and honest fetch state: differentiator (Apify runs actors and other rivals scrape or extract; none advertises a read-only merchant guarantee); ours: yes, all six tools are read-only and failed fetches never become sold-out or price changes, tested by `dify/tests/test_plugin.py::test_account_tools_require_key_without_request` and `tests/test_dify_submission_kit.py::test_plugin_runtime_client_errors_and_limits`.
- English README with setup, usage, credentials, connection requirements and source repository link, plus PRIVACY.md: baseline (6 of 6 rival listings show an English README and a Privacy Policy entry on the Marketplace); ours: yes, tested by `tests/test_dify_submission_kit.py::test_plugin_runtime_manifest_and_catalog` and the toolkit README and manifest checks.
- Controlled-vocabulary tags: baseline (governance requirement; Apify and RailWatch show tags, several older listings show none); ours: yes, `business`, `search`, `productivity`, tested by `tests/test_dify_submission_kit.py::test_plugin_runtime_manifest_and_catalog` and the governance packaging rules.
- Fixed single host with timeout and no bundled binaries: baseline (standard Marketplace security boundary for all listed tools); ours: yes, stdlib client in `tools/pricesentry_client.py` with 30 second timeout, `network.domains` declares only `pricesentry.listingrail.com`, tested by `tests/test_dify_submission_kit.py::test_plugin_runtime_client_http_behavior` and the toolkit access-domain warning.

## AI search (GEO/AEO)
- What does the PriceSentry Dify plugin do?: answered by the manifest description, the package README first paragraph and the source repository https://github.com/benthepythondev00/pricesentry-dify-plugin (six read-only tools for competitor price, stock-out and MAP data).
- Does the PriceSentry Dify plugin need an API key?: answered by README Credentials and the provider settings: no key is needed for `check_competitor_urls` (up to 5 product URLs) and `list_plans`; an optional key unlocks the four account tools.
- How much does PriceSentry cost?: answered by README Pricing and the `list_plans` tool (Starter $49/mo or $490/yr for 500 SKUs, Growth $129/mo or $1,290/yr for 2,500 SKUs, Scale $249/mo or $2,490/yr for 10,000 SKUs, 14-day no-card trial, $0 API surcharge).
- Can I check a competitor product price and stock inside Dify without a credit card?: answered by README Credentials and `check_competitor_urls` (up to 5 public product URLs, advertised price, currency, stock state, matched variant, timestamp, checkout discounts excluded).
- How is PriceSentry different from Apify, Firecrawl or Bright Data on Dify?: answered by README Data sources and this comparison: it normalizes competitor price, stock and MAP observations, keeps price history and flags MAP exceptions for human review, and works without a vendor scraping key for the checker.
- Does PriceSentry change my Shopify prices or stock?: answered by README Limitations and PRIVACY.md: the plugin and the PriceSentry service are read-only and never auto-reprice or edit inventory.

## Rank after live
(day 7 and day 30 reads are appended here by the engine)
