# Crawlora SNKRDUNK API client for Java

The official Java client for Crawlora's hosted SNKRDUNK API. It exposes 14 endpoints covering sneakers and trading cards, active and used listings, pricing charts, and sales history. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-snkrdunk</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-java-console) to get an API key.

```java
import net.crawlora.snkrdunk.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("q", "Nike"), Map.entry("per_page", 3)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported SNKRDUNK API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-snkrdunk/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-snkrdunk)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-java-api-docs)
