from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelSnkrdunkUsedListingResponseDoc = TypedDict('ModelSnkrdunkUsedListingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSnkrdunkUsedListingResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSnkrdunkUsedListingResponse = TypedDict('ModelSnkrdunkUsedListingResponse', {
    'fetched_at': NotRequired[str],
    'listing': NotRequired[ModelSnkrdunkUsedListingDetail],
}, total=False)

ModelSnkrdunkUsedListingDetail = TypedDict('ModelSnkrdunkUsedListingDetail', {
    'condition': NotRequired[str],
    'condition_key': NotRequired[str],
    'description': NotRequired[str],
    'estimated_shipping_days': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'image_urls': NotRequired[list[str]],
    'is_sold': NotRequired[bool],
    'listing_id': NotRequired[str],
    'price': NotRequired[ModelSnkrdunkPrice],
    'product_code': NotRequired[str],
    'product_name': NotRequired[str],
    'shipping_deadline_days': NotRequired[int],
    'size': NotRequired[str],
    'storefront': NotRequired[Literal['global', 'jp']],
    'url': NotRequired[str],
}, total=False)

ModelSnkrdunkPrice = TypedDict('ModelSnkrdunkPrice', {
    'amount': NotRequired[float],
    'currency': NotRequired[str],
    'is_from': NotRequired[bool],
    'symbol': NotRequired[str],
}, total=False)

