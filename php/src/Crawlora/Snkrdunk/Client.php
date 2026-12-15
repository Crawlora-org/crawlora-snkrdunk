<?php

declare(strict_types=1);

namespace Crawlora\Snkrdunk;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'snkrdunk';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 14;
    public const OPERATION_IDS = ["snkrdunk-brands", "snkrdunk-categories", "snkrdunk-filters", "snkrdunk-market", "snkrdunk-price-chart", "snkrdunk-product", "snkrdunk-product-listings", "snkrdunk-product-related", "snkrdunk-sales-history", "snkrdunk-search", "snkrdunk-suggest", "snkrdunk-trading-cards", "snkrdunk-trading-cards-used", "snkrdunk-used-listing"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"snkrdunk-brands": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-brands", "method": "GET", "params": [{"description": "Optional keyword that narrows the brand list", "in": "query", "name": "q", "type": "string", "x-example": "pokemon"}], "path": "/snkrdunk/brands", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}], "security": ["ApiKeyAuth"]}, "snkrdunk-categories": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-categories", "method": "GET", "params": [{"description": "Optional keyword that narrows the category list", "in": "query", "name": "q", "type": "string", "x-example": "card"}], "path": "/snkrdunk/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}], "security": ["ApiKeyAuth"]}, "snkrdunk-filters": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-filters", "method": "GET", "params": [], "path": "/snkrdunk/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "snkrdunk-market": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-market", "method": "GET", "params": [{"description": "Department (default sneakers)", "enum": ["sneakers", "streetwear", "trading-cards"], "in": "query", "name": "department", "type": "string"}, {"description": "Feed (default hottest); streetwear has no underRetail or priceDown", "enum": ["hottest", "underRetail", "newDrop", "priceDown", "releaseCalendar", "all"], "in": "query", "name": "type", "type": "string"}, {"description": "Price currency (default: the storefront region currency)", "enum": ["USD", "JPY", "SGD", "AUD", "NZD", "HKD", "KRW", "THB", "CAD"], "in": "query", "name": "currency", "type": "string"}, {"description": "Two-letter destination country; adds that country's shipping to every price", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"description": "Page number, 1-10000 (default 1); the feed is fixed at 12 rows per page", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/snkrdunk/market", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["sneakers", "streetwear", "trading-cards"], "in": "query", "name": "department", "type": "string"}, {"enum": ["hottest", "underRetail", "newDrop", "priceDown", "releaseCalendar", "all"], "in": "query", "name": "type", "type": "string"}, {"enum": ["USD", "JPY", "SGD", "AUD", "NZD", "HKD", "KRW", "THB", "CAD"], "in": "query", "name": "currency", "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "snkrdunk-price-chart": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-price-chart", "method": "GET", "params": [{"description": "Trading-card or streetwear code (SW---<id>) or sneaker style code (e.g. DH3227-105)", "in": "query", "name": "code", "required": true, "type": "string", "x-example": "SW---91103"}, {"description": "Chart market (default used)", "enum": ["used", "new"], "in": "query", "name": "market", "type": "string"}, {"description": "Date range (default all)", "enum": ["all", "oneWeek", "oneMonth", "threeMonths"], "in": "query", "name": "range", "type": "string"}, {"description": "Condition series for market=used", "enum": ["like_new", "minor_scratches", "moderate_scratches", "significant_damage", "psa_10", "psa_9", "psa_8_below", "bgs_10_black", "bgs_10_gold", "bgs_9_5", "bgs_9_below", "ars_10_plus", "ars_10", "ars_9", "ars_8_below", "other_grading_company", "general_not_worn", "general_nearly_unused", "general_no_noticeable_scratches_or_stains", "general_slightly_scratched_or_stains", "general_some_scratches_and_stains", "general_poor_overall_condition"], "in": "query", "name": "condition", "type": "string"}, {"description": "An option ID from this chart; applies to either sneaker market or market=new for other products", "in": "query", "name": "size_id", "type": "string", "x-example": "5373136"}], "path": "/snkrdunk/product/price-chart", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "code", "required": true, "type": "string"}, {"enum": ["used", "new"], "in": "query", "name": "market", "type": "string"}, {"enum": ["all", "oneWeek", "oneMonth", "threeMonths"], "in": "query", "name": "range", "type": "string"}, {"enum": ["like_new", "minor_scratches", "moderate_scratches", "significant_damage", "psa_10", "psa_9", "psa_8_below", "bgs_10_black", "bgs_10_gold", "bgs_9_5", "bgs_9_below", "ars_10_plus", "ars_10", "ars_9", "ars_8_below", "other_grading_company", "general_not_worn", "general_nearly_unused", "general_no_noticeable_scratches_or_stains", "general_slightly_scratched_or_stains", "general_some_scratches_and_stains", "general_poor_overall_condition"], "in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "size_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "snkrdunk-product": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-product", "method": "GET", "params": [{"description": "Product code from search or trading-card lists (SW---91103, a bare trading-card id such as 91103, or a sneaker style code such as IF7380-001)", "in": "query", "name": "code", "required": true, "type": "string", "x-example": "SW---91103"}, {"description": "Pricing market (default global); jp adds Japan-market new sneaker asks in JPY", "enum": ["global", "jp"], "in": "query", "name": "market", "type": "string"}], "path": "/snkrdunk/product", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "code", "required": true, "type": "string"}, {"enum": ["global", "jp"], "in": "query", "name": "market", "type": "string"}], "security": ["ApiKeyAuth"]}, "snkrdunk-product-listings": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-product-listings", "method": "GET", "params": [{"description": "Product code from /snkrdunk/search or /snkrdunk/product", "in": "query", "name": "code", "required": true, "type": "string", "x-example": "SW---91103"}, {"description": "Listing type (default used)", "enum": ["used", "new"], "in": "query", "name": "type", "type": "string"}, {"description": "Used-listing condition", "enum": ["like_new", "minor_scratches", "moderate_scratches", "significant_damage", "psa_10", "psa_9", "psa_8_below", "bgs_10_black", "bgs_10_gold", "bgs_9_5", "bgs_9_below", "ars_10_plus", "ars_10", "ars_9", "ars_8_below", "other_grading_company"], "in": "query", "name": "condition", "type": "string"}, {"description": "Size option id for type=new, from /snkrdunk/product price_options", "in": "query", "name": "size_id", "type": "string", "x-example": "171518991"}, {"description": "Used-listing sort (default latest)", "enum": ["latest", "price_asc"], "in": "query", "name": "sort", "type": "string"}, {"description": "Only used listings still for sale", "in": "query", "name": "on_sale_only", "type": "boolean"}, {"description": "Page number, 1-10000 (default 1)", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}, {"description": "Results per page, 1-100 (default 20)", "in": "query", "maximum": 100, "minimum": 1, "name": "per_page", "type": "integer"}], "path": "/snkrdunk/product/listings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "code", "required": true, "type": "string"}, {"enum": ["used", "new"], "in": "query", "name": "type", "type": "string"}, {"enum": ["like_new", "minor_scratches", "moderate_scratches", "significant_damage", "psa_10", "psa_9", "psa_8_below", "bgs_10_black", "bgs_10_gold", "bgs_9_5", "bgs_9_below", "ars_10_plus", "ars_10", "ars_9", "ars_8_below", "other_grading_company"], "in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "size_id", "type": "string"}, {"enum": ["latest", "price_asc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "on_sale_only", "type": "boolean"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "snkrdunk-product-related": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-product-related", "method": "GET", "params": [{"description": "Trading-card product code", "in": "query", "name": "code", "required": true, "type": "string", "x-example": "SW---910479"}, {"description": "Related product type (default single)", "enum": ["single", "box"], "in": "query", "name": "type", "type": "string"}, {"description": "Page number, 1-10000 (default 1)", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}, {"description": "Results per page, 1-100 (default 20)", "in": "query", "maximum": 100, "minimum": 1, "name": "per_page", "type": "integer"}], "path": "/snkrdunk/product/related", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "code", "required": true, "type": "string"}, {"enum": ["single", "box"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "snkrdunk-sales-history": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-sales-history", "method": "GET", "params": [{"description": "Trading-card or streetwear code (SW---<id>) or sneaker style code (e.g. DH3227-105)", "in": "query", "name": "code", "required": true, "type": "string", "x-example": "SW---91103"}, {"description": "Condition or grade", "enum": ["like_new", "minor_scratches", "moderate_scratches", "significant_damage", "psa_10", "psa_9", "psa_8_below", "bgs_10_black", "bgs_10_gold", "bgs_9_5", "bgs_9_below", "ars_10_plus", "ars_10", "ars_9", "ars_8_below", "other_grading_company", "new_unused", "general_not_worn", "general_nearly_unused", "general_no_noticeable_scratches_or_stains", "general_slightly_scratched_or_stains", "general_some_scratches_and_stains", "general_poor_overall_condition"], "in": "query", "name": "condition", "type": "string"}, {"description": "jp_size_id from product price_options or sneaker size ID from price-chart options", "in": "query", "name": "size_id", "type": "string", "x-example": "5373136"}, {"description": "Page number, 1-10000 (default 1); sneakers only support page 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}, {"description": "Sales per page for used sales, 1-100 (default 20); brand-new boxes always come 20 per page; sneakers support 1-20", "in": "query", "maximum": 100, "minimum": 1, "name": "per_page", "type": "integer"}], "path": "/snkrdunk/product/sales-history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "code", "required": true, "type": "string"}, {"enum": ["like_new", "minor_scratches", "moderate_scratches", "significant_damage", "psa_10", "psa_9", "psa_8_below", "bgs_10_black", "bgs_10_gold", "bgs_9_5", "bgs_9_below", "ars_10_plus", "ars_10", "ars_9", "ars_8_below", "other_grading_company", "new_unused", "general_not_worn", "general_nearly_unused", "general_no_noticeable_scratches_or_stains", "general_slightly_scratched_or_stains", "general_some_scratches_and_stains", "general_poor_overall_condition"], "in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "size_id", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "snkrdunk-search": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-search", "method": "GET", "params": [{"description": "Search keyword (English or Japanese); empty browses by filters", "in": "query", "name": "q", "type": "string", "x-example": "charizard"}, {"description": "Comma-separated brand ids from /snkrdunk/brands", "in": "query", "name": "brand_ids", "type": "string", "x-example": "pokemon"}, {"description": "Comma-separated category ids from /snkrdunk/categories", "in": "query", "name": "category_ids", "type": "string", "x-example": "6/33"}, {"description": "Comma-separated condition keys: brand_new (non-card departments), brand_new_sealed, like_new, minor_scratches, moderate_scratches, significant_damage, psa_10, psa_9, psa_8_below, bgs_10_black, bgs_10_gold, bgs_9_5, bgs_9_below, ars_10_plus, ars_10, ars_9, ars_8_below, other_grading_company", "in": "query", "name": "conditions", "type": "string", "x-example": "psa_10"}, {"description": "Stock filter (default any)", "enum": ["any", "in_stock"], "in": "query", "name": "stock", "type": "string"}, {"description": "Sort (default relevance)", "enum": ["default", "conversion", "registered_at", "launched_at", "favorite_count"], "in": "query", "name": "sort", "type": "string"}, {"description": "Page number, 1-10000 (default 1)", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}, {"description": "Results per page, 1-100 (default 20)", "in": "query", "maximum": 100, "minimum": 1, "name": "per_page", "type": "integer"}], "path": "/snkrdunk/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "brand_ids", "type": "string"}, {"in": "query", "name": "category_ids", "type": "string"}, {"in": "query", "name": "conditions", "type": "string"}, {"enum": ["any", "in_stock"], "in": "query", "name": "stock", "type": "string"}, {"enum": ["default", "conversion", "registered_at", "launched_at", "favorite_count"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "snkrdunk-suggest": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-suggest", "method": "GET", "params": [{"description": "Partial search keyword", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "chari"}, {"description": "Number of suggestions, 1-20 (default 10)", "in": "query", "maximum": 20, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/snkrdunk/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "snkrdunk-trading-cards": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-trading-cards", "method": "GET", "params": [{"description": "Brand id from /snkrdunk/brands", "in": "query", "name": "brand_id", "required": true, "type": "string", "x-example": "pokemon"}, {"description": "Tab: 25 single cards (default), 14 boxes and packs, 0 both", "enum": ["0", "14", "25"], "in": "query", "name": "category_id", "type": "string"}, {"description": "Order (default popular)", "enum": ["popular", "release"], "in": "query", "name": "order", "type": "string"}, {"description": "Page number, 1-10000 (default 1)", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}, {"description": "Results per page, 1-100 (default 20)", "in": "query", "maximum": 100, "minimum": 1, "name": "per_page", "type": "integer"}], "path": "/snkrdunk/trading-cards", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "brand_id", "required": true, "type": "string"}, {"enum": ["0", "14", "25"], "in": "query", "name": "category_id", "type": "string"}, {"enum": ["popular", "release"], "in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "snkrdunk-trading-cards-used": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-trading-cards-used", "method": "GET", "params": [{"description": "Brand id from /snkrdunk/brands", "in": "query", "name": "brand_id", "required": true, "type": "string", "x-example": "pokemon"}, {"description": "Tab: 25 single cards (default), 14 boxes and packs, 0 both", "enum": ["0", "14", "25"], "in": "query", "name": "category_id", "type": "string"}, {"description": "Sort (default latest)", "enum": ["latest", "price_asc"], "in": "query", "name": "sort", "type": "string"}, {"description": "Only listings still for sale", "in": "query", "name": "on_sale_only", "type": "boolean"}, {"description": "Page number, 1-10000 (default 1)", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}, {"description": "Results per page, 1-100 (default 20)", "in": "query", "maximum": 100, "minimum": 1, "name": "per_page", "type": "integer"}], "path": "/snkrdunk/trading-cards/used", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "brand_id", "required": true, "type": "string"}, {"enum": ["0", "14", "25"], "in": "query", "name": "category_id", "type": "string"}, {"enum": ["latest", "price_asc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "on_sale_only", "type": "boolean"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "snkrdunk-used-listing": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-used-listing", "method": "GET", "params": [{"description": "Global used-listing UID from a used listing response", "in": "query", "name": "listing_id", "type": "string", "x-example": "01M9Q08WNRK588AMP4D616A4HC"}, {"description": "Full public SNKRDUNK used-listing URL", "in": "query", "name": "url", "type": "string", "x-example": "https://snkrdunk.com/products/DH3227-105/used/54356362"}], "path": "/snkrdunk/used-listing", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "listing_id", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-snkrdunk-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function brands(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("snkrdunk-brands", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("snkrdunk-categories", $params, $responseType);
    }
    public function filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("snkrdunk-filters", $params, $responseType);
    }
    public function market(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("snkrdunk-market", $params, $responseType);
    }
    public function product(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("snkrdunk-product", $params, $responseType);
    }
    public function product_listings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("snkrdunk-product-listings", $params, $responseType);
    }
    public function price_chart(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("snkrdunk-price-chart", $params, $responseType);
    }
    public function product_related(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("snkrdunk-product-related", $params, $responseType);
    }
    public function sales_history(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("snkrdunk-sales-history", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("snkrdunk-search", $params, $responseType);
    }
    public function suggest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("snkrdunk-suggest", $params, $responseType);
    }
    public function trading_cards(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("snkrdunk-trading-cards", $params, $responseType);
    }
    public function trading_cards_used(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("snkrdunk-trading-cards-used", $params, $responseType);
    }
    public function used_listing(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("snkrdunk-used-listing", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
