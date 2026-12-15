import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class SNKRDUNKClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-snkrdunk-js/0.1.0" });
    this["brands"] = (...args) => this.request("snkrdunk-brands", ...args);
    this["categories"] = (...args) => this.request("snkrdunk-categories", ...args);
    this["filters"] = (...args) => this.request("snkrdunk-filters", ...args);
    this["market"] = (...args) => this.request("snkrdunk-market", ...args);
    this["product"] = (...args) => this.request("snkrdunk-product", ...args);
    this["productListings"] = (...args) => this.request("snkrdunk-product-listings", ...args);
    this["priceChart"] = (...args) => this.request("snkrdunk-price-chart", ...args);
    this["productRelated"] = (...args) => this.request("snkrdunk-product-related", ...args);
    this["salesHistory"] = (...args) => this.request("snkrdunk-sales-history", ...args);
    this["search"] = (...args) => this.request("snkrdunk-search", ...args);
    this["suggest"] = (...args) => this.request("snkrdunk-suggest", ...args);
    this["tradingCards"] = (...args) => this.request("snkrdunk-trading-cards", ...args);
    this["tradingCardsUsed"] = (...args) => this.request("snkrdunk-trading-cards-used", ...args);
    this["usedListing"] = (...args) => this.request("snkrdunk-used-listing", ...args);
  }
}

export { SNKRDUNKClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default SNKRDUNKClient;