ModelSnkrdunkUsedTradingCardsResponseDoc = TypedDict('ModelSnkrdunkUsedTradingCardsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSnkrdunkUsedTradingCardsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSnkrdunkUsedTradingCardsResponse = TypedDict('ModelSnkrdunkUsedTradingCardsResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'filters': NotRequired[dict[str, str]],
    'has_more': NotRequired[bool],
    'listings': NotRequired[list[ModelSnkrdunkUsedTradingCard]],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

ModelSnkrdunkUsedTradingCard = TypedDict('ModelSnkrdunkUsedTradingCard', {
    'condition': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'is_new': NotRequired[bool],
    'is_sold': NotRequired[bool],
    'listing_id': NotRequired[int],
    'listing_uid': NotRequired[str],
    'price': NotRequired[ModelSnkrdunkPrice],
    'product_code': NotRequired[str],
    'product_id': NotRequired[int],
    'product_name': NotRequired[str],
    'thumbnail_url': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSnkrdunkTradingCardsResponseDoc = TypedDict('ModelSnkrdunkTradingCardsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSnkrdunkTradingCardsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSnkrdunkTradingCardsResponse = TypedDict('ModelSnkrdunkTradingCardsResponse', {
    'cards': NotRequired[list[ModelSnkrdunkTradingCard]],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'filters': NotRequired[dict[str, str]],
    'has_more': NotRequired[bool],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

ModelSnkrdunkTradingCard = TypedDict('ModelSnkrdunkTradingCard', {
    'below_regular_price': NotRequired[bool],
    'code': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[int],
    'is_new_release': NotRequired[bool],
    'listing_count': NotRequired[int],
    'min_price': NotRequired[ModelSnkrdunkPrice],
    'name': NotRequired[str],
    'offer_count': NotRequired[int],
    'product_number': NotRequired[str],
    'released_at': NotRequired[str],
    'thumbnail_url': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSnkrdunkSuggestResponseDoc = TypedDict('ModelSnkrdunkSuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSnkrdunkSuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSnkrdunkSuggestResponse = TypedDict('ModelSnkrdunkSuggestResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'q': NotRequired[str],
    'suggestions': NotRequired[list[str]],
}, total=False)

ModelSnkrdunkSearchResponseDoc = TypedDict('ModelSnkrdunkSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSnkrdunkSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSnkrdunkSearchResponse = TypedDict('ModelSnkrdunkSearchResponse', {
    'extras': NotRequired[dict[str, Any]],
    'facets': NotRequired[ModelSnkrdunkSearchFacets],
    'fetched_at': NotRequired[str],
    'filters': NotRequired[dict[str, str]],
    'page_info': NotRequired[ModelSnkrdunkPageInfo],
    'products': NotRequired[list[ModelSnkrdunkSearchProduct]],
    'ranking_products': NotRequired[list[ModelSnkrdunkSearchProduct]],
    'ranking_total': NotRequired[int],
    'related_keywords': NotRequired[list[str]],
}, total=False)

ModelSnkrdunkSearchProduct = TypedDict('ModelSnkrdunkSearchProduct', {
    'brand_id': NotRequired[str],
    'category_id': NotRequired[str],
    'condition': NotRequired[str],
    'department': NotRequired[str],
    'display_size': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'is_new': NotRequired[bool],
    'is_sold': NotRequired[bool],
    'is_used': NotRequired[bool],
    'name': NotRequired[str],
    'price': NotRequired[ModelSnkrdunkPrice],
    'product_code': NotRequired[str],
    'product_id': NotRequired[str],
    'result_type': NotRequired[str],
    'thumbnail_url': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSnkrdunkPageInfo = TypedDict('ModelSnkrdunkPageInfo', {
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'total_items': NotRequired[int],
    'total_pages': NotRequired[int],
}, total=False)

ModelSnkrdunkSearchFacets = TypedDict('ModelSnkrdunkSearchFacets', {
    'brands': NotRequired[list[ModelSnkrdunkFacetValue]],
    'categories': NotRequired[list[ModelSnkrdunkFacetValue]],
    'conditions': NotRequired[list[ModelSnkrdunkFacetValue]],
}, total=False)

ModelSnkrdunkFacetValue = TypedDict('ModelSnkrdunkFacetValue', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelSnkrdunkSalesHistoryResponseDoc = TypedDict('ModelSnkrdunkSalesHistoryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSnkrdunkSalesHistoryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSnkrdunkSalesHistoryResponse = TypedDict('ModelSnkrdunkSalesHistoryResponse', {
    'currency': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'filters': NotRequired[dict[str, str]],
    'has_more': NotRequired[bool],
    'min_price': NotRequired[float],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sales': NotRequired[list[ModelSnkrdunkSale]],
}, total=False)

ModelSnkrdunkSale = TypedDict('ModelSnkrdunkSale', {
    'condition': NotRequired[str],
    'condition_key': NotRequired[str],
    'currency': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'price': NotRequired[float],
    'quantity': NotRequired[int],
    'size': NotRequired[str],
    'sold_date': NotRequired[str],
    'sold_text': NotRequired[str],
    'used': NotRequired[bool],
}, total=False)

ModelSnkrdunkRelatedResponseDoc = TypedDict('ModelSnkrdunkRelatedResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSnkrdunkRelatedResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSnkrdunkRelatedResponse = TypedDict('ModelSnkrdunkRelatedResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'filters': NotRequired[dict[str, str]],
    'has_more': NotRequired[bool],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'products': NotRequired[list[ModelSnkrdunkTradingCard]],
}, total=False)

ModelSnkrdunkPriceChartResponseDoc = TypedDict('ModelSnkrdunkPriceChartResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSnkrdunkPriceChartResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSnkrdunkPriceChartResponse = TypedDict('ModelSnkrdunkPriceChartResponse', {
    'currency': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'filters': NotRequired[dict[str, str]],
    'options': NotRequired[list[ModelSnkrdunkChartOption]],
    'points': NotRequired[list[ModelSnkrdunkChartPoint]],
    'ranges': NotRequired[list[ModelSnkrdunkChartRange]],
}, total=False)

ModelSnkrdunkChartRange = TypedDict('ModelSnkrdunkChartRange', {
    'enabled': NotRequired[bool],
    'key': NotRequired[str],
}, total=False)

ModelSnkrdunkChartPoint = TypedDict('ModelSnkrdunkChartPoint', {
    'date': NotRequired[str],
    'price': NotRequired[float],
    'timestamp_ms': NotRequired[int],
}, total=False)

ModelSnkrdunkChartOption = TypedDict('ModelSnkrdunkChartOption', {
    'condition_key': NotRequired[str],
    'id': NotRequired[int],
    'label': NotRequired[str],
}, total=False)

ModelSnkrdunkListingsResponseDoc = TypedDict('ModelSnkrdunkListingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSnkrdunkListingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSnkrdunkListingsResponse = TypedDict('ModelSnkrdunkListingsResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'filters': NotRequired[dict[str, str]],
    'listing_count': NotRequired[int],
    'listings': NotRequired[list[ModelSnkrdunkListing]],
    'page_info': NotRequired[ModelSnkrdunkPageInfo],
    'product_code': NotRequired[str],
    'product_name': NotRequired[str],
}, total=False)

ModelSnkrdunkListing = TypedDict('ModelSnkrdunkListing', {
    'average_shipping_days': NotRequired[int],
    'condition': NotRequired[str],
    'condition_key': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'is_new': NotRequired[bool],
    'is_sold': NotRequired[bool],
    'past_transactions': NotRequired[int],
    'price': NotRequired[ModelSnkrdunkPrice],
    'ship_from': NotRequired[str],
    'size': NotRequired[str],
    'thumbnail_url': NotRequired[str],
    'uid': NotRequired[str],
    'url': NotRequired[str],
    'used': NotRequired[bool],
}, total=False)

ModelSnkrdunkProductResponseDoc = TypedDict('ModelSnkrdunkProductResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSnkrdunkProductResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSnkrdunkProductResponse = TypedDict('ModelSnkrdunkProductResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'product': NotRequired[ModelSnkrdunkProduct],
}, total=False)

ModelSnkrdunkProduct = TypedDict('ModelSnkrdunkProduct', {
    'apparel_id': NotRequired[int],
    'brands': NotRequired[list[ModelSnkrdunkProductBrand]],
    'categories': NotRequired[list[ModelSnkrdunkProductCategory]],
    'caution_note': NotRequired[str],
    'code': NotRequired[str],
    'department': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[int],
    'image_urls': NotRequired[list[str]],
    'is_new': NotRequired[bool],
    'japan_market': NotRequired[ModelSnkrdunkJapanMarket],
    'min_price': NotRequired[ModelSnkrdunkPrice],
    'model': NotRequired[ModelSnkrdunkProductModel],
    'name': NotRequired[str],
    'price_options': NotRequired[ModelSnkrdunkPriceOptions],
    'product_number': NotRequired[str],
    'released_at': NotRequired[str],
    'thumbnail_url': NotRequired[str],
    'url': NotRequired[str],
    'variations': NotRequired[list[ModelSnkrdunkVariation]],
}, total=False)

ModelSnkrdunkVariation = TypedDict('ModelSnkrdunkVariation', {
    'code': NotRequired[str],
    'department': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'thumbnail_url': NotRequired[str],
}, total=False)

ModelSnkrdunkPriceOptions = TypedDict('ModelSnkrdunkPriceOptions', {
    'extras': NotRequired[dict[str, Any]],
    'listing_count': NotRequired[int],
    'listing_count_plus': NotRequired[bool],
    'min_price': NotRequired[ModelSnkrdunkPrice],
    'options': NotRequired[list[ModelSnkrdunkPriceOption]],
    'shipping_fee': NotRequired[ModelSnkrdunkPrice],
    'shipping_fee_discounted': NotRequired[ModelSnkrdunkPrice],
    'type': NotRequired[str],
}, total=False)

ModelSnkrdunkPriceOption = TypedDict('ModelSnkrdunkPriceOption', {
    'condition_key': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'jp_size_id': NotRequired[int],
    'listing_count': NotRequired[int],
    'listing_count_plus': NotRequired[bool],
    'min_price': NotRequired[ModelSnkrdunkPrice],
    'name': NotRequired[str],
    'shipping_fee': NotRequired[ModelSnkrdunkPrice],
}, total=False)

ModelSnkrdunkProductModel = TypedDict('ModelSnkrdunkProductModel', {
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelSnkrdunkJapanMarket = TypedDict('ModelSnkrdunkJapanMarket', {
    'currency': NotRequired[str],
    'sizes': NotRequired[list[ModelSnkrdunkJapanAsk]],
}, total=False)

ModelSnkrdunkJapanAsk = TypedDict('ModelSnkrdunkJapanAsk', {
    'extras': NotRequired[dict[str, Any]],
    'listing_count': NotRequired[int],
    'min_price': NotRequired[int],
    'size': NotRequired[str],
    'variant_id': NotRequired[int],
}, total=False)

ModelSnkrdunkProductCategory = TypedDict('ModelSnkrdunkProductCategory', {
    'name': NotRequired[str],
    'path': NotRequired[str],
    'search_category_id': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSnkrdunkProductBrand = TypedDict('ModelSnkrdunkProductBrand', {
    'id': NotRequired[str],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelSnkrdunkMarketResponseDoc = TypedDict('ModelSnkrdunkMarketResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSnkrdunkMarketResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSnkrdunkMarketResponse = TypedDict('ModelSnkrdunkMarketResponse', {
    'country': NotRequired[str],
    'currency': NotRequired[str],
    'department': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'has_more': NotRequired[bool],
    'items': NotRequired[list[ModelSnkrdunkMarketItem]],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelSnkrdunkMarketItem = TypedDict('ModelSnkrdunkMarketItem', {
    'below_regular_price': NotRequired[bool],
    'code': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'is_new_release': NotRequired[bool],
    'listing_count': NotRequired[int],
    'listing_count_plus': NotRequired[bool],
    'min_price': NotRequired[ModelSnkrdunkPrice],
    'min_price_format': NotRequired[str],
    'name': NotRequired[str],
    'offer_count': NotRequired[int],
    'offer_count_plus': NotRequired[bool],
    'product_number': NotRequired[str],
    'released_at': NotRequired[str],
    'thumbnail_url': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSnkrdunkFiltersResponseDoc = TypedDict('ModelSnkrdunkFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSnkrdunkFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSnkrdunkFiltersResponse = TypedDict('ModelSnkrdunkFiltersResponse', {
    'chart_markets': NotRequired[list[str]],
    'chart_ranges': NotRequired[list[str]],
    'conditions': NotRequired[list[ModelSnkrdunkCondition]],
    'currencies': NotRequired[list[str]],
    'graded_conditions': NotRequired[list[str]],
    'list_max_per_page': NotRequired[int],
    'listing_types': NotRequired[list[str]],
    'market_currencies': NotRequired[list[str]],
    'market_departments': NotRequired[list[ModelSnkrdunkMarketDepartment]],
    'market_per_page': NotRequired[int],
    'product_markets': NotRequired[list[str]],
    'related_types': NotRequired[list[str]],
    'search_max_per_page': NotRequired[int],
    'search_sorts': NotRequired[list[str]],
    'search_stocks': NotRequired[list[str]],
    'sneaker_sale_conditions': NotRequired[list[str]],
    'suggest_max_limit': NotRequired[int],
    'trading_card_categories': NotRequired[list[ModelSnkrdunkTradingCardCategory]],
    'trading_card_orders': NotRequired[list[str]],
    'used_sort_types': NotRequired[list[str]],
    'verified': NotRequired[str],
}, total=False)

ModelSnkrdunkTradingCardCategory = TypedDict('ModelSnkrdunkTradingCardCategory', {
    'id': NotRequired[int],
    'name': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelSnkrdunkMarketDepartment = TypedDict('ModelSnkrdunkMarketDepartment', {
    'department': NotRequired[str],
    'types': NotRequired[list[str]],
}, total=False)

ModelSnkrdunkCondition = TypedDict('ModelSnkrdunkCondition', {
    'jp_id': NotRequired[int],
    'jp_label': NotRequired[str],
    'key': NotRequired[str],
    'label': NotRequired[str],
}, total=False)

ModelSnkrdunkCategoriesResponseDoc = TypedDict('ModelSnkrdunkCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSnkrdunkCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSnkrdunkCategoriesResponse = TypedDict('ModelSnkrdunkCategoriesResponse', {
    'categories': NotRequired[list[ModelSnkrdunkCategory]],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'q': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSnkrdunkCategory = TypedDict('ModelSnkrdunkCategory', {
    'depth': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'parent_id': NotRequired[str],
    'path': NotRequired[str],
}, total=False)

ModelSnkrdunkBrandsResponseDoc = TypedDict('ModelSnkrdunkBrandsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSnkrdunkBrandsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSnkrdunkBrandsResponse = TypedDict('ModelSnkrdunkBrandsResponse', {
    'brands': NotRequired[list[ModelSnkrdunkBrand]],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'q': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSnkrdunkBrand = TypedDict('ModelSnkrdunkBrand', {
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

SnkrdunkBrandsResponse = ModelSnkrdunkBrandsResponseDoc
SnkrdunkBrandsParams = TypedDict('SnkrdunkBrandsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
}, total=False)

SnkrdunkCategoriesResponse = ModelSnkrdunkCategoriesResponseDoc
SnkrdunkCategoriesParams = TypedDict('SnkrdunkCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
}, total=False)

SnkrdunkFiltersResponse = ModelSnkrdunkFiltersResponseDoc
SnkrdunkFiltersParams = TypedDict('SnkrdunkFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SnkrdunkMarketResponse = ModelSnkrdunkMarketResponseDoc
SnkrdunkMarketParams = TypedDict('SnkrdunkMarketParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'department': NotRequired[Literal['sneakers', 'streetwear', 'trading-cards']],
    'type': NotRequired[Literal['hottest', 'underRetail', 'newDrop', 'priceDown', 'releaseCalendar', 'all']],
    'currency': NotRequired[Literal['USD', 'JPY', 'SGD', 'AUD', 'NZD', 'HKD', 'KRW', 'THB', 'CAD']],
    'country': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

SnkrdunkProductResponse = ModelSnkrdunkProductResponseDoc
SnkrdunkProductParams = TypedDict('SnkrdunkProductParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'code': Required[str],
    'market': NotRequired[Literal['global', 'jp']],
}, total=False)

SnkrdunkProductListingsResponse = ModelSnkrdunkListingsResponseDoc
SnkrdunkProductListingsParams = TypedDict('SnkrdunkProductListingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'code': Required[str],
    'type': NotRequired[Literal['used', 'new']],
    'condition': NotRequired[Literal['like_new', 'minor_scratches', 'moderate_scratches', 'significant_damage', 'psa_10', 'psa_9', 'psa_8_below', 'bgs_10_black', 'bgs_10_gold', 'bgs_9_5', 'bgs_9_below', 'ars_10_plus', 'ars_10', 'ars_9', 'ars_8_below', 'other_grading_company']],
    'size_id': NotRequired[str],
    'sort': NotRequired[Literal['latest', 'price_asc']],
    'on_sale_only': NotRequired[bool],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkPriceChartResponse = ModelSnkrdunkPriceChartResponseDoc
SnkrdunkPriceChartParams = TypedDict('SnkrdunkPriceChartParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'code': Required[str],
    'market': NotRequired[Literal['used', 'new']],
    'range': NotRequired[Literal['all', 'oneWeek', 'oneMonth', 'threeMonths']],
    'condition': NotRequired[Literal['like_new', 'minor_scratches', 'moderate_scratches', 'significant_damage', 'psa_10', 'psa_9', 'psa_8_below', 'bgs_10_black', 'bgs_10_gold', 'bgs_9_5', 'bgs_9_below', 'ars_10_plus', 'ars_10', 'ars_9', 'ars_8_below', 'other_grading_company', 'general_not_worn', 'general_nearly_unused', 'general_no_noticeable_scratches_or_stains', 'general_slightly_scratched_or_stains', 'general_some_scratches_and_stains', 'general_poor_overall_condition']],
    'size_id': NotRequired[str],
}, total=False)

SnkrdunkProductRelatedResponse = ModelSnkrdunkRelatedResponseDoc
SnkrdunkProductRelatedParams = TypedDict('SnkrdunkProductRelatedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'code': Required[str],
    'type': NotRequired[Literal['single', 'box']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkSalesHistoryResponse = ModelSnkrdunkSalesHistoryResponseDoc
SnkrdunkSalesHistoryParams = TypedDict('SnkrdunkSalesHistoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'code': Required[str],
    'condition': NotRequired[Literal['like_new', 'minor_scratches', 'moderate_scratches', 'significant_damage', 'psa_10', 'psa_9', 'psa_8_below', 'bgs_10_black', 'bgs_10_gold', 'bgs_9_5', 'bgs_9_below', 'ars_10_plus', 'ars_10', 'ars_9', 'ars_8_below', 'other_grading_company', 'new_unused', 'general_not_worn', 'general_nearly_unused', 'general_no_noticeable_scratches_or_stains', 'general_slightly_scratched_or_stains', 'general_some_scratches_and_stains', 'general_poor_overall_condition']],
    'size_id': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkSearchResponse = ModelSnkrdunkSearchResponseDoc
SnkrdunkSearchParams = TypedDict('SnkrdunkSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'brand_ids': NotRequired[str],
    'category_ids': NotRequired[str],
    'conditions': NotRequired[str],
    'stock': NotRequired[Literal['any', 'in_stock']],
    'sort': NotRequired[Literal['default', 'conversion', 'registered_at', 'launched_at', 'favorite_count']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkSuggestResponse = ModelSnkrdunkSuggestResponseDoc
SnkrdunkSuggestParams = TypedDict('SnkrdunkSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

SnkrdunkTradingCardsResponse = ModelSnkrdunkTradingCardsResponseDoc
SnkrdunkTradingCardsParams = TypedDict('SnkrdunkTradingCardsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'brand_id': Required[str],
    'category_id': NotRequired[Literal['0', '14', '25']],
    'order': NotRequired[Literal['popular', 'release']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkTradingCardsUsedResponse = ModelSnkrdunkUsedTradingCardsResponseDoc
SnkrdunkTradingCardsUsedParams = TypedDict('SnkrdunkTradingCardsUsedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'brand_id': Required[str],
    'category_id': NotRequired[Literal['0', '14', '25']],
    'sort': NotRequired[Literal['latest', 'price_asc']],
    'on_sale_only': NotRequired[bool],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkUsedListingResponse = ModelSnkrdunkUsedListingResponseDoc
SnkrdunkUsedListingParams = TypedDict('SnkrdunkUsedListingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'listing_id': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

class SnkrdunkGroup:
    @overload
    def brands(self, **params: Unpack[SnkrdunkBrandsStreamParams]) -> BinaryIO: ...
    @overload
    def brands(self, **params: Unpack[SnkrdunkBrandsTextResponseParams]) -> str: ...
    @overload
    def brands(self, **params: Unpack[SnkrdunkBrandsDefaultParams]) -> SnkrdunkBrandsResponse: ...
    @overload
    def categories(self, **params: Unpack[SnkrdunkCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[SnkrdunkCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[SnkrdunkCategoriesDefaultParams]) -> SnkrdunkCategoriesResponse: ...
    @overload
    def filters(self, **params: Unpack[SnkrdunkFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[SnkrdunkFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[SnkrdunkFiltersDefaultParams]) -> SnkrdunkFiltersResponse: ...
    @overload
    def market(self, **params: Unpack[SnkrdunkMarketStreamParams]) -> BinaryIO: ...
    @overload
    def market(self, **params: Unpack[SnkrdunkMarketTextResponseParams]) -> str: ...
    @overload
    def market(self, **params: Unpack[SnkrdunkMarketDefaultParams]) -> SnkrdunkMarketResponse: ...
    @overload
    def product(self, **params: Unpack[SnkrdunkProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[SnkrdunkProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[SnkrdunkProductDefaultParams]) -> SnkrdunkProductResponse: ...
    @overload
    def product_listings(self, **params: Unpack[SnkrdunkProductListingsStreamParams]) -> BinaryIO: ...
    @overload
    def product_listings(self, **params: Unpack[SnkrdunkProductListingsTextResponseParams]) -> str: ...
    @overload
    def product_listings(self, **params: Unpack[SnkrdunkProductListingsDefaultParams]) -> SnkrdunkProductListingsResponse: ...
    @overload
    def price_chart(self, **params: Unpack[SnkrdunkPriceChartStreamParams]) -> BinaryIO: ...
    @overload
    def price_chart(self, **params: Unpack[SnkrdunkPriceChartTextResponseParams]) -> str: ...
    @overload
    def price_chart(self, **params: Unpack[SnkrdunkPriceChartDefaultParams]) -> SnkrdunkPriceChartResponse: ...
    @overload
    def product_related(self, **params: Unpack[SnkrdunkProductRelatedStreamParams]) -> BinaryIO: ...
    @overload
    def product_related(self, **params: Unpack[SnkrdunkProductRelatedTextResponseParams]) -> str: ...
    @overload
    def product_related(self, **params: Unpack[SnkrdunkProductRelatedDefaultParams]) -> SnkrdunkProductRelatedResponse: ...
    @overload
    def sales_history(self, **params: Unpack[SnkrdunkSalesHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def sales_history(self, **params: Unpack[SnkrdunkSalesHistoryTextResponseParams]) -> str: ...
    @overload
    def sales_history(self, **params: Unpack[SnkrdunkSalesHistoryDefaultParams]) -> SnkrdunkSalesHistoryResponse: ...
    @overload
    def search(self, **params: Unpack[SnkrdunkSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[SnkrdunkSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[SnkrdunkSearchDefaultParams]) -> SnkrdunkSearchResponse: ...
    @overload
    def suggest(self, **params: Unpack[SnkrdunkSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[SnkrdunkSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[SnkrdunkSuggestDefaultParams]) -> SnkrdunkSuggestResponse: ...
    @overload
    def trading_cards(self, **params: Unpack[SnkrdunkTradingCardsStreamParams]) -> BinaryIO: ...
    @overload
    def trading_cards(self, **params: Unpack[SnkrdunkTradingCardsTextResponseParams]) -> str: ...
    @overload
    def trading_cards(self, **params: Unpack[SnkrdunkTradingCardsDefaultParams]) -> SnkrdunkTradingCardsResponse: ...
    @overload
    def trading_cards_used(self, **params: Unpack[SnkrdunkTradingCardsUsedStreamParams]) -> BinaryIO: ...
    @overload
    def trading_cards_used(self, **params: Unpack[SnkrdunkTradingCardsUsedTextResponseParams]) -> str: ...
    @overload
    def trading_cards_used(self, **params: Unpack[SnkrdunkTradingCardsUsedDefaultParams]) -> SnkrdunkTradingCardsUsedResponse: ...
    @overload
    def used_listing(self, **params: Unpack[SnkrdunkUsedListingStreamParams]) -> BinaryIO: ...
    @overload
    def used_listing(self, **params: Unpack[SnkrdunkUsedListingTextResponseParams]) -> str: ...
    @overload
    def used_listing(self, **params: Unpack[SnkrdunkUsedListingDefaultParams]) -> SnkrdunkUsedListingResponse: ...

OperationId = Literal[
    'snkrdunk-brands',
    'snkrdunk-categories',
    'snkrdunk-filters',
    'snkrdunk-market',
    'snkrdunk-product',
    'snkrdunk-product-listings',
    'snkrdunk-price-chart',
    'snkrdunk-product-related',
    'snkrdunk-sales-history',
    'snkrdunk-search',
    'snkrdunk-suggest',
    'snkrdunk-trading-cards',
    'snkrdunk-trading-cards-used',
    'snkrdunk-used-listing',
]

class CrawloraClient:
    snkrdunk: SnkrdunkGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['snkrdunk-brands'],
        params: SnkrdunkBrandsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkBrandsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['snkrdunk-categories'],
        params: SnkrdunkCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['snkrdunk-filters'],
        params: SnkrdunkFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['snkrdunk-market'],
        params: SnkrdunkMarketParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkMarketResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['snkrdunk-product'],
        params: SnkrdunkProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkProductResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['snkrdunk-product-listings'],
        params: SnkrdunkProductListingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkProductListingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['snkrdunk-price-chart'],
        params: SnkrdunkPriceChartParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkPriceChartResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['snkrdunk-product-related'],
        params: SnkrdunkProductRelatedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkProductRelatedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['snkrdunk-sales-history'],
        params: SnkrdunkSalesHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkSalesHistoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['snkrdunk-search'],
        params: SnkrdunkSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['snkrdunk-suggest'],
        params: SnkrdunkSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['snkrdunk-trading-cards'],
        params: SnkrdunkTradingCardsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkTradingCardsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['snkrdunk-trading-cards-used'],
        params: SnkrdunkTradingCardsUsedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkTradingCardsUsedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['snkrdunk-used-listing'],
        params: SnkrdunkUsedListingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkUsedListingResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['snkrdunk-brands'],
        params: SnkrdunkBrandsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkBrandsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['snkrdunk-categories'],
        params: SnkrdunkCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['snkrdunk-filters'],
        params: SnkrdunkFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['snkrdunk-market'],
        params: SnkrdunkMarketParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkMarketResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['snkrdunk-product'],
        params: SnkrdunkProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkProductResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['snkrdunk-product-listings'],
        params: SnkrdunkProductListingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkProductListingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['snkrdunk-price-chart'],
        params: SnkrdunkPriceChartParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkPriceChartResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['snkrdunk-product-related'],
        params: SnkrdunkProductRelatedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkProductRelatedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['snkrdunk-sales-history'],
        params: SnkrdunkSalesHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkSalesHistoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['snkrdunk-search'],
        params: SnkrdunkSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['snkrdunk-suggest'],
        params: SnkrdunkSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['snkrdunk-trading-cards'],
        params: SnkrdunkTradingCardsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkTradingCardsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['snkrdunk-trading-cards-used'],
        params: SnkrdunkTradingCardsUsedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkTradingCardsUsedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['snkrdunk-used-listing'],
        params: SnkrdunkUsedListingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SnkrdunkUsedListingResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class SNKRDUNKClient(CrawloraClient):
    def __enter__(self) -> SNKRDUNKClient: ...
    @overload
    def brands(self, **params: Unpack[SnkrdunkBrandsStreamParams]) -> BinaryIO: ...
    @overload
    def brands(self, **params: Unpack[SnkrdunkBrandsTextResponseParams]) -> str: ...
    @overload
    def brands(self, **params: Unpack[SnkrdunkBrandsDefaultParams]) -> SnkrdunkBrandsResponse: ...
    @overload
    def categories(self, **params: Unpack[SnkrdunkCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[SnkrdunkCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[SnkrdunkCategoriesDefaultParams]) -> SnkrdunkCategoriesResponse: ...
    @overload
    def filters(self, **params: Unpack[SnkrdunkFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[SnkrdunkFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[SnkrdunkFiltersDefaultParams]) -> SnkrdunkFiltersResponse: ...
    @overload
    def market(self, **params: Unpack[SnkrdunkMarketStreamParams]) -> BinaryIO: ...
    @overload
    def market(self, **params: Unpack[SnkrdunkMarketTextResponseParams]) -> str: ...
    @overload
    def market(self, **params: Unpack[SnkrdunkMarketDefaultParams]) -> SnkrdunkMarketResponse: ...
    @overload
    def product(self, **params: Unpack[SnkrdunkProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[SnkrdunkProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[SnkrdunkProductDefaultParams]) -> SnkrdunkProductResponse: ...
    @overload
    def product_listings(self, **params: Unpack[SnkrdunkProductListingsStreamParams]) -> BinaryIO: ...
    @overload
    def product_listings(self, **params: Unpack[SnkrdunkProductListingsTextResponseParams]) -> str: ...
    @overload
    def product_listings(self, **params: Unpack[SnkrdunkProductListingsDefaultParams]) -> SnkrdunkProductListingsResponse: ...
    @overload
    def price_chart(self, **params: Unpack[SnkrdunkPriceChartStreamParams]) -> BinaryIO: ...
    @overload
    def price_chart(self, **params: Unpack[SnkrdunkPriceChartTextResponseParams]) -> str: ...
    @overload
    def price_chart(self, **params: Unpack[SnkrdunkPriceChartDefaultParams]) -> SnkrdunkPriceChartResponse: ...
    @overload
    def product_related(self, **params: Unpack[SnkrdunkProductRelatedStreamParams]) -> BinaryIO: ...
    @overload
    def product_related(self, **params: Unpack[SnkrdunkProductRelatedTextResponseParams]) -> str: ...
    @overload
    def product_related(self, **params: Unpack[SnkrdunkProductRelatedDefaultParams]) -> SnkrdunkProductRelatedResponse: ...
    @overload
    def sales_history(self, **params: Unpack[SnkrdunkSalesHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def sales_history(self, **params: Unpack[SnkrdunkSalesHistoryTextResponseParams]) -> str: ...
    @overload
    def sales_history(self, **params: Unpack[SnkrdunkSalesHistoryDefaultParams]) -> SnkrdunkSalesHistoryResponse: ...
    @overload
    def search(self, **params: Unpack[SnkrdunkSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[SnkrdunkSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[SnkrdunkSearchDefaultParams]) -> SnkrdunkSearchResponse: ...
    @overload
    def suggest(self, **params: Unpack[SnkrdunkSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[SnkrdunkSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[SnkrdunkSuggestDefaultParams]) -> SnkrdunkSuggestResponse: ...
    @overload
    def trading_cards(self, **params: Unpack[SnkrdunkTradingCardsStreamParams]) -> BinaryIO: ...
    @overload
    def trading_cards(self, **params: Unpack[SnkrdunkTradingCardsTextResponseParams]) -> str: ...
    @overload
    def trading_cards(self, **params: Unpack[SnkrdunkTradingCardsDefaultParams]) -> SnkrdunkTradingCardsResponse: ...
    @overload
    def trading_cards_used(self, **params: Unpack[SnkrdunkTradingCardsUsedStreamParams]) -> BinaryIO: ...
    @overload
    def trading_cards_used(self, **params: Unpack[SnkrdunkTradingCardsUsedTextResponseParams]) -> str: ...
    @overload
    def trading_cards_used(self, **params: Unpack[SnkrdunkTradingCardsUsedDefaultParams]) -> SnkrdunkTradingCardsUsedResponse: ...
    @overload
    def used_listing(self, **params: Unpack[SnkrdunkUsedListingStreamParams]) -> BinaryIO: ...
    @overload
    def used_listing(self, **params: Unpack[SnkrdunkUsedListingTextResponseParams]) -> str: ...
    @overload
    def used_listing(self, **params: Unpack[SnkrdunkUsedListingDefaultParams]) -> SnkrdunkUsedListingResponse: ...

class AsyncSNKRDUNKClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncSNKRDUNKClient: ...
    snkrdunk: _AsyncSnkrdunkGroup
    @overload
    async def brands(self, **params: Unpack[SnkrdunkBrandsStreamParams]) -> BinaryIO: ...
    @overload
    async def brands(self, **params: Unpack[SnkrdunkBrandsTextResponseParams]) -> str: ...
    @overload
    async def brands(self, **params: Unpack[SnkrdunkBrandsDefaultParams]) -> SnkrdunkBrandsResponse: ...
    @overload
    async def categories(self, **params: Unpack[SnkrdunkCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[SnkrdunkCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[SnkrdunkCategoriesDefaultParams]) -> SnkrdunkCategoriesResponse: ...
    @overload
    async def filters(self, **params: Unpack[SnkrdunkFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[SnkrdunkFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[SnkrdunkFiltersDefaultParams]) -> SnkrdunkFiltersResponse: ...
    @overload
    async def market(self, **params: Unpack[SnkrdunkMarketStreamParams]) -> BinaryIO: ...
    @overload
    async def market(self, **params: Unpack[SnkrdunkMarketTextResponseParams]) -> str: ...
    @overload
    async def market(self, **params: Unpack[SnkrdunkMarketDefaultParams]) -> SnkrdunkMarketResponse: ...
    @overload
    async def product(self, **params: Unpack[SnkrdunkProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[SnkrdunkProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[SnkrdunkProductDefaultParams]) -> SnkrdunkProductResponse: ...
    @overload
    async def product_listings(self, **params: Unpack[SnkrdunkProductListingsStreamParams]) -> BinaryIO: ...
    @overload
    async def product_listings(self, **params: Unpack[SnkrdunkProductListingsTextResponseParams]) -> str: ...
    @overload
    async def product_listings(self, **params: Unpack[SnkrdunkProductListingsDefaultParams]) -> SnkrdunkProductListingsResponse: ...
    @overload
    async def price_chart(self, **params: Unpack[SnkrdunkPriceChartStreamParams]) -> BinaryIO: ...
    @overload
    async def price_chart(self, **params: Unpack[SnkrdunkPriceChartTextResponseParams]) -> str: ...
    @overload
    async def price_chart(self, **params: Unpack[SnkrdunkPriceChartDefaultParams]) -> SnkrdunkPriceChartResponse: ...
    @overload
    async def product_related(self, **params: Unpack[SnkrdunkProductRelatedStreamParams]) -> BinaryIO: ...
    @overload
    async def product_related(self, **params: Unpack[SnkrdunkProductRelatedTextResponseParams]) -> str: ...
    @overload
    async def product_related(self, **params: Unpack[SnkrdunkProductRelatedDefaultParams]) -> SnkrdunkProductRelatedResponse: ...
    @overload
    async def sales_history(self, **params: Unpack[SnkrdunkSalesHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def sales_history(self, **params: Unpack[SnkrdunkSalesHistoryTextResponseParams]) -> str: ...
    @overload
    async def sales_history(self, **params: Unpack[SnkrdunkSalesHistoryDefaultParams]) -> SnkrdunkSalesHistoryResponse: ...
    @overload
    async def search(self, **params: Unpack[SnkrdunkSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[SnkrdunkSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[SnkrdunkSearchDefaultParams]) -> SnkrdunkSearchResponse: ...
    @overload
    async def suggest(self, **params: Unpack[SnkrdunkSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[SnkrdunkSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[SnkrdunkSuggestDefaultParams]) -> SnkrdunkSuggestResponse: ...
    @overload
    async def trading_cards(self, **params: Unpack[SnkrdunkTradingCardsStreamParams]) -> BinaryIO: ...
    @overload
    async def trading_cards(self, **params: Unpack[SnkrdunkTradingCardsTextResponseParams]) -> str: ...
    @overload
    async def trading_cards(self, **params: Unpack[SnkrdunkTradingCardsDefaultParams]) -> SnkrdunkTradingCardsResponse: ...
    @overload
    async def trading_cards_used(self, **params: Unpack[SnkrdunkTradingCardsUsedStreamParams]) -> BinaryIO: ...
    @overload
    async def trading_cards_used(self, **params: Unpack[SnkrdunkTradingCardsUsedTextResponseParams]) -> str: ...
    @overload
    async def trading_cards_used(self, **params: Unpack[SnkrdunkTradingCardsUsedDefaultParams]) -> SnkrdunkTradingCardsUsedResponse: ...
    @overload
    async def used_listing(self, **params: Unpack[SnkrdunkUsedListingStreamParams]) -> BinaryIO: ...
    @overload
    async def used_listing(self, **params: Unpack[SnkrdunkUsedListingTextResponseParams]) -> str: ...
    @overload
    async def used_listing(self, **params: Unpack[SnkrdunkUsedListingDefaultParams]) -> SnkrdunkUsedListingResponse: ...

class _AsyncSnkrdunkGroup:
    @overload
    async def brands(self, **params: Unpack[SnkrdunkBrandsStreamParams]) -> BinaryIO: ...
    @overload
    async def brands(self, **params: Unpack[SnkrdunkBrandsTextResponseParams]) -> str: ...
    @overload
    async def brands(self, **params: Unpack[SnkrdunkBrandsDefaultParams]) -> SnkrdunkBrandsResponse: ...
    @overload
    async def categories(self, **params: Unpack[SnkrdunkCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[SnkrdunkCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[SnkrdunkCategoriesDefaultParams]) -> SnkrdunkCategoriesResponse: ...
    @overload
    async def filters(self, **params: Unpack[SnkrdunkFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[SnkrdunkFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[SnkrdunkFiltersDefaultParams]) -> SnkrdunkFiltersResponse: ...
    @overload
    async def market(self, **params: Unpack[SnkrdunkMarketStreamParams]) -> BinaryIO: ...
    @overload
    async def market(self, **params: Unpack[SnkrdunkMarketTextResponseParams]) -> str: ...
    @overload
    async def market(self, **params: Unpack[SnkrdunkMarketDefaultParams]) -> SnkrdunkMarketResponse: ...
    @overload
    async def product(self, **params: Unpack[SnkrdunkProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[SnkrdunkProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[SnkrdunkProductDefaultParams]) -> SnkrdunkProductResponse: ...
    @overload
    async def product_listings(self, **params: Unpack[SnkrdunkProductListingsStreamParams]) -> BinaryIO: ...
    @overload
    async def product_listings(self, **params: Unpack[SnkrdunkProductListingsTextResponseParams]) -> str: ...
    @overload
    async def product_listings(self, **params: Unpack[SnkrdunkProductListingsDefaultParams]) -> SnkrdunkProductListingsResponse: ...
    @overload
    async def price_chart(self, **params: Unpack[SnkrdunkPriceChartStreamParams]) -> BinaryIO: ...
    @overload
    async def price_chart(self, **params: Unpack[SnkrdunkPriceChartTextResponseParams]) -> str: ...
    @overload
    async def price_chart(self, **params: Unpack[SnkrdunkPriceChartDefaultParams]) -> SnkrdunkPriceChartResponse: ...
    @overload
    async def product_related(self, **params: Unpack[SnkrdunkProductRelatedStreamParams]) -> BinaryIO: ...
    @overload
    async def product_related(self, **params: Unpack[SnkrdunkProductRelatedTextResponseParams]) -> str: ...
    @overload
    async def product_related(self, **params: Unpack[SnkrdunkProductRelatedDefaultParams]) -> SnkrdunkProductRelatedResponse: ...
    @overload
    async def sales_history(self, **params: Unpack[SnkrdunkSalesHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def sales_history(self, **params: Unpack[SnkrdunkSalesHistoryTextResponseParams]) -> str: ...
    @overload
    async def sales_history(self, **params: Unpack[SnkrdunkSalesHistoryDefaultParams]) -> SnkrdunkSalesHistoryResponse: ...
    @overload
    async def search(self, **params: Unpack[SnkrdunkSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[SnkrdunkSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[SnkrdunkSearchDefaultParams]) -> SnkrdunkSearchResponse: ...
    @overload
    async def suggest(self, **params: Unpack[SnkrdunkSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[SnkrdunkSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[SnkrdunkSuggestDefaultParams]) -> SnkrdunkSuggestResponse: ...
    @overload
    async def trading_cards(self, **params: Unpack[SnkrdunkTradingCardsStreamParams]) -> BinaryIO: ...
    @overload
    async def trading_cards(self, **params: Unpack[SnkrdunkTradingCardsTextResponseParams]) -> str: ...
    @overload
    async def trading_cards(self, **params: Unpack[SnkrdunkTradingCardsDefaultParams]) -> SnkrdunkTradingCardsResponse: ...
    @overload
    async def trading_cards_used(self, **params: Unpack[SnkrdunkTradingCardsUsedStreamParams]) -> BinaryIO: ...
    @overload
    async def trading_cards_used(self, **params: Unpack[SnkrdunkTradingCardsUsedTextResponseParams]) -> str: ...
    @overload
    async def trading_cards_used(self, **params: Unpack[SnkrdunkTradingCardsUsedDefaultParams]) -> SnkrdunkTradingCardsUsedResponse: ...
    @overload
    async def used_listing(self, **params: Unpack[SnkrdunkUsedListingStreamParams]) -> BinaryIO: ...
    @overload
    async def used_listing(self, **params: Unpack[SnkrdunkUsedListingTextResponseParams]) -> str: ...
    @overload
    async def used_listing(self, **params: Unpack[SnkrdunkUsedListingDefaultParams]) -> SnkrdunkUsedListingResponse: ...

SnkrdunkBrandsDefaultParams = TypedDict('SnkrdunkBrandsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
}, total=False)

SnkrdunkBrandsTextResponseParams = TypedDict('SnkrdunkBrandsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
}, total=False)

SnkrdunkBrandsStreamParams = TypedDict('SnkrdunkBrandsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
}, total=False)

SnkrdunkCategoriesDefaultParams = TypedDict('SnkrdunkCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
}, total=False)

SnkrdunkCategoriesTextResponseParams = TypedDict('SnkrdunkCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
}, total=False)

SnkrdunkCategoriesStreamParams = TypedDict('SnkrdunkCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
}, total=False)

SnkrdunkFiltersDefaultParams = TypedDict('SnkrdunkFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SnkrdunkFiltersTextResponseParams = TypedDict('SnkrdunkFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SnkrdunkFiltersStreamParams = TypedDict('SnkrdunkFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SnkrdunkMarketDefaultParams = TypedDict('SnkrdunkMarketDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'department': NotRequired[Literal['sneakers', 'streetwear', 'trading-cards']],
    'type': NotRequired[Literal['hottest', 'underRetail', 'newDrop', 'priceDown', 'releaseCalendar', 'all']],
    'currency': NotRequired[Literal['USD', 'JPY', 'SGD', 'AUD', 'NZD', 'HKD', 'KRW', 'THB', 'CAD']],
    'country': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

SnkrdunkMarketTextResponseParams = TypedDict('SnkrdunkMarketTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'department': NotRequired[Literal['sneakers', 'streetwear', 'trading-cards']],
    'type': NotRequired[Literal['hottest', 'underRetail', 'newDrop', 'priceDown', 'releaseCalendar', 'all']],
    'currency': NotRequired[Literal['USD', 'JPY', 'SGD', 'AUD', 'NZD', 'HKD', 'KRW', 'THB', 'CAD']],
    'country': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

SnkrdunkMarketStreamParams = TypedDict('SnkrdunkMarketStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'department': NotRequired[Literal['sneakers', 'streetwear', 'trading-cards']],
    'type': NotRequired[Literal['hottest', 'underRetail', 'newDrop', 'priceDown', 'releaseCalendar', 'all']],
    'currency': NotRequired[Literal['USD', 'JPY', 'SGD', 'AUD', 'NZD', 'HKD', 'KRW', 'THB', 'CAD']],
    'country': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

SnkrdunkProductDefaultParams = TypedDict('SnkrdunkProductDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'code': Required[str],
    'market': NotRequired[Literal['global', 'jp']],
}, total=False)

SnkrdunkProductTextResponseParams = TypedDict('SnkrdunkProductTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'code': Required[str],
    'market': NotRequired[Literal['global', 'jp']],
}, total=False)

SnkrdunkProductStreamParams = TypedDict('SnkrdunkProductStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'code': Required[str],
    'market': NotRequired[Literal['global', 'jp']],
}, total=False)

SnkrdunkProductListingsDefaultParams = TypedDict('SnkrdunkProductListingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'code': Required[str],
    'type': NotRequired[Literal['used', 'new']],
    'condition': NotRequired[Literal['like_new', 'minor_scratches', 'moderate_scratches', 'significant_damage', 'psa_10', 'psa_9', 'psa_8_below', 'bgs_10_black', 'bgs_10_gold', 'bgs_9_5', 'bgs_9_below', 'ars_10_plus', 'ars_10', 'ars_9', 'ars_8_below', 'other_grading_company']],
    'size_id': NotRequired[str],
    'sort': NotRequired[Literal['latest', 'price_asc']],
    'on_sale_only': NotRequired[bool],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkProductListingsTextResponseParams = TypedDict('SnkrdunkProductListingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'code': Required[str],
    'type': NotRequired[Literal['used', 'new']],
    'condition': NotRequired[Literal['like_new', 'minor_scratches', 'moderate_scratches', 'significant_damage', 'psa_10', 'psa_9', 'psa_8_below', 'bgs_10_black', 'bgs_10_gold', 'bgs_9_5', 'bgs_9_below', 'ars_10_plus', 'ars_10', 'ars_9', 'ars_8_below', 'other_grading_company']],
    'size_id': NotRequired[str],
    'sort': NotRequired[Literal['latest', 'price_asc']],
    'on_sale_only': NotRequired[bool],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkProductListingsStreamParams = TypedDict('SnkrdunkProductListingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'code': Required[str],
    'type': NotRequired[Literal['used', 'new']],
    'condition': NotRequired[Literal['like_new', 'minor_scratches', 'moderate_scratches', 'significant_damage', 'psa_10', 'psa_9', 'psa_8_below', 'bgs_10_black', 'bgs_10_gold', 'bgs_9_5', 'bgs_9_below', 'ars_10_plus', 'ars_10', 'ars_9', 'ars_8_below', 'other_grading_company']],
    'size_id': NotRequired[str],
    'sort': NotRequired[Literal['latest', 'price_asc']],
    'on_sale_only': NotRequired[bool],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkPriceChartDefaultParams = TypedDict('SnkrdunkPriceChartDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'code': Required[str],
    'market': NotRequired[Literal['used', 'new']],
    'range': NotRequired[Literal['all', 'oneWeek', 'oneMonth', 'threeMonths']],
    'condition': NotRequired[Literal['like_new', 'minor_scratches', 'moderate_scratches', 'significant_damage', 'psa_10', 'psa_9', 'psa_8_below', 'bgs_10_black', 'bgs_10_gold', 'bgs_9_5', 'bgs_9_below', 'ars_10_plus', 'ars_10', 'ars_9', 'ars_8_below', 'other_grading_company', 'general_not_worn', 'general_nearly_unused', 'general_no_noticeable_scratches_or_stains', 'general_slightly_scratched_or_stains', 'general_some_scratches_and_stains', 'general_poor_overall_condition']],
    'size_id': NotRequired[str],
}, total=False)

SnkrdunkPriceChartTextResponseParams = TypedDict('SnkrdunkPriceChartTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'code': Required[str],
    'market': NotRequired[Literal['used', 'new']],
    'range': NotRequired[Literal['all', 'oneWeek', 'oneMonth', 'threeMonths']],
    'condition': NotRequired[Literal['like_new', 'minor_scratches', 'moderate_scratches', 'significant_damage', 'psa_10', 'psa_9', 'psa_8_below', 'bgs_10_black', 'bgs_10_gold', 'bgs_9_5', 'bgs_9_below', 'ars_10_plus', 'ars_10', 'ars_9', 'ars_8_below', 'other_grading_company', 'general_not_worn', 'general_nearly_unused', 'general_no_noticeable_scratches_or_stains', 'general_slightly_scratched_or_stains', 'general_some_scratches_and_stains', 'general_poor_overall_condition']],
    'size_id': NotRequired[str],
}, total=False)

SnkrdunkPriceChartStreamParams = TypedDict('SnkrdunkPriceChartStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'code': Required[str],
    'market': NotRequired[Literal['used', 'new']],
    'range': NotRequired[Literal['all', 'oneWeek', 'oneMonth', 'threeMonths']],
    'condition': NotRequired[Literal['like_new', 'minor_scratches', 'moderate_scratches', 'significant_damage', 'psa_10', 'psa_9', 'psa_8_below', 'bgs_10_black', 'bgs_10_gold', 'bgs_9_5', 'bgs_9_below', 'ars_10_plus', 'ars_10', 'ars_9', 'ars_8_below', 'other_grading_company', 'general_not_worn', 'general_nearly_unused', 'general_no_noticeable_scratches_or_stains', 'general_slightly_scratched_or_stains', 'general_some_scratches_and_stains', 'general_poor_overall_condition']],
    'size_id': NotRequired[str],
}, total=False)

SnkrdunkProductRelatedDefaultParams = TypedDict('SnkrdunkProductRelatedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'code': Required[str],
    'type': NotRequired[Literal['single', 'box']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkProductRelatedTextResponseParams = TypedDict('SnkrdunkProductRelatedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'code': Required[str],
    'type': NotRequired[Literal['single', 'box']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkProductRelatedStreamParams = TypedDict('SnkrdunkProductRelatedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'code': Required[str],
    'type': NotRequired[Literal['single', 'box']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkSalesHistoryDefaultParams = TypedDict('SnkrdunkSalesHistoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'code': Required[str],
    'condition': NotRequired[Literal['like_new', 'minor_scratches', 'moderate_scratches', 'significant_damage', 'psa_10', 'psa_9', 'psa_8_below', 'bgs_10_black', 'bgs_10_gold', 'bgs_9_5', 'bgs_9_below', 'ars_10_plus', 'ars_10', 'ars_9', 'ars_8_below', 'other_grading_company', 'new_unused', 'general_not_worn', 'general_nearly_unused', 'general_no_noticeable_scratches_or_stains', 'general_slightly_scratched_or_stains', 'general_some_scratches_and_stains', 'general_poor_overall_condition']],
    'size_id': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkSalesHistoryTextResponseParams = TypedDict('SnkrdunkSalesHistoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'code': Required[str],
    'condition': NotRequired[Literal['like_new', 'minor_scratches', 'moderate_scratches', 'significant_damage', 'psa_10', 'psa_9', 'psa_8_below', 'bgs_10_black', 'bgs_10_gold', 'bgs_9_5', 'bgs_9_below', 'ars_10_plus', 'ars_10', 'ars_9', 'ars_8_below', 'other_grading_company', 'new_unused', 'general_not_worn', 'general_nearly_unused', 'general_no_noticeable_scratches_or_stains', 'general_slightly_scratched_or_stains', 'general_some_scratches_and_stains', 'general_poor_overall_condition']],
    'size_id': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkSalesHistoryStreamParams = TypedDict('SnkrdunkSalesHistoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'code': Required[str],
    'condition': NotRequired[Literal['like_new', 'minor_scratches', 'moderate_scratches', 'significant_damage', 'psa_10', 'psa_9', 'psa_8_below', 'bgs_10_black', 'bgs_10_gold', 'bgs_9_5', 'bgs_9_below', 'ars_10_plus', 'ars_10', 'ars_9', 'ars_8_below', 'other_grading_company', 'new_unused', 'general_not_worn', 'general_nearly_unused', 'general_no_noticeable_scratches_or_stains', 'general_slightly_scratched_or_stains', 'general_some_scratches_and_stains', 'general_poor_overall_condition']],
    'size_id': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkSearchDefaultParams = TypedDict('SnkrdunkSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'brand_ids': NotRequired[str],
    'category_ids': NotRequired[str],
    'conditions': NotRequired[str],
    'stock': NotRequired[Literal['any', 'in_stock']],
    'sort': NotRequired[Literal['default', 'conversion', 'registered_at', 'launched_at', 'favorite_count']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkSearchTextResponseParams = TypedDict('SnkrdunkSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'brand_ids': NotRequired[str],
    'category_ids': NotRequired[str],
    'conditions': NotRequired[str],
    'stock': NotRequired[Literal['any', 'in_stock']],
    'sort': NotRequired[Literal['default', 'conversion', 'registered_at', 'launched_at', 'favorite_count']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkSearchStreamParams = TypedDict('SnkrdunkSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'brand_ids': NotRequired[str],
    'category_ids': NotRequired[str],
    'conditions': NotRequired[str],
    'stock': NotRequired[Literal['any', 'in_stock']],
    'sort': NotRequired[Literal['default', 'conversion', 'registered_at', 'launched_at', 'favorite_count']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkSuggestDefaultParams = TypedDict('SnkrdunkSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

SnkrdunkSuggestTextResponseParams = TypedDict('SnkrdunkSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

SnkrdunkSuggestStreamParams = TypedDict('SnkrdunkSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

SnkrdunkTradingCardsDefaultParams = TypedDict('SnkrdunkTradingCardsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'brand_id': Required[str],
    'category_id': NotRequired[Literal['0', '14', '25']],
    'order': NotRequired[Literal['popular', 'release']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkTradingCardsTextResponseParams = TypedDict('SnkrdunkTradingCardsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'brand_id': Required[str],
    'category_id': NotRequired[Literal['0', '14', '25']],
    'order': NotRequired[Literal['popular', 'release']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkTradingCardsStreamParams = TypedDict('SnkrdunkTradingCardsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'brand_id': Required[str],
    'category_id': NotRequired[Literal['0', '14', '25']],
    'order': NotRequired[Literal['popular', 'release']],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkTradingCardsUsedDefaultParams = TypedDict('SnkrdunkTradingCardsUsedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'brand_id': Required[str],
    'category_id': NotRequired[Literal['0', '14', '25']],
    'sort': NotRequired[Literal['latest', 'price_asc']],
    'on_sale_only': NotRequired[bool],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkTradingCardsUsedTextResponseParams = TypedDict('SnkrdunkTradingCardsUsedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'brand_id': Required[str],
    'category_id': NotRequired[Literal['0', '14', '25']],
    'sort': NotRequired[Literal['latest', 'price_asc']],
    'on_sale_only': NotRequired[bool],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkTradingCardsUsedStreamParams = TypedDict('SnkrdunkTradingCardsUsedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'brand_id': Required[str],
    'category_id': NotRequired[Literal['0', '14', '25']],
    'sort': NotRequired[Literal['latest', 'price_asc']],
    'on_sale_only': NotRequired[bool],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

SnkrdunkUsedListingDefaultParams = TypedDict('SnkrdunkUsedListingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'listing_id': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

SnkrdunkUsedListingTextResponseParams = TypedDict('SnkrdunkUsedListingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'listing_id': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

SnkrdunkUsedListingStreamParams = TypedDict('SnkrdunkUsedListingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'listing_id': NotRequired[str],
    'url': NotRequired[str],
}, total=False)
