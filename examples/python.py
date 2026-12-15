import os

from crawlora_snkrdunk import SNKRDUNKClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SNKRDUNKClient(api_key=api_key) as client:
    search = client.search(q='Nike', per_page=3)
    print('search', search)
    sales_history = client.sales_history(code='DH3227-105', per_page=3)
    print('sales_history', sales_history)
