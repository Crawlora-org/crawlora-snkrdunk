# SNKRDUNK API endpoint reference and client usage

This reference lists all 14 public SNKRDUNK API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/snkrdunk`, `crawlora-snkrdunk`, and `crawlora-snkrdunk` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape SNKRDUNK locally; Crawlora is independent from and not endorsed by SNKRDUNK or its owners.

The package tracks the public API contract revision `sha256:b0ba81a847914331ed7bec7eada25fa157b68d4647b0dd591f48f6d62feb7406` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `snkrdunk`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `brands` | `brands` | `snkrdunk.brands` | `GET /snkrdunk/brands` | `q` (query, optional) | List SNKRDUNK brands |
| `categories` | `categories` | `snkrdunk.categories` | `GET /snkrdunk/categories` | `q` (query, optional) | List SNKRDUNK search categories |
| `filters` | `filters` | `snkrdunk.filters` | `GET /snkrdunk/filters` | — | List SNKRDUNK filter values |
| `market` | `market` | `snkrdunk.market` | `GET /snkrdunk/market` | `department` (query, optional; values: `sneakers`, `streetwear`, `trading-cards`), `type` (query, optional; values: `hottest`, `underRetail`, `newDrop`, `priceDown`, `releaseCalendar`, `all`), `currency` (query, optional; values: `USD`, `JPY`, `SGD`, `AUD`, `NZD`, `HKD`, `KRW`, `THB`, `CAD`), `country` (query, optional), `page` (query, optional) | List a SNKRDUNK sneaker or streetwear market feed |
| `priceChart` | `price_chart` | `snkrdunk.price_chart` | `GET /snkrdunk/product/price-chart` | `code` (query, required), `market` (query, optional; values: `used`, `new`), `range` (query, optional; values: `all`, `oneWeek`, `oneMonth`, `threeMonths`), `condition` (query, optional; values: `like_new`, `minor_scratches`, `moderate_scratches`, `significant_damage`, `psa_10`, `psa_9`, `psa_8_below`, `bgs_10_black`, `bgs_10_gold`, `bgs_9_5`, `bgs_9_below`, `ars_10_plus`, `ars_10`, `ars_9`, `ars_8_below`, `other_grading_company`, `general_not_worn`, `general_nearly_unused`, `general_no_noticeable_scratches_or_stains`, `general_slightly_scratched_or_stains`, `general_some_scratches_and_stains`, `general_poor_overall_condition`), `size_id` (query, optional) | Get a SNKRDUNK product's sale-price chart |
| `product` | `product` | `snkrdunk.product` | `GET /snkrdunk/product` | `code` (query, required), `market` (query, optional; values: `global`, `jp`) | Get a SNKRDUNK product |
| `productListings` | `product_listings` | `snkrdunk.product_listings` | `GET /snkrdunk/product/listings` | `code` (query, required), `type` (query, optional; values: `used`, `new`), `condition` (query, optional; values: `like_new`, `minor_scratches`, `moderate_scratches`, `significant_damage`, `psa_10`, `psa_9`, `psa_8_below`, `bgs_10_black`, `bgs_10_gold`, `bgs_9_5`, `bgs_9_below`, `ars_10_plus`, `ars_10`, `ars_9`, `ars_8_below`, `other_grading_company`), `size_id` (query, optional), `sort` (query, optional; values: `latest`, `price_asc`), `on_sale_only` (query, optional), `page` (query, optional), `per_page` (query, optional) | List a SNKRDUNK product's listings |
| `productRelated` | `product_related` | `snkrdunk.product_related` | `GET /snkrdunk/product/related` | `code` (query, required), `type` (query, optional; values: `single`, `box`), `page` (query, optional), `per_page` (query, optional) | List a SNKRDUNK trading card's related products |
| `salesHistory` | `sales_history` | `snkrdunk.sales_history` | `GET /snkrdunk/product/sales-history` | `code` (query, required), `condition` (query, optional; values: `like_new`, `minor_scratches`, `moderate_scratches`, `significant_damage`, `psa_10`, `psa_9`, `psa_8_below`, `bgs_10_black`, `bgs_10_gold`, `bgs_9_5`, `bgs_9_below`, `ars_10_plus`, `ars_10`, `ars_9`, `ars_8_below`, `other_grading_company`, `new_unused`, `general_not_worn`, `general_nearly_unused`, `general_no_noticeable_scratches_or_stains`, `general_slightly_scratched_or_stains`, `general_some_scratches_and_stains`, `general_poor_overall_condition`), `size_id` (query, optional), `page` (query, optional), `per_page` (query, optional) | Get a SNKRDUNK product's sales history |
| `search` | `search` | `snkrdunk.search` | `GET /snkrdunk/search` | `q` (query, optional), `brand_ids` (query, optional), `category_ids` (query, optional), `conditions` (query, optional), `stock` (query, optional; values: `any`, `in_stock`), `sort` (query, optional; values: `default`, `conversion`, `registered_at`, `launched_at`, `favorite_count`), `page` (query, optional), `per_page` (query, optional) | Search SNKRDUNK products and listings |
| `suggest` | `suggest` | `snkrdunk.suggest` | `GET /snkrdunk/suggest` | `q` (query, required), `limit` (query, optional) | Get SNKRDUNK search suggestions |
| `tradingCards` | `trading_cards` | `snkrdunk.trading_cards` | `GET /snkrdunk/trading-cards` | `brand_id` (query, required), `category_id` (query, optional; values: `0`, `14`, `25`), `order` (query, optional; values: `popular`, `release`), `page` (query, optional), `per_page` (query, optional) | List a brand's SNKRDUNK trading cards |
| `tradingCardsUsed` | `trading_cards_used` | `snkrdunk.trading_cards_used` | `GET /snkrdunk/trading-cards/used` | `brand_id` (query, required), `category_id` (query, optional; values: `0`, `14`, `25`), `sort` (query, optional; values: `latest`, `price_asc`), `on_sale_only` (query, optional), `page` (query, optional), `per_page` (query, optional) | List a brand's used SNKRDUNK trading-card listings |
| `usedListing` | `used_listing` | `snkrdunk.used_listing` | `GET /snkrdunk/used-listing` | `listing_id` (query, optional), `url` (query, optional) | Get a SNKRDUNK used listing |

## Client forms

- JavaScript: import `SNKRDUNKClient` (also exported as `Client`) from `@crawlora-org/snkrdunk`; use `new SNKRDUNKClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `SNKRDUNKClient` (also exported as `Client`) from `crawlora_snkrdunk`; use `with SNKRDUNKClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncSNKRDUNKClient`, used with `async with` and `await`.
- Rust: add `crawlora-snkrdunk` with Cargo; import `Client` and the generated operation parameter struct, then call `client.snkrdunk.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-snkrdunk/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
