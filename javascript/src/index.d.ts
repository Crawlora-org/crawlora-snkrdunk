import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class SNKRDUNKClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  brands(params?: OperationParamsMap["snkrdunk-brands"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params?: OperationParamsMap["snkrdunk-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  filters(params?: OperationParamsMap["snkrdunk-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  market(params?: OperationParamsMap["snkrdunk-market"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  product(params: OperationParamsMap["snkrdunk-product"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  productListings(params: OperationParamsMap["snkrdunk-product-listings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  priceChart(params: OperationParamsMap["snkrdunk-price-chart"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  productRelated(params: OperationParamsMap["snkrdunk-product-related"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  salesHistory(params: OperationParamsMap["snkrdunk-sales-history"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params?: OperationParamsMap["snkrdunk-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  suggest(params: OperationParamsMap["snkrdunk-suggest"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tradingCards(params: OperationParamsMap["snkrdunk-trading-cards"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tradingCardsUsed(params: OperationParamsMap["snkrdunk-trading-cards-used"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  usedListing(params?: OperationParamsMap["snkrdunk-used-listing"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  brands(params?: OperationParamsMap["snkrdunk-brands"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params?: OperationParamsMap["snkrdunk-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  filters(params?: OperationParamsMap["snkrdunk-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  market(params?: OperationParamsMap["snkrdunk-market"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  product(params: OperationParamsMap["snkrdunk-product"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  productListings(params: OperationParamsMap["snkrdunk-product-listings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  priceChart(params: OperationParamsMap["snkrdunk-price-chart"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  productRelated(params: OperationParamsMap["snkrdunk-product-related"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  salesHistory(params: OperationParamsMap["snkrdunk-sales-history"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params?: OperationParamsMap["snkrdunk-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  suggest(params: OperationParamsMap["snkrdunk-suggest"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tradingCards(params: OperationParamsMap["snkrdunk-trading-cards"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tradingCardsUsed(params: OperationParamsMap["snkrdunk-trading-cards-used"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  usedListing(params?: OperationParamsMap["snkrdunk-used-listing"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  brands(...args: OperationRequestArgs<"snkrdunk-brands">): Promise<OperationResponseMap["snkrdunk-brands"]>;
  categories(...args: OperationRequestArgs<"snkrdunk-categories">): Promise<OperationResponseMap["snkrdunk-categories"]>;
  filters(...args: OperationRequestArgs<"snkrdunk-filters">): Promise<OperationResponseMap["snkrdunk-filters"]>;
  market(...args: OperationRequestArgs<"snkrdunk-market">): Promise<OperationResponseMap["snkrdunk-market"]>;
  product(...args: OperationRequestArgs<"snkrdunk-product">): Promise<OperationResponseMap["snkrdunk-product"]>;
  productListings(...args: OperationRequestArgs<"snkrdunk-product-listings">): Promise<OperationResponseMap["snkrdunk-product-listings"]>;
  priceChart(...args: OperationRequestArgs<"snkrdunk-price-chart">): Promise<OperationResponseMap["snkrdunk-price-chart"]>;
  productRelated(...args: OperationRequestArgs<"snkrdunk-product-related">): Promise<OperationResponseMap["snkrdunk-product-related"]>;
  salesHistory(...args: OperationRequestArgs<"snkrdunk-sales-history">): Promise<OperationResponseMap["snkrdunk-sales-history"]>;
  search(...args: OperationRequestArgs<"snkrdunk-search">): Promise<OperationResponseMap["snkrdunk-search"]>;
  suggest(...args: OperationRequestArgs<"snkrdunk-suggest">): Promise<OperationResponseMap["snkrdunk-suggest"]>;
  tradingCards(...args: OperationRequestArgs<"snkrdunk-trading-cards">): Promise<OperationResponseMap["snkrdunk-trading-cards"]>;
  tradingCardsUsed(...args: OperationRequestArgs<"snkrdunk-trading-cards-used">): Promise<OperationResponseMap["snkrdunk-trading-cards-used"]>;
  usedListing(...args: OperationRequestArgs<"snkrdunk-used-listing">): Promise<OperationResponseMap["snkrdunk-used-listing"]>;
}
export { SNKRDUNKClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default SNKRDUNKClient;
