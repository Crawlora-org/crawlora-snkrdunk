# SNKRDUNK clients for Crawlora

Official Crawlora client packages for the hosted SNKRDUNK API. Access 14 API endpoints covering sneakers and trading cards, active and used listings, pricing charts, and sales history from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape SNKRDUNK locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by SNKRDUNK or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/snkrdunk`](javascript/README.md)
- Python: [`crawlora-snkrdunk`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-snkrdunk`](go.mod)
- Ruby: [`crawlora-snkrdunk`](ruby/README.md)
- Java: [`net.crawlora:crawlora-snkrdunk:0.1.0`](java/README.md)
- PHP: [`crawlora/snkrdunk`](php/README.md)
- Rust: [`crawlora-snkrdunk`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 14 selected public SNKRDUNK API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/snkrdunk/brands` | `snkrdunk-brands` | List SNKRDUNK brands |
| `GET` | `/snkrdunk/categories` | `snkrdunk-categories` | List SNKRDUNK search categories |
| `GET` | `/snkrdunk/filters` | `snkrdunk-filters` | List SNKRDUNK filter values |
| `GET` | `/snkrdunk/market` | `snkrdunk-market` | List a SNKRDUNK sneaker or streetwear market feed |
| `GET` | `/snkrdunk/product` | `snkrdunk-product` | Get a SNKRDUNK product |
| `GET` | `/snkrdunk/product/listings` | `snkrdunk-product-listings` | List a SNKRDUNK product's listings |
| `GET` | `/snkrdunk/product/price-chart` | `snkrdunk-price-chart` | Get a SNKRDUNK product's sale-price chart |
| `GET` | `/snkrdunk/product/related` | `snkrdunk-product-related` | List a SNKRDUNK trading card's related products |
| `GET` | `/snkrdunk/product/sales-history` | `snkrdunk-sales-history` | Get a SNKRDUNK product's sales history |
| `GET` | `/snkrdunk/search` | `snkrdunk-search` | Search SNKRDUNK products and listings |
| `GET` | `/snkrdunk/suggest` | `snkrdunk-suggest` | Get SNKRDUNK search suggestions |
| `GET` | `/snkrdunk/trading-cards` | `snkrdunk-trading-cards` | List a brand's SNKRDUNK trading cards |
| `GET` | `/snkrdunk/trading-cards/used` | `snkrdunk-trading-cards-used` | List a brand's used SNKRDUNK trading-card listings |
| `GET` | `/snkrdunk/used-listing` | `snkrdunk-used-listing` | Get a SNKRDUNK used listing |

## License

MIT. See [LICENSE](LICENSE).
