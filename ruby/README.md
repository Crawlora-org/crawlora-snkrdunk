# Crawlora SNKRDUNK API client for Ruby (`crawlora-snkrdunk`)

This Ruby gem calls Crawlora's hosted SNKRDUNK API at `https://api.crawlora.net/api/v1`. It exposes 14 endpoints covering sneakers and trading cards, active and used listings, pricing charts, and sales history; it does not call or scrape SNKRDUNK directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-ruby-pricing)

## Install

```ruby
gem "crawlora-snkrdunk"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/snkrdunk"

client = Crawlora::Snkrdunk::Client.new
result = client.request("snkrdunk-search", JSON.parse("{\"q\": \"Nike\", \"per_page\": 3}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 14 API operations.

```ruby
client = Crawlora::Snkrdunk::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported SNKRDUNK API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-snkrdunk/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-snkrdunk) for account setup, the API operation reference, and release history.
