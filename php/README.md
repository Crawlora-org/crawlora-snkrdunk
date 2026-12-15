# Crawlora SNKRDUNK API client for PHP (`crawlora/snkrdunk`)

This PHP package calls Crawlora's hosted SNKRDUNK API at `https://api.crawlora.net/api/v1`. It exposes 14 endpoints covering sneakers and trading cards, active and used listings, pricing charts, and sales history. It does not call or scrape SNKRDUNK directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-php-pricing)

## Install

```sh
composer require crawlora/snkrdunk
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Snkrdunk\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("snkrdunk-search", ['q' => 'Nike', 'per_page' => 3]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 14 API operations.

## Supported SNKRDUNK API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-snkrdunk/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-snkrdunk). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-snkrdunk/blob/main/docs/usage.md).
