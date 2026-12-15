# crawlora-snkrdunk — SNKRDUNK API client for Python

Python client for Crawlora's hosted SNKRDUNK API. It exposes 14 API endpoints covering sneakers and trading cards, active and used listings, pricing charts, and sales history. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-python-homepage); the package does not run a browser or scrape
SNKRDUNK locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
SNKRDUNK or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-python-pricing)

## Install

```sh
python -m pip install crawlora-snkrdunk
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=snkrdunk-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_snkrdunk import SNKRDUNKClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SNKRDUNKClient(api_key=api_key) as client:
    result_1 = client.search(q='Nike', per_page=3)
    print(result_1)
    result_2 = client.sales_history(code='DH3227-105', per_page=3)
    print(result_2)
```

The package also exports `Client` as an alias for `SNKRDUNKClient`. Operation
methods are available directly in snake_case and through the `snkrdunk`
group. The async package client is `AsyncSNKRDUNKClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-snkrdunk/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-snkrdunk/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_snkrdunk import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(q='Nike', per_page=3)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-snkrdunk/blob/main/examples/python.py) for a complete usage example.

## Supported SNKRDUNK API endpoints

This package exposes every route below through direct snake_case methods and the `snkrdunk` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-snkrdunk/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
