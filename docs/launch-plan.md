# Launch week: PriceSentry (Dify Plugin Marketplace)

Date: 2026-12-23

## Day 1
- Engine: open the free Dify Marketplace submission PR https://github.com/langgenius/dify-plugins/pull/4460 for `listingrail/pricesentry/pricesentry-0.1.0.difypkg`, backed by the public source repository https://github.com/benthepythondev00/pricesentry-dify-plugin. Monitor the Pre Check Plugin and Governance workflows through the engine PR watcher, and answer review comments on the same branch.
- Engine: verify the source repository, README, PRIVACY.md, MIT LICENSE and evidence JSON are public and match the package. No outbound post on day 1.
- Draft for Ben: none until Dify merges the PR and publishes the listing at https://marketplace.dify.ai/plugin/listingrail/pricesentry.

## Day 2-3
- Engine: when the Marketplace detail endpoint https://marketplace.dify.ai/api/v1/plugins/listingrail/pricesentry returns HTTP 200 with label PriceSentry and six tools, confirm the live listing URL, icon, README and privacy link, and add it to the PriceSentry distribution record.
- Engine: prepare one Dify community or discussion answer draft for "How do I check competitor product prices in a Dify workflow?" with the exact tool names (`check_competitor_urls`, `list_plans`, `list_tracked_items`, `get_price_history`, `list_map_exceptions`, `get_monitoring_health`) and the keyless 5-URL example; Ben posts it from his own account.
- Engine: add one line to https://pricesentry.listingrail.com/mcp that PriceSentry is available as a Dify tool plugin with a keyless checker after the listing is live. This product file change is handled in a follow-up job, not in this listing PR.

## Day 4-7
- Engine: read back Marketplace search results for "competitor price", "price monitoring", "stock alerts", "MAP monitoring", "Shopify price" and "ecommerce price" and append day 7 rank and install data to `docs/dify/listing-research.md`.
- Engine: check the live listing tools, icon, privacy link and source repository link; verify installs and tool calls from the Marketplace creator page.
- Draft for Ben: one short post on Listingrail's own LinkedIn or X account showing a real free 5-URL check result and the Dify listing link; no DMs or cold outreach.

## Measure
- Submission outcome: external PR https://github.com/langgenius/dify-plugins/pull/4460 passes automated checks and is merged by Dify maintainers, and the Marketplace detail API returns HTTP 200 with PriceSentry and six tools by day 14.
- Marketplace search: page 1 for "competitor price" and "price monitoring" by day 30 after the listing is live.
- Installs and usage: at least 10 Dify Marketplace installs by day 7 and 50 by day 30 (adjacent data tools range from 524 to 230,151 installs; same-author RailWatch and Managed B2B Data Feeds show 7 each after their first days), at least 25 keyless tool calls by day 30.
- Referrals and revenue: visits to https://pricesentry.listingrail.com/ with `utm_source=dify`, free checker submissions, and paid signups attributed to Dify by day 30; first paid subscriber by day 90.
- Kill criterion: external PR rejected without a fixable reason, or zero Dify referral visits 30 days after the listing goes live, then keep the public source repository and stop Dify updates.
