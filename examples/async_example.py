"""Amazon scraper API: asyncio + httpx example.

Runs DataGuru's Amazon APIs and prints the JSON they return:
  - Amazon Appstore: $0.0008 per successful request ($0.80 per 1,000)
  - Amazon Best Sellers: $0.0008 per successful request ($0.80 per 1,000)
  - Amazon Category Directory: $0.0008 per successful request ($0.80 per 1,000)
  - Amazon Category Listings: $0.0008 per successful request ($0.80 per 1,000)
  - Amazon Keyword Search: $0.0008 per successful request ($0.80 per 1,000)
  - Amazon Product Details: $0.003 per successful request ($3.00 per 1,000)
  - Amazon Seller Listings: $0.0008 per successful request ($0.80 per 1,000)
  - Amazon Today's Deals: $0.0008 per successful request ($0.80 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/async_example.py
    python examples/async_example.py amazon-appstore
"""
import asyncio
import json
import os
import re
import sys

import httpx

API_KEY = os.environ.get("DATAGURU_API_KEY") or sys.exit("Set DATAGURU_API_KEY (https://dashboard.dataguru.cc)")
CONCURRENCY = 4  # requests in flight at once; stay within your plan's rate limit

# Entries marked needs_input hold a placeholder value: replace it, then run that API by name.
CALLS = {
    "amazon-appstore": {
        "name": "Amazon Appstore",
        "method": "POST",
        "url": "https://api.dataguru.cc/api/v1/amazon/appstore",
        "query": {},
        "body": {
            "product_url": "https://www.amazon.com/Netflix-Inc/dp/B005ZXWMUS"
        }
    },
    "amazon-bestsellers": {
        "name": "Amazon Best Sellers",
        "method": "POST",
        "url": "https://api.dataguru.cc/api/v1/amazon/bestsellers",
        "query": {},
        "body": {
            "category": "electronics"
        }
    },
    "amazon-category-directory": {
        "name": "Amazon Category Directory",
        "method": "POST",
        "url": "https://api.dataguru.cc/api/v1/amazon/categories",
        "query": {},
        "body": {}
    },
    "amazon-category-listings": {
        "name": "Amazon Category Listings",
        "method": "POST",
        "url": "https://api.dataguru.cc/api/v1/amazon/categories/listings",
        "query": {},
        "body": {
            "category": "172282",
            "limit": 10
        }
    },
    "amazon-keyword-search": {
        "name": "Amazon Keyword Search",
        "method": "POST",
        "url": "https://api.dataguru.cc/api/v1/amazon/keyword-search",
        "query": {},
        "body": {
            "query": "wireless mouse"
        }
    },
    "amazon-products-search": {
        "name": "Amazon Product Details",
        "method": "POST",
        "url": "https://api.dataguru.cc/api/v1/amazon/products/search",
        "query": {},
        "body": {
            "product_url": "https://www.amazon.com/Logitech-Wireless-Mouse-M185-Swift/dp/B004YAVF8I/ref=sr_1_1?dib=eyJ2IjoiMSJ9.0P4JRjoVwDFJUHZ3_u9cSo_V4-jIdvCoPNXHypowr5O9-zUqgykAycFSZ1yfRT88jlFn4I084fPzsvDCu0IIMVLziVY368NBA1lGyKAG7hK4bl34clMOuh4MSmZh1OF8Ip0pwslRtJrG7vwSpfCydTgUSDAKCUl_lgsrS1EhXRI_FeyTegbQVdeGq-hnR60SSn3TKwn1mEz5ibY2uAXFrJPTxlq-9O_KJYeij8xc7Rk.JoAR_4SslfT9bcafqePe5JVvppGjTf-wNvteZBPWUDQ&dib_tag=se&keywords=wireless+mouse&qid=1795005554&sr=8-1"
        }
    },
    "amazon-shop-listings": {
        "name": "Amazon Seller Listings",
        "method": "POST",
        "url": "https://api.dataguru.cc/api/v1/amazon/shops/listings",
        "query": {},
        "body": {
            "shop": "ATVPDKIKX0DER",
            "limit": 10
        }
    },
    "amazon-todays-deals": {
        "name": "Amazon Today's Deals",
        "method": "POST",
        "url": "https://api.dataguru.cc/api/v1/amazon/deals",
        "query": {},
        "body": {
            "limit": 10
        }
    }
}


class Runner:
    """Runs APIs concurrently. A detail API waits for the search it depends on; each call runs once."""

    def __init__(self, client):
        self.client = client
        self.limit = asyncio.Semaphore(CONCURRENCY)
        self.tasks = {}

    def run(self, name):
        if name not in self.tasks:
            self.tasks[name] = asyncio.ensure_future(self._run(name))
        return self.tasks[name]

    async def _run(self, name):
        call = CALLS[name]
        query, body = dict(call["query"]), dict(call["body"])
        if "from" in call:
            src = call["from"]
            match = re.search(src["match"], json.dumps(await self.run(src["api"])))
            if not match:
                raise RuntimeError(f"No URL found in the {src['api']} results")
            (query if src["param"] in query else body)[src["param"]] = match.group(0)
        async with self.limit:
            response = await self.client.request(
                call["method"], call["url"], params=query or None,
                json=body if call["method"] != "GET" else None,
            )
        data = response.json()
        if response.status_code >= 400 or data.get("success") is False:
            error = data.get("error") or {}
            raise RuntimeError(f"{name}: HTTP {response.status_code} {error.get('code')}: {error.get('message')}")
        return data


async def main(names):
    headers = {"Authorization": f"Api-Key {API_KEY}"}
    async with httpx.AsyncClient(headers=headers, timeout=300) as client:
        runner = Runner(client)
        results = await asyncio.gather(*(runner.run(n) for n in names), return_exceptions=True)
    for name, data in zip(names, results):
        print(f"== {CALLS[name]['name']} ({name})")
        print(data if isinstance(data, Exception) else json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or [n for n, c in CALLS.items() if not c.get("needs_input")]
    unknown = [n for n in names if n not in CALLS]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(CALLS)}")
    asyncio.run(main(names))
