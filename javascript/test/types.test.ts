import { SNKRDUNKClient } from "../src/index.js";

const client = new SNKRDUNKClient({ apiKey: "test-key" });
void client.product({"code": "sample"});
void client.request("snkrdunk-product", {"code": "sample"});
const streamResponse: Promise<Response> = client.request("snkrdunk-product", {"code": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("snkrdunk-product", {"code": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.product({"code": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("snkrdunk-product", {"code": "sample", "market": "global"}, { responseType: "text" });
const rawText: Promise<string> = client.request("snkrdunk-product", {"code": "sample"}, { responseType: "text" });
void rawText;


void client.brands();
void client.request("snkrdunk-brands");
// @ts-expect-error The selected operation requires its documented params.
void client.product();
