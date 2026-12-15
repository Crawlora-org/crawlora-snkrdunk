package net.crawlora.snkrdunk;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the SNKRDUNK endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 14;
    public static final List<String> OPERATION_IDS = List.of(
            "snkrdunk-brands",
            "snkrdunk-categories",
            "snkrdunk-filters",
            "snkrdunk-market",
            "snkrdunk-price-chart",
            "snkrdunk-product",
            "snkrdunk-product-listings",
            "snkrdunk-product-related",
            "snkrdunk-sales-history",
            "snkrdunk-search",
            "snkrdunk-suggest",
            "snkrdunk-trading-cards",
            "snkrdunk-trading-cards-used",
            "snkrdunk-used-listing"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("snkrdunk-brands", new Operation("snkrdunk-brands", "GET", "/snkrdunk/brands", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("snkrdunk-categories", new Operation("snkrdunk-categories", "GET", "/snkrdunk/categories", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("snkrdunk-filters", new Operation("snkrdunk-filters", "GET", "/snkrdunk/filters", Map.of(), List.of("application/json")));
        operations.put("snkrdunk-market", new Operation("snkrdunk-market", "GET", "/snkrdunk/market", Map.ofEntries(Map.entry("department", new Param("department", "query", false, "string", List.of("sneakers", "streetwear", "trading-cards"), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("hottest", "underRetail", "newDrop", "priceDown", "releaseCalendar", "all"), "csv")), Map.entry("currency", new Param("currency", "query", false, "string", List.of("USD", "JPY", "SGD", "AUD", "NZD", "HKD", "KRW", "THB", "CAD"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("snkrdunk-product", new Operation("snkrdunk-product", "GET", "/snkrdunk/product", Map.ofEntries(Map.entry("code", new Param("code", "query", true, "string", List.of(), "csv")), Map.entry("market", new Param("market", "query", false, "string", List.of("global", "jp"), "csv"))), List.of("application/json")));
        operations.put("snkrdunk-product-listings", new Operation("snkrdunk-product-listings", "GET", "/snkrdunk/product/listings", Map.ofEntries(Map.entry("code", new Param("code", "query", true, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("used", "new"), "csv")), Map.entry("condition", new Param("condition", "query", false, "string", List.of("like_new", "minor_scratches", "moderate_scratches", "significant_damage", "psa_10", "psa_9", "psa_8_below", "bgs_10_black", "bgs_10_gold", "bgs_9_5", "bgs_9_below", "ars_10_plus", "ars_10", "ars_9", "ars_8_below", "other_grading_company"), "csv")), Map.entry("size_id", new Param("size_id", "query", false, "string", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("latest", "price_asc"), "csv")), Map.entry("on_sale_only", new Param("on_sale_only", "query", false, "boolean", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("snkrdunk-price-chart", new Operation("snkrdunk-price-chart", "GET", "/snkrdunk/product/price-chart", Map.ofEntries(Map.entry("code", new Param("code", "query", true, "string", List.of(), "csv")), Map.entry("market", new Param("market", "query", false, "string", List.of("used", "new"), "csv")), Map.entry("range", new Param("range", "query", false, "string", List.of("all", "oneWeek", "oneMonth", "threeMonths"), "csv")), Map.entry("condition", new Param("condition", "query", false, "string", List.of("like_new", "minor_scratches", "moderate_scratches", "significant_damage", "psa_10", "psa_9", "psa_8_below", "bgs_10_black", "bgs_10_gold", "bgs_9_5", "bgs_9_below", "ars_10_plus", "ars_10", "ars_9", "ars_8_below", "other_grading_company", "general_not_worn", "general_nearly_unused", "general_no_noticeable_scratches_or_stains", "general_slightly_scratched_or_stains", "general_some_scratches_and_stains", "general_poor_overall_condition"), "csv")), Map.entry("size_id", new Param("size_id", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("snkrdunk-product-related", new Operation("snkrdunk-product-related", "GET", "/snkrdunk/product/related", Map.ofEntries(Map.entry("code", new Param("code", "query", true, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("single", "box"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("snkrdunk-sales-history", new Operation("snkrdunk-sales-history", "GET", "/snkrdunk/product/sales-history", Map.ofEntries(Map.entry("code", new Param("code", "query", true, "string", List.of(), "csv")), Map.entry("condition", new Param("condition", "query", false, "string", List.of("like_new", "minor_scratches", "moderate_scratches", "significant_damage", "psa_10", "psa_9", "psa_8_below", "bgs_10_black", "bgs_10_gold", "bgs_9_5", "bgs_9_below", "ars_10_plus", "ars_10", "ars_9", "ars_8_below", "other_grading_company", "new_unused", "general_not_worn", "general_nearly_unused", "general_no_noticeable_scratches_or_stains", "general_slightly_scratched_or_stains", "general_some_scratches_and_stains", "general_poor_overall_condition"), "csv")), Map.entry("size_id", new Param("size_id", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("snkrdunk-search", new Operation("snkrdunk-search", "GET", "/snkrdunk/search", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("brand_ids", new Param("brand_ids", "query", false, "string", List.of(), "csv")), Map.entry("category_ids", new Param("category_ids", "query", false, "string", List.of(), "csv")), Map.entry("conditions", new Param("conditions", "query", false, "string", List.of(), "csv")), Map.entry("stock", new Param("stock", "query", false, "string", List.of("any", "in_stock"), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("default", "conversion", "registered_at", "launched_at", "favorite_count"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("snkrdunk-suggest", new Operation("snkrdunk-suggest", "GET", "/snkrdunk/suggest", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("snkrdunk-trading-cards", new Operation("snkrdunk-trading-cards", "GET", "/snkrdunk/trading-cards", Map.ofEntries(Map.entry("brand_id", new Param("brand_id", "query", true, "string", List.of(), "csv")), Map.entry("category_id", new Param("category_id", "query", false, "string", List.of("0", "14", "25"), "csv")), Map.entry("order", new Param("order", "query", false, "string", List.of("popular", "release"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("snkrdunk-trading-cards-used", new Operation("snkrdunk-trading-cards-used", "GET", "/snkrdunk/trading-cards/used", Map.ofEntries(Map.entry("brand_id", new Param("brand_id", "query", true, "string", List.of(), "csv")), Map.entry("category_id", new Param("category_id", "query", false, "string", List.of("0", "14", "25"), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("latest", "price_asc"), "csv")), Map.entry("on_sale_only", new Param("on_sale_only", "query", false, "boolean", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("snkrdunk-used-listing", new Operation("snkrdunk-used-listing", "GET", "/snkrdunk/used-listing", Map.ofEntries(Map.entry("listing_id", new Param("listing_id", "query", false, "string", List.of(), "csv")), Map.entry("url", new Param("url", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown SNKRDUNK operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object brands(Map<String, ?> params) { return request("snkrdunk-brands", params); }
    public Object categories(Map<String, ?> params) { return request("snkrdunk-categories", params); }
    public Object filters(Map<String, ?> params) { return request("snkrdunk-filters", params); }
    public Object market(Map<String, ?> params) { return request("snkrdunk-market", params); }
    public Object product(Map<String, ?> params) { return request("snkrdunk-product", params); }
    public Object productListings(Map<String, ?> params) { return request("snkrdunk-product-listings", params); }
    public Object priceChart(Map<String, ?> params) { return request("snkrdunk-price-chart", params); }
    public Object productRelated(Map<String, ?> params) { return request("snkrdunk-product-related", params); }
    public Object salesHistory(Map<String, ?> params) { return request("snkrdunk-sales-history", params); }
    public Object search(Map<String, ?> params) { return request("snkrdunk-search", params); }
    public Object suggest(Map<String, ?> params) { return request("snkrdunk-suggest", params); }
    public Object tradingCards(Map<String, ?> params) { return request("snkrdunk-trading-cards", params); }
    public Object tradingCardsUsed(Map<String, ?> params) { return request("snkrdunk-trading-cards-used", params); }
    public Object usedListing(Map<String, ?> params) { return request("snkrdunk-used-listing", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
