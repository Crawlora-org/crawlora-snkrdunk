require "json"
require "net/http"
require "uri"

module Crawlora
  module Snkrdunk
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"snkrdunk-brands": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-brands", "method": "GET", "params": [{"description": "Optional keyword that narrows the brand list", "in": "query", "name": "q", "type": "string", "x-example": "pokemon"}], "path": "/snkrdunk/brands", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}], "security": ["ApiKeyAuth"]}, "snkrdunk-categories": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-categories", "method": "GET", "params": [{"description": "Optional keyword that narrows the category list", "in": "query", "name": "q", "type": "string", "x-example": "card"}], "path": "/snkrdunk/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}], "security": ["ApiKeyAuth"]}, "snkrdunk-filters": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-filters", "method": "GET", "params": [], "path": "/snkrdunk/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "snkrdunk-market": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-market", "method": "GET", "params": [{"description": "Department (default sneakers)", "enum": ["sneakers", "streetwear", "trading-cards"], "in": "query", "name": "department", "type": "string"}, {"description": "Feed (default hottest); streetwear has no underRetail or priceDown", "enum": ["hottest", "underRetail", "newDrop", "priceDown", "releaseCalendar", "all"], "in": "query", "name": "type", "type": "string"}, {"description": "Price currency (default: the storefront region currency)", "enum": ["USD", "JPY", "SGD", "AUD", "NZD", "HKD", "KRW", "THB", "CAD"], "in": "query", "name": "currency", "type": "string"}, {"description": "Two-letter destination country; adds that country's shipping to every price", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"description": "Page number, 1-10000 (default 1); the feed is fixed at 12 rows per page", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/snkrdunk/market", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["sneakers", "streetwear", "trading-cards"], "in": "query", "name": "department", "type": "string"}, {"enum": ["hottest", "underRetail", "newDrop", "priceDown", "releaseCalendar", "all"], "in": "query", "name": "type", "type": "string"}, {"enum": ["USD", "JPY", "SGD", "AUD", "NZD", "HKD", "KRW", "THB", "CAD"], "in": "query", "name": "currency", "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "snkrdunk-price-chart": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-price-chart", "method": "GET", "params": [{"description": "Trading-card or streetwear code (SW---<id>) or sneaker style code (e.g. DH3227-105)", "in": "query", "name": "code", "required": true, "type": "string", "x-example": "SW---91103"}, {"description": "Chart market (default used)", "enum": ["used", "new"], "in": "query", "name": "market", "type": "string"}, {"description": "Date range (default all)", "enum": ["all", "oneWeek", "oneMonth", "threeMonths"], "in": "query", "name": "range", "type": "string"}, {"description": "Condition series for market=used", "enum": ["like_new", "minor_scratches", "moderate_scratches", "significant_damage", "psa_10", "psa_9", "psa_8_below", "bgs_10_black", "bgs_10_gold", "bgs_9_5", "bgs_9_below", "ars_10_plus", "ars_10", "ars_9", "ars_8_below", "other_grading_company", "general_not_worn", "general_nearly_unused", "general_no_noticeable_scratches_or_stains", "general_slightly_scratched_or_stains", "general_some_scratches_and_stains", "general_poor_overall_condition"], "in": "query", "name": "condition", "type": "string"}, {"description": "An option ID from this chart; applies to either sneaker market or market=new for other products", "in": "query", "name": "size_id", "type": "string", "x-example": "5373136"}], "path": "/snkrdunk/product/price-chart", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "code", "required": true, "type": "string"}, {"enum": ["used", "new"], "in": "query", "name": "market", "type": "string"}, {"enum": ["all", "oneWeek", "oneMonth", "threeMonths"], "in": "query", "name": "range", "type": "string"}, {"enum": ["like_new", "minor_scratches", "moderate_scratches", "significant_damage", "psa_10", "psa_9", "psa_8_below", "bgs_10_black", "bgs_10_gold", "bgs_9_5", "bgs_9_below", "ars_10_plus", "ars_10", "ars_9", "ars_8_below", "other_grading_company", "general_not_worn", "general_nearly_unused", "general_no_noticeable_scratches_or_stains", "general_slightly_scratched_or_stains", "general_some_scratches_and_stains", "general_poor_overall_condition"], "in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "size_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "snkrdunk-product": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-product", "method": "GET", "params": [{"description": "Product code from search or trading-card lists (SW---91103, a bare trading-card id such as 91103, or a sneaker style code such as IF7380-001)", "in": "query", "name": "code", "required": true, "type": "string", "x-example": "SW---91103"}, {"description": "Pricing market (default global); jp adds Japan-market new sneaker asks in JPY", "enum": ["global", "jp"], "in": "query", "name": "market", "type": "string"}], "path": "/snkrdunk/product", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "code", "required": true, "type": "string"}, {"enum": ["global", "jp"], "in": "query", "name": "market", "type": "string"}], "security": ["ApiKeyAuth"]}, "snkrdunk-product-listings": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-product-listings", "method": "GET", "params": [{"description": "Product code from /snkrdunk/search or /snkrdunk/product", "in": "query", "name": "code", "required": true, "type": "string", "x-example": "SW---91103"}, {"description": "Listing type (default used)", "enum": ["used", "new"], "in": "query", "name": "type", "type": "string"}, {"description": "Used-listing condition", "enum": ["like_new", "minor_scratches", "moderate_scratches", "significant_damage", "psa_10", "psa_9", "psa_8_below", "bgs_10_black", "bgs_10_gold", "bgs_9_5", "bgs_9_below", "ars_10_plus", "ars_10", "ars_9", "ars_8_below", "other_grading_company"], "in": "query", "name": "condition", "type": "string"}, {"description": "Size option id for type=new, from /snkrdunk/product price_options", "in": "query", "name": "size_id", "type": "string", "x-example": "171518991"}, {"description": "Used-listing sort (default latest)", "enum": ["latest", "price_asc"], "in": "query", "name": "sort", "type": "string"}, {"description": "Only used listings still for sale", "in": "query", "name": "on_sale_only", "type": "boolean"}, {"description": "Page number, 1-10000 (default 1)", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}, {"description": "Results per page, 1-100 (default 20)", "in": "query", "maximum": 100, "minimum": 1, "name": "per_page", "type": "integer"}], "path": "/snkrdunk/product/listings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "code", "required": true, "type": "string"}, {"enum": ["used", "new"], "in": "query", "name": "type", "type": "string"}, {"enum": ["like_new", "minor_scratches", "moderate_scratches", "significant_damage", "psa_10", "psa_9", "psa_8_below", "bgs_10_black", "bgs_10_gold", "bgs_9_5", "bgs_9_below", "ars_10_plus", "ars_10", "ars_9", "ars_8_below", "other_grading_company"], "in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "size_id", "type": "string"}, {"enum": ["latest", "price_asc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "on_sale_only", "type": "boolean"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "snkrdunk-product-related": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-product-related", "method": "GET", "params": [{"description": "Trading-card product code", "in": "query", "name": "code", "required": true, "type": "string", "x-example": "SW---910479"}, {"description": "Related product type (default single)", "enum": ["single", "box"], "in": "query", "name": "type", "type": "string"}, {"description": "Page number, 1-10000 (default 1)", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}, {"description": "Results per page, 1-100 (default 20)", "in": "query", "maximum": 100, "minimum": 1, "name": "per_page", "type": "integer"}], "path": "/snkrdunk/product/related", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "code", "required": true, "type": "string"}, {"enum": ["single", "box"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "snkrdunk-sales-history": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-sales-history", "method": "GET", "params": [{"description": "Trading-card or streetwear code (SW---<id>) or sneaker style code (e.g. DH3227-105)", "in": "query", "name": "code", "required": true, "type": "string", "x-example": "SW---91103"}, {"description": "Condition or grade", "enum": ["like_new", "minor_scratches", "moderate_scratches", "significant_damage", "psa_10", "psa_9", "psa_8_below", "bgs_10_black", "bgs_10_gold", "bgs_9_5", "bgs_9_below", "ars_10_plus", "ars_10", "ars_9", "ars_8_below", "other_grading_company", "new_unused", "general_not_worn", "general_nearly_unused", "general_no_noticeable_scratches_or_stains", "general_slightly_scratched_or_stains", "general_some_scratches_and_stains", "general_poor_overall_condition"], "in": "query", "name": "condition", "type": "string"}, {"description": "jp_size_id from product price_options or sneaker size ID from price-chart options", "in": "query", "name": "size_id", "type": "string", "x-example": "5373136"}, {"description": "Page number, 1-10000 (default 1); sneakers only support page 1", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}, {"description": "Sales per page for used sales, 1-100 (default 20); brand-new boxes always come 20 per page; sneakers support 1-20", "in": "query", "maximum": 100, "minimum": 1, "name": "per_page", "type": "integer"}], "path": "/snkrdunk/product/sales-history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "code", "required": true, "type": "string"}, {"enum": ["like_new", "minor_scratches", "moderate_scratches", "significant_damage", "psa_10", "psa_9", "psa_8_below", "bgs_10_black", "bgs_10_gold", "bgs_9_5", "bgs_9_below", "ars_10_plus", "ars_10", "ars_9", "ars_8_below", "other_grading_company", "new_unused", "general_not_worn", "general_nearly_unused", "general_no_noticeable_scratches_or_stains", "general_slightly_scratched_or_stains", "general_some_scratches_and_stains", "general_poor_overall_condition"], "in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "size_id", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "snkrdunk-search": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-search", "method": "GET", "params": [{"description": "Search keyword (English or Japanese); empty browses by filters", "in": "query", "name": "q", "type": "string", "x-example": "charizard"}, {"description": "Comma-separated brand ids from /snkrdunk/brands", "in": "query", "name": "brand_ids", "type": "string", "x-example": "pokemon"}, {"description": "Comma-separated category ids from /snkrdunk/categories", "in": "query", "name": "category_ids", "type": "string", "x-example": "6/33"}, {"description": "Comma-separated condition keys: brand_new (non-card departments), brand_new_sealed, like_new, minor_scratches, moderate_scratches, significant_damage, psa_10, psa_9, psa_8_below, bgs_10_black, bgs_10_gold, bgs_9_5, bgs_9_below, ars_10_plus, ars_10, ars_9, ars_8_below, other_grading_company", "in": "query", "name": "conditions", "type": "string", "x-example": "psa_10"}, {"description": "Stock filter (default any)", "enum": ["any", "in_stock"], "in": "query", "name": "stock", "type": "string"}, {"description": "Sort (default relevance)", "enum": ["default", "conversion", "registered_at", "launched_at", "favorite_count"], "in": "query", "name": "sort", "type": "string"}, {"description": "Page number, 1-10000 (default 1)", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}, {"description": "Results per page, 1-100 (default 20)", "in": "query", "maximum": 100, "minimum": 1, "name": "per_page", "type": "integer"}], "path": "/snkrdunk/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "brand_ids", "type": "string"}, {"in": "query", "name": "category_ids", "type": "string"}, {"in": "query", "name": "conditions", "type": "string"}, {"enum": ["any", "in_stock"], "in": "query", "name": "stock", "type": "string"}, {"enum": ["default", "conversion", "registered_at", "launched_at", "favorite_count"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "snkrdunk-suggest": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-suggest", "method": "GET", "params": [{"description": "Partial search keyword", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "chari"}, {"description": "Number of suggestions, 1-20 (default 10)", "in": "query", "maximum": 20, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/snkrdunk/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "snkrdunk-trading-cards": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-trading-cards", "method": "GET", "params": [{"description": "Brand id from /snkrdunk/brands", "in": "query", "name": "brand_id", "required": true, "type": "string", "x-example": "pokemon"}, {"description": "Tab: 25 single cards (default), 14 boxes and packs, 0 both", "enum": ["0", "14", "25"], "in": "query", "name": "category_id", "type": "string"}, {"description": "Order (default popular)", "enum": ["popular", "release"], "in": "query", "name": "order", "type": "string"}, {"description": "Page number, 1-10000 (default 1)", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}, {"description": "Results per page, 1-100 (default 20)", "in": "query", "maximum": 100, "minimum": 1, "name": "per_page", "type": "integer"}], "path": "/snkrdunk/trading-cards", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "brand_id", "required": true, "type": "string"}, {"enum": ["0", "14", "25"], "in": "query", "name": "category_id", "type": "string"}, {"enum": ["popular", "release"], "in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "snkrdunk-trading-cards-used": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-trading-cards-used", "method": "GET", "params": [{"description": "Brand id from /snkrdunk/brands", "in": "query", "name": "brand_id", "required": true, "type": "string", "x-example": "pokemon"}, {"description": "Tab: 25 single cards (default), 14 boxes and packs, 0 both", "enum": ["0", "14", "25"], "in": "query", "name": "category_id", "type": "string"}, {"description": "Sort (default latest)", "enum": ["latest", "price_asc"], "in": "query", "name": "sort", "type": "string"}, {"description": "Only listings still for sale", "in": "query", "name": "on_sale_only", "type": "boolean"}, {"description": "Page number, 1-10000 (default 1)", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}, {"description": "Results per page, 1-100 (default 20)", "in": "query", "maximum": 100, "minimum": 1, "name": "per_page", "type": "integer"}], "path": "/snkrdunk/trading-cards/used", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "brand_id", "required": true, "type": "string"}, {"enum": ["0", "14", "25"], "in": "query", "name": "category_id", "type": "string"}, {"enum": ["latest", "price_asc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "on_sale_only", "type": "boolean"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "snkrdunk-used-listing": {"bodyParam": null, "bodyRequired": false, "id": "snkrdunk-used-listing", "method": "GET", "params": [{"description": "Global used-listing UID from a used listing response", "in": "query", "name": "listing_id", "type": "string", "x-example": "01M9Q08WNRK588AMP4D616A4HC"}, {"description": "Full public SNKRDUNK used-listing URL", "in": "query", "name": "url", "type": "string", "x-example": "https://snkrdunk.com/products/DH3227-105/used/54356362"}], "path": "/snkrdunk/used-listing", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "listing_id", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["snkrdunk-brands", "snkrdunk-categories", "snkrdunk-filters", "snkrdunk-market", "snkrdunk-price-chart", "snkrdunk-product", "snkrdunk-product-listings", "snkrdunk-product-related", "snkrdunk-sales-history", "snkrdunk-search", "snkrdunk-suggest", "snkrdunk-trading-cards", "snkrdunk-trading-cards-used", "snkrdunk-used-listing"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-snkrdunk-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('brands') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('snkrdunk-brands', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('snkrdunk-categories', params, response_type: response_type)
      end
      define_method('filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('snkrdunk-filters', params, response_type: response_type)
      end
      define_method('market') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('snkrdunk-market', params, response_type: response_type)
      end
      define_method('product') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('snkrdunk-product', params, response_type: response_type)
      end
      define_method('product_listings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('snkrdunk-product-listings', params, response_type: response_type)
      end
      define_method('price_chart') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('snkrdunk-price-chart', params, response_type: response_type)
      end
      define_method('product_related') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('snkrdunk-product-related', params, response_type: response_type)
      end
      define_method('sales_history') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('snkrdunk-sales-history', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('snkrdunk-search', params, response_type: response_type)
      end
      define_method('suggest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('snkrdunk-suggest', params, response_type: response_type)
      end
      define_method('trading_cards') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('snkrdunk-trading-cards', params, response_type: response_type)
      end
      define_method('trading_cards_used') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('snkrdunk-trading-cards-used', params, response_type: response_type)
      end
      define_method('used_listing') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('snkrdunk-used-listing', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
