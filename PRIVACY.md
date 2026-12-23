# Privacy Policy for PriceSentry Dify Plugin

Last updated: 2026-12-23

This plugin is operated by Listingrail for PriceSentry (`https://pricesentry.listingrail.com`). It connects Dify to the PriceSentry API at `https://pricesentry.listingrail.com`.

## Data the plugin sends

When a tool runs, the plugin sends the tool parameters you provide to `pricesentry.listingrail.com` over HTTPS:

- `check_competitor_urls` sends up to 5 public product URLs you supply.
- `list_plans` and `get_monitoring_health` send no parameters.
- `list_tracked_items` sends the optional status filter.
- `get_price_history` sends the optional item ID and row limit.
- `list_map_exceptions` sends the row limit.

If you configure an optional API key, the plugin sends it in the `Authorization: Bearer` header to authenticate your PriceSentry workspace. The plugin does not send your prompts, conversation history, Dify project data or other workspace content.

## Data the plugin receives

- Public product page observations for the URLs you check: source URL, domain, platform, fetch status, title, matched variant, currency, advertised price, stock state, checkout discount flag, observation timestamps, HTTP status and error text.
- For API key tools: tracked SKU records, price and stock observations, MAP exception flags and monitoring health summaries for your PriceSentry workspace.
- Plan names, SKU limits, monthly and annual prices, trial days, free checker limit and API surcharge from the public plans endpoint.

## Storage and logging

The plugin does not collect, store, persist or log tool inputs, URLs, API keys or responses on its runtime host. Requests are processed in memory and returned to Dify. PriceSentry stores your workspace API key as a hash and keeps tracked item and observation records in your account according to `https://pricesentry.listingrail.com/privacy`. Dify may retain tool inputs and outputs in your own workflow run logs according to your Dify configuration.

## Third parties

Requests from the plugin go only to `pricesentry.listingrail.com`, operated by Listingrail. PriceSentry checks the public product pages you submit and does not share plugin data with any other third party. The plugin does not use advertising or analytics services.

## Contact

Questions about this policy: `hello@listingrail.com`.
