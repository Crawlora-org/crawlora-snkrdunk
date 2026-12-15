import { SNKRDUNKClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new SNKRDUNKClient({ apiKey });

  const search = await client.search({ q: "Nike", per_page: 3 });
  console.log("search", search);
  const salesHistory = await client.salesHistory({ code: "DH3227-105", per_page: 3 });
  console.log("salesHistory", salesHistory);
