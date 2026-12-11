# Amazon Scraper API

Scrape Amazon with a JSON API. This repo has working Python examples for DataGuru's Amazon scraper APIs: Amazon Appstore, Amazon Best Sellers, Amazon Keyword Search and Amazon Product Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Amazon APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Amazon Appstore](#amazon-appstore) | Scrape an Amazon Appstore (MAS) app listing for title, price, developer info, permissions, screenshots and technical details. | $0.0012 | [https://dataguru.cc/apis/amazon-appstore/](https://dataguru.cc/apis/amazon-appstore/) |
| [Amazon Best Sellers](#amazon-best-sellers) | Get the current Amazon Best Sellers ranking for a category, with rank, title, price and rating. | $0.0012 | [https://dataguru.cc/apis/amazon-bestsellers/](https://dataguru.cc/apis/amazon-bestsellers/) |
| [Amazon Keyword Search](#amazon-keyword-search) | Search Amazon by keyword and get matching products with titles, prices, ratings and review counts. | $0.0012 | [https://dataguru.cc/apis/amazon-keyword-search/](https://dataguru.cc/apis/amazon-keyword-search/) |
| [Amazon Product Search](#amazon-product-search) | Search for products on Amazon with prices, ratings, and reviews. | $0.0012 | [https://dataguru.cc/apis/amazon-products-search/](https://dataguru.cc/apis/amazon-products-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/amazon-scraper-api.git
cd amazon-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py amazon-appstore
```

## Examples

Every example covers all 4 Amazon APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O amazon.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Amazon Appstore

Scrape an Amazon Appstore (MAS) app listing for title, price, developer info, permissions, screenshots and technical details.

- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/appstore`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/amazon-appstore/
- Documentation: https://dataguru.cc/documentation/amazon-appstore/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code to localise results (e.g. US, GB, DE). Default: `US`. |
| `product_url` | string | yes | Provide the full Amazon Appstore app URL to scrape (MAS listing). |

**Response fields:** `title`, `asin`, `url`, `location`, `price`, `price_symbol`, `age_rating`, `cta`, `technical_details`, `size`, `version`, `minimum_operating_system`, `approximate_download_time`, `developer_name`, `developer_email`, `developer_more_apps_url`, `privacy_policy_url`, `privacy_summary`, `description`, `feature_bullets`, `permissions`, `main_image`, `screenshots`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/amazon/appstore" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.amazon.com/Netflix-Inc/dp/B005ZXWMUS"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "title": "string",
  "asin": "string",
  "url": "https://example.com/...",
  "location": "string",
  "price": "string",
  "price_symbol": "string",
  "age_rating": "string",
  "cta": "string",
  "technical_details": {},
  "size": "string",
  "version": "string",
  "minimum_operating_system": "string",
  "approximate_download_time": "string",
  "developer_name": "string",
  "developer_email": "user@example.com",
  "developer_more_apps_url": "https://example.com/...",
  "privacy_policy_url": "https://example.com/...",
  "privacy_summary": "string",
  "description": "string",
  "feature_bullets": [
    "string"
  ],
  "permissions": [
    "string"
  ],
  "main_image": "string",
  "screenshots": [
    "string"
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Amazon Appstore",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Amazon Best Sellers

Get the current Amazon Best Sellers ranking for a category, with rank, title, price and rating.

- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/bestsellers`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/amazon-bestsellers/
- Documentation: https://dataguru.cc/documentation/amazon-bestsellers/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `category` | string | yes | Amazon Best Sellers category slug as it appears in the URL, e.g. electronics, books, toys-and-games. |
| `limit` | integer | no | Maximum number of ranked products to return (1-50). Default: `10`. |
| `location` | string | no | Two-letter country code to localise results (e.g. US, GB, DE). Default: `US`. |

**Response fields:** `bestseller_type`, `category_id`, `category`, `title`, `results`, `pagination`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/amazon/bestsellers" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category": "electronics"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "bestseller_type": "bestsellers",
  "category_id": "1234567890",
  "category": "string",
  "title": "string",
  "results": [
    {
      "type": "string",
      "rank": 0,
      "title": "string",
      "asin": "string",
      "url": "https://example.com/...",
      "image": "https://example.com/...",
      "stars": 0.0,
      "total_reviews": 0,
      "price": "string",
      "extracted_price": 0.0,
      "position": 0
    }
  ],
  "pagination": {
    "current_page": 0,
    "total_pages": 0
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Amazon Best Sellers",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Amazon Keyword Search

Search Amazon by keyword and get matching products with titles, prices, ratings and review counts.

- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/keyword-search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/amazon-keyword-search/
- Documentation: https://dataguru.cc/documentation/amazon-keyword-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of products to return (1-50). Default: `10`. |
| `location` | string | no | Two-letter country code to localise results (e.g. US, GB, DE). Default: `US`. |
| `query` | string | yes | Search keywords, e.g. "wireless mouse". |

**Response fields:** `query`, `total_results_parsed`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/amazon/keyword-search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "wireless mouse"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "string",
  "total_results_parsed": 0,
  "results": [
    {
      "asin": "string",
      "title": "string",
      "url": "https://example.com/...",
      "image": "https://example.com/...",
      "price": "string",
      "rating": "string",
      "reviews_count": "string"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Amazon Keyword Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Amazon Product Search

Search for products on Amazon with prices, ratings, and reviews.

- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/products/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/amazon-products-search/
- Documentation: https://dataguru.cc/documentation/amazon-products-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `product_url` | string | yes | Provide the full Amazon Product URL to scrape |

**Response fields:** `title`, `main_title`, `location`, `search_filter`, `product_information`, `parent_asin`, `brand`, `brand_url`, `price`, `price_symbol`, `median_price`, `median_price_savings_percentage`, `is_prime_exclusive`, `is_frequently_returned`, `is_amazon_choice`, `number_of_people_bought`, `shipping_info`, `delivery`, `availability_status`, `unqualified_buy_box`, `aplus`, `previous_price`, `is_coupon_exists`, `main_image`, `images_of_specified_asin`, `images`, `number_of_videos`, `media_block`, `average_rating`, `feature_bullets`, `total_reviews`, `customization_options`, `merchant_info`, `sold_by`, `purchase_options`, `ratings_distribution`, `customer_reviews`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/amazon/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.amazon.com/Logitech-Wireless-Mouse-M185-Swift/dp/B004YAVF8I/ref=sr_1_1?dib=eyJ2IjoiMSJ9.0P4JRjoVwDFJUHZ3_u9cSo_V4-jIdvCoPNXHypowr5O9-zUqgykAycFSZ1yfRT88jlFn4I084fPzsvDCu0IIMVLziVY368NBA1lGyKAG7hK4bl34clMOuh4MSmZh1OF8Ip0pwslRtJrG7vwSpfCydTgUSDAKCUl_lgsrS1EhXRI_FeyTegbQVdeGq-hnR60SSn3TKwn1mEz5ibY2uAXFrJPTxlq-9O_KJYeij8xc7Rk.JoAR_4SslfT9bcafqePe5JVvppGjTf-wNvteZBPWUDQ&dib_tag=se&keywords=wireless+mouse&qid=1795005554&sr=8-1"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "title": "string",
  "main_title": "string",
  "location": "string",
  "search_filter": "string",
  "product_information": {},
  "parent_asin": "string",
  "brand": "string",
  "brand_url": "https://example.com/...",
  "price": "string",
  "price_symbol": "string",
  "median_price": "string",
  "median_price_savings_percentage": "string",
  "is_prime_exclusive": false,
  "is_frequently_returned": false,
  "is_amazon_choice": false,
  "number_of_people_bought": "string",
  "shipping_info": "string",
  "delivery": [
    "string"
  ],
  "availability_status": "string",
  "unqualified_buy_box": false,
  "aplus": false,
  "previous_price": "string",
  "is_coupon_exists": false,
  "main_image": "https://example.com/...",
  "images_of_specified_asin": [
    {}
  ],
  "images": [
    "https://example.com/..."
  ],
  "number_of_videos": 0,
  "media_block": [
    "string"
  ],
  "average_rating": "string",
  "feature_bullets": [
    "string"
  ],
  "total_reviews": "string",
  "customization_options": {},
  "merchant_info": {
    "sold_by": "string",
    "ships_from": "string"
  },
  "sold_by": "string",
  "purchase_options": [
    "string"
  ],
  "ratings_distribution": {
    "5_star": "string",
    "4_star": "string",
    "3_star": "string",
    "2_star": "string",
    "1_star": "string"
  },
  "customer_reviews": [
    {
      "user_name": "string",
      "rating": "string",
      "review_title": "string",
      "date": "2026-01-01T12:00:00Z",
      "review_snippet": "string"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Amazon Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
