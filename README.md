# Amazon Scraper API

Scrape Amazon with a JSON API. This repo has working Python examples for DataGuru's Amazon scraper APIs: Amazon Appstore, Amazon Best Sellers, Amazon Category Directory, Amazon Category Listings, Amazon Keyword Search, Amazon Product Details, Amazon Seller Listings and Amazon Today's Deals.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0008 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Amazon APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Amazon Appstore](#amazon-appstore) | Scrape an Amazon Appstore (MAS) app listing for title, price, developer info, permissions, screenshots and technical details. | $0.0008 | [https://dataguru.cc/apis/amazon-appstore/](https://dataguru.cc/apis/amazon-appstore/) |
| [Amazon Best Sellers](#amazon-best-sellers) | Get the current Amazon Best Sellers ranking for a category, with rank, title, price and rating. | $0.0008 | [https://dataguru.cc/apis/amazon-bestsellers/](https://dataguru.cc/apis/amazon-bestsellers/) |
| [Amazon Category Directory](#amazon-category-directory) | Get the Amazon department directory with names, slugs, Best Sellers URLs, and browse node ids where Amazon links them. | $0.0008 | [https://dataguru.cc/apis/amazon-category-directory/](https://dataguru.cc/apis/amazon-category-directory/) |
| [Amazon Category Listings](#amazon-category-listings) | List the products Amazon features on a category page from a browse node id or category URL, with ASINs, titles, prices, ratings, images and product URLs. | $0.0008 | [https://dataguru.cc/apis/amazon-category-listings/](https://dataguru.cc/apis/amazon-category-listings/) |
| [Amazon Keyword Search](#amazon-keyword-search) | Search Amazon by keyword and get matching products with titles, prices, ratings and review counts. | $0.0008 | [https://dataguru.cc/apis/amazon-keyword-search/](https://dataguru.cc/apis/amazon-keyword-search/) |
| [Amazon Product Details](#amazon-product-details) | Get product details from an Amazon product URL, including price, availability, ratings, reviews, images and seller. | $0.003 | [https://dataguru.cc/apis/amazon-products-search/](https://dataguru.cc/apis/amazon-products-search/) |
| [Amazon Seller Listings](#amazon-seller-listings) | Get products sold by an Amazon seller from a seller id or seller storefront URL, with ASINs, titles, prices, ratings, images, and product URLs. | $0.0008 | [https://dataguru.cc/apis/amazon-shop-listings/](https://dataguru.cc/apis/amazon-shop-listings/) |
| [Amazon Today's Deals](#amazon-today-s-deals) | Get current Amazon Today's Deals, including deal price, list price, discount, badge, ASINs, titles, images and product URLs. | $0.0008 | [https://dataguru.cc/apis/amazon-todays-deals/](https://dataguru.cc/apis/amazon-todays-deals/) |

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

Every example covers all 8 Amazon APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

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
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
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
  "title": "Onvation Installer",
  "asin": "B0FKBXFQKC",
  "url": "https://www.amazon.com/dp/B0FKBXFQKC",
  "location": "Council B... 51502",
  "price": "$5.00",
  "price_symbol": "$",
  "age_rating": "All Ages",
  "cta": "Get App",
  "technical_details": {
    "Size": "3.5MB",
    "Version": "1.4.4",
    "Developed By": "Mitchell Mitchell",
    "Minimum Operating System": "Android 5.0",
    "Approximate Download Time": "Less than 30 seconds"
  },
  "size": "3.5MB",
  "version": "1.4.4",
  "minimum_operating_system": "Android 5.0",
  "approximate_download_time": "Less than 30 seconds",
  "developer_name": "Mitchell Mitchell",
  "developer_email": "name@example.com",
  "developer_more_apps_url": "https://www.amazon.com/gp/search?index=mobile-apps&field-brandtextbin=Mitchell+Mitchell&search-type=ss",
  "privacy_policy_url": "https://www.kcprofessional.com/en-us/privacy-policy",
  "privacy_summary": "Developer has indicated that this app does not collect or transfer user data to third parties. To learn more, visit the developer’s privacy policy .",
  "description": "Onvation Installer App: Simplifying Smart Restroom Installations Discover the convenience of installing Kimberly-Clark's intelligent restroom systems right from your smartphone with the Onvation Installer app. This app is an essential tool for installers, streamlining the setup process of smart restrooms at your fingertips. Key Features: • Mobile Installation: Perform full installations of smart…",
  "feature_bullets": [
    "Mobile Installation",
    "Streamlined setup process",
    "Accessible within the app",
    "Efficient installation projects",
    "Smart restroom systems"
  ],
  "permissions": [
    "Access information about networks",
    "Access information about Wi-Fi networks",
    "Required to be able to access the camera device",
    "Open network sockets"
  ],
  "main_image": "https://m.media-amazon.com/images/I/51NOO2MAPJL.png",
  "screenshots": [
    "https://m.media-amazon.com/images/I/81b+q2PR0kL._SL500_.png",
    "https://m.media-amazon.com/images/I/71ue8B00uyL._SL500_.png",
    "https://m.media-amazon.com/images/I/71ThNM3HW1L._SL500_.png",
    "https://m.media-amazon.com/images/I/81G+m0gljsL._SL500_.png",
    "https://m.media-amazon.com/images/I/917xL1tSO4L._SL500_.png"
  ],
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
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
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
  "category_id": "electronics",
  "category": "Electronics",
  "title": "Amazon Best Sellers: Best Electronics",
  "results": [
    {
      "type": "bestsellers",
      "rank": 1,
      "title": "blink plus plan with monthly auto-renewal",
      "asin": "B08JHCVHTY",
      "url": "https://www.amazon.com/Blink-Plus-Plan-monthly-auto-renewal/dp/B08JHCVHTY/ref=zg_bs_g_electronics_d_sccl_1/132-7877621-5424250?psc=1",
      "image": "https://images-na.ssl-images-amazon.com/images/I/31YHGbJsldL._AC_UL300_SR300,200_.png",
      "stars": 4.4,
      "total_reviews": 282717,
      "price": "$11.99",
      "extracted_price": 11.99,
      "position": 1
    },
    {
      "type": "bestsellers",
      "rank": 2,
      "title": "Apple AirPods Pro 3 Wireless Earbuds with Active Noise Cancellation | Live Translation, Heart Rate Sensing, Hearing Aid Feature, Bluetooth Headphones, Spatial Audio, USB-C Charging",
      "asin": "B0FQFB8FMG",
      "url": "https://www.amazon.com/Apple-Cancellation-Translation-Headphones-High-Fidelity/dp/B0FQFB8FMG/ref=zg_bs_g_electronics_d_sccl_2/132-7877621-5424250?psc=1",
      "image": "https://images-na.ssl-images-amazon.com/images/I/61solmQSSlL._AC_UL300_SR300,200_.jpg",
      "stars": 4.5,
      "total_reviews": 19769,
      "price": "$149.00",
      "extracted_price": 149.0,
      "position": 2
    },
    {
      "type": "bestsellers",
      "rank": 3,
      "title": "Apple AirTag (2nd Generation): Tracker for Keychain, Wallet, and More; Locator with Sound; Simple One-Tap Setup with iPhone or iPad; Key Finder with up to 1.5X Precision Finding Range",
      "asin": "B0GJTFXNRX",
      "url": "https://www.amazon.com/Apple-AirTag-2nd-Generation-Precision/dp/B0GJTFXNRX/ref=zg_bs_g_electronics_d_sccl_3/132-7877621-5424250?psc=1",
      "image": "https://images-na.ssl-images-amazon.com/images/I/61Qd9Z9caRL._AC_UL300_SR300,200_.jpg",
      "stars": 4.6,
      "total_reviews": 14855,
      "price": "$4500",
      "extracted_price": 4500.0,
      "position": 3
    }
  ],
  "pagination": {
    "current_page": 1,
    "total_pages": 2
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

### Amazon Category Directory

Get the Amazon department directory with names, slugs, Best Sellers URLs, and browse node ids where Amazon links them.

- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/categories`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/amazon-category-directory/
- Documentation: https://dataguru.cc/documentation/amazon-category-directory/

No parameters.

**Response fields:** `location`, `source_url`, `returned_results`, `categories`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/amazon/categories" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "location": "string",
  "source_url": "https://example.com/...",
  "returned_results": 0,
  "categories": [
    {
      "name": "string",
      "slug": "string",
      "node_id": "1234567890",
      "url": "https://example.com/...",
      "category_url": "https://example.com/...",
      "bestsellers_url": "https://example.com/..."
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Amazon Category Directory",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Amazon Category Listings

List the products Amazon features on a category page from a browse node id or category URL, with ASINs, titles, prices, ratings, images and product URLs.

- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/categories/listings`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/amazon-category-listings/
- Documentation: https://dataguru.cc/documentation/amazon-category-listings/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `category` | string | yes | Browse node id (e.g. 172282) or amazon.com category URL such as https://www.amazon.com/gp/browse.html?node=172282. |
| `limit` | integer | no | Maximum number of products to return (1-50). Default: `10`. |

**Response fields:** `category_id`, `node_id`, `name`, `category_url`, `returned_results`, `results`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/amazon/categories/listings" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category": "172282", "limit": 10}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "category_id": "1234567890",
  "node_id": "1234567890",
  "name": "string",
  "category_url": "https://example.com/...",
  "returned_results": 0,
  "results": [
    {
      "position": 0,
      "asin": "string",
      "title": "string",
      "url": "https://example.com/...",
      "image": "string",
      "price": "string",
      "list_price": "string",
      "rating": "string",
      "reviews_count": "string"
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Amazon Category Listings",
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
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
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
  "query": "wireless mouse",
  "total_results_parsed": 10,
  "results": [
    {
      "asin": "B07CMS5Q6P",
      "title": "Logitech G305 Lightspeed Wireless Gaming Mouse, Hero 12K Sensor - Black",
      "url": "https://www.amazon.com/Logitech-LIGHTSPEED-Wireless-Gaming-Mouse/dp/B07CMS5Q6P/ref=sr_1_1?dib=eyJ2IjoiMSJ9.FNm_Mwa6UD-Hx_ZSsD4FBuntwpFksuSZV0f5mBlqfofs074R3y3-tuvNQyDwAyg6l6-df1JxpPrENP4u2CKOR5UJ7Cc2_iM7C42V9hK-5RNJgToErCT6e-cEHTLXgYlJUWvJluA5XgYRa-ThX_YqJpaUkis-FdrkxRXxKUNFrLbwgRBE5_OXAC191ha-qR6EkEuJG5Vb83b9iGuEIZqnaI_aJ4fK2pZVki4W_r8vW50.pfZUgatbgtARTEMzhwrAmG6sFYsTQmM_ETqSEAAVcd0&dib_tag=se&keywords=wireless+mouse&qid=1797341205&sr=8-1",
      "image": "https://m.media-amazon.com/images/I/51sg9BLSMTL._AC_UY218_.jpg",
      "price": "$26.99",
      "rating": "4.6",
      "reviews_count": "41.1K"
    },
    {
      "asin": "B004YAVF8I",
      "title": "Logitech M185 Compact Ambidextrous 2.4 GHz Wireless Mouse - Swift Grey",
      "url": "https://www.amazon.com/Logitech-Wireless-Mouse-M185-Swift/dp/B004YAVF8I/ref=sr_1_2?dib=eyJ2IjoiMSJ9.FNm_Mwa6UD-Hx_ZSsD4FBuntwpFksuSZV0f5mBlqfofs074R3y3-tuvNQyDwAyg6l6-df1JxpPrENP4u2CKOR5UJ7Cc2_iM7C42V9hK-5RNJgToErCT6e-cEHTLXgYlJUWvJluA5XgYRa-ThX_YqJpaUkis-FdrkxRXxKUNFrLbwgRBE5_OXAC191ha-qR6EkEuJG5Vb83b9iGuEIZqnaI_aJ4fK2pZVki4W_r8vW50.pfZUgatbgtARTEMzhwrAmG6sFYsTQmM_ETqSEAAVcd0&dib_tag=se&keywords=wireless+mouse&qid=1797341205&sr=8-2",
      "image": "https://m.media-amazon.com/images/I/51WN5aXZWIL._AC_UY218_.jpg",
      "price": "$12.99",
      "rating": "4.5",
      "reviews_count": "46.3K"
    },
    {
      "asin": "B015NBTAOW",
      "title": "TECKNET Wireless Mouse, 2.4G Ergonomic Computer Mouse, 2600 DPI, Purple",
      "url": "https://www.amazon.com/TeckNet-Ergonomic-Wireless-Chromebook-Adjustment/dp/B015NBTAOW/ref=sr_1_3?dib=eyJ2IjoiMSJ9.FNm_Mwa6UD-Hx_ZSsD4FBuntwpFksuSZV0f5mBlqfofs074R3y3-tuvNQyDwAyg6l6-df1JxpPrENP4u2CKOR5UJ7Cc2_iM7C42V9hK-5RNJgToErCT6e-cEHTLXgYlJUWvJluA5XgYRa-ThX_YqJpaUkis-FdrkxRXxKUNFrLbwgRBE5_OXAC191ha-qR6EkEuJG5Vb83b9iGuEIZqnaI_aJ4fK2pZVki4W_r8vW50.pfZUgatbgtARTEMzhwrAmG6sFYsTQmM_ETqSEAAVcd0&dib_tag=se&keywords=wireless+mouse&qid=1797341205&sr=8-3",
      "image": "https://m.media-amazon.com/images/I/71tqvuHgIlL._AC_UY218_.jpg",
      "price": "$9.98",
      "rating": "4.5",
      "reviews_count": "80.3K"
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

### Amazon Product Details

Get product details from an Amazon product URL, including price, availability, ratings, reviews, images and seller.

- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/products/search`
- Price: $0.003 per successful request ($3.00 per 1,000)
- Rate limit: 100 requests/minute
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
  "title": "Logitech G305 Lightspeed Wireless Gaming Mouse, Hero 12K Sensor - Black",
  "main_title": "Logitech G305 Lightspeed Wireless Gaming Mouse, Hero 12K Sensor - Black",
  "location": "Losangeles 90001",
  "search_filter": "All",
  "product_information": {
    "Connectivity Technology": "Bluetooth",
    "Additional Features": "gaming mouse wireless optical usb programmable lightweight dpi sensor,, laptop pc bluetooth gamer buttons travel compact battery powered accessories hardware office mechanical macro ergonomic cordless desktop rechargeable quiet logitech gaming mouse logitech wireless mouse",
    "Movement Detection": "Optical",
    "Button Quantity": "6",
    "Hand Orientation": "Ambidextrous",
    "Compatible Devices": "Laptop, Personal Computer",
    "Operating System": "Microsoft Windows",
    "Battery Average Life": "250 hours",
    "Number of Batteries": "1 AA batteries required. (included)",
    "Hardware Platform": "PC/Mac",
    "Power Source": "Battery Powered",
    "Mouse Maximum Sensitivity": "12000 dots_per_inch",
    "Minimum Required Operating System Version": "Windows 10",
    "Range": "1.0 meters",
    "Color": "Black",
    "Style Name": "Classic",
    "Pattern": "Mouse",
    "Theme": "Gaming",
    "Enclosure Material": "Plastic",
    "Brand": "Logitech G",
    "Model Name": "G305 Mouse",
    "Antenna Location": "Mouse",
    "Model Number": "910-005280",
    "Included Components": "mouse, user guide",
    "Manufacturer": "Logitech",
    "UPC": "097855137692",
    "Global Trade Identification Number": "00097855137692",
    "Item Type Name": "Logitech 910-005280 G305 LIGHTSPEED Wireless Gaming Mouse, Black",
    "Mfr Part Number": "910-005280",
    "Warranty Description": "Manufacturer’s warranty can be requested from customer service.",
    "Best Sellers Rank": "#8 in Video Games ( See Top 100 in Video Games ) #1 in PC Gaming Mice #1 in Mac Gaming Mice",
    "ASIN": "B07CMS5Q6P",
    "Customer Reviews": "4.6 4.6 out of 5 stars (41,132) 4.6 out of 5 stars",
    "Item Weight": "3.36 ounces",
    "Item Dimensions L x W": "4.59\"L x 2.45\"W",
    "Unit Count": "1 Count"
  },
  "parent_asin": "B0HTMMKF37",
  "brand": "Logitech G",
  "brand_url": "/stores/LogitechG/page/0F4BFDF6-CD4A-4A8C-83A2-3104165D740C?lp_asin=B07CMS5Q6P&ref_=ast_bln&store_ref=bl_ast_dp_brandlogo_sto",
  "price": "$26.99 with 33 percent savings",
  "price_symbol": "$",
  "median_price": "$39.99",
  "median_price_savings_percentage": "-33%",
  "is_prime_exclusive": false,
  "is_frequently_returned": false,
  "is_amazon_choice": false,
  "number_of_people_bought": "10K+ bought in past month",
  "shipping_info": "FREE delivery Sunday, December 20",
  "delivery": [
    "FREE delivery Sunday, December 20"
  ],
  "availability_status": "In Stock",
  "unqualified_buy_box": false,
  "aplus": true,
  "previous_price": "$39.99",
  "is_coupon_exists": false,
  "main_image": "https://m.media-amazon.com/images/I/51sg9BLSMTL._AC_SL1500_.jpg",
  "images_of_specified_asin": [
    "https://m.media-amazon.com/images/I/51sg9BLSMTL._AC_SL1500_.jpg",
    "https://m.media-amazon.com/images/I/6112vf8qlzL._AC_SL1500_.jpg",
    "https://m.media-amazon.com/images/I/71DLkBYoxpL._AC_SL1500_.jpg",
    "https://m.media-amazon.com/images/I/71uI248mm2L._AC_SL1500_.jpg",
    "https://m.media-amazon.com/images/I/71WTrPoNVbL._AC_SL1500_.jpg"
  ],
  "images": [
    "https://m.media-amazon.com/images/I/51sg9BLSMTL._AC_SL1500_.jpg",
    "https://m.media-amazon.com/images/I/6112vf8qlzL._AC_SL1500_.jpg",
    "https://m.media-amazon.com/images/I/71DLkBYoxpL._AC_SL1500_.jpg",
    "https://m.media-amazon.com/images/I/71uI248mm2L._AC_SL1500_.jpg",
    "https://m.media-amazon.com/images/I/71WTrPoNVbL._AC_SL1500_.jpg"
  ],
  "number_of_videos": 0,
  "media_block": [
    "https://m.media-amazon.com/images/I/31zy93Vq31L._AC_US40_.jpg",
    "https://m.media-amazon.com/images/I/41VMDnekRYL._AC_US40_.jpg",
    "https://m.media-amazon.com/images/I/41nEOiMktJL._AC_US40_.jpg",
    "https://m.media-amazon.com/images/I/41jhuDOzB6L._AC_US40_.jpg",
    "https://m.media-amazon.com/images/I/416DZbMWLWL._AC_US40_.jpg"
  ],
  "average_rating": "4.64.6",
  "feature_bullets": [
    "Ultra-fast LIGHTSPEED wireless technology in this wireless mouse gives you a lag-free gaming experience, delivering incredible responsiveness and reliability with 1 ms report rate for competition-level performance",
    "G305 wireless computer mouse boasts an incredible 250 hours of continuous gameplay on just 1 AA battery; switch to Endurance mode via Logitech G HUB software and extend battery life up to 9 months",
    "The durable, compact design with built-in nano receiver storage makes G305 not just a great portable desktop mouse, but also a great laptop travel companion and gaming wireless mouse. Use with a gaming laptop and play anywhere",
    "The next-generation optical HERO sensor in this gaming mouse delivers incredible performance and up to 10x the power efficiency over previous generations, with 400 IPS precision and up to 12,000 DPI sensitivity",
    "Wireless does not have to mean heavy. This gaming mouse provides high maneuverability, coming in at only 3.4 oz, thanks to an efficient, lightweight mechanical design and ultra-efficient battery usage"
  ],
  "total_reviews": "41132",
  "customization_options": {
    "color": [
      {
        "is_selected": false,
        "value": "Black",
        "asin": "B07CMS5Q6P"
      },
      {
        "is_selected": false,
        "value": "White (Pack of 1)",
        "asin": "B07CMS5Q6N"
      }
    ],
    "size": [],
    "style": []
  },
  "merchant_info": "Amazon.com",
  "sold_by": "Amazon.com",
  "purchase_options": {
    "single_offer": {
      "price": "$26.99 with 33 percent savings",
      "extracted_price": 26.99,
      "delivery": [
        "FREE delivery Sunday, December 20"
      ],
      "stock": "In Stock",
      "features": {
        "sold_by": {
          "text": "Amazon.com",
          "details": {
            "heading": "Shipper / Seller",
            "content": "Amazon.com"
          }
        },
        "returns": {
          "text": "FREE 15-day refund/replacement",
          "details": {
            "heading": "Returns"
          }
        }
      }
    }
  },
  "ratings_distribution": [],
  "customer_reviews": [],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Amazon Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Amazon Seller Listings

Get products sold by an Amazon seller from a seller id or seller storefront URL, with ASINs, titles, prices, ratings, images, and product URLs.

- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/shops/listings`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/amazon-shop-listings/
- Documentation: https://dataguru.cc/documentation/amazon-shop-listings/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of products to return (1-48). Default: `10`. |
| `shop` | string | yes | Amazon seller id or storefront URL such as https://www.amazon.com/s?me=ATVPDKIKX0DER. |

**Response fields:** `seller_id`, `shop_id`, `shop_name`, `shop_url`, `returned_results`, `results`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/amazon/shops/listings" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop": "ATVPDKIKX0DER", "limit": 10}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "seller_id": "1234567890",
  "shop_id": "1234567890",
  "shop_name": "string",
  "shop_url": "https://example.com/...",
  "returned_results": 0,
  "results": [
    {
      "position": 0,
      "asin": "string",
      "title": "string",
      "url": "https://example.com/...",
      "image": "string",
      "price": "string",
      "rating": "string",
      "reviews_count": "string"
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Amazon Seller Listings",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Amazon Today's Deals

Get current Amazon Today's Deals, including deal price, list price, discount, badge, ASINs, titles, images and product URLs.

- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/deals`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/amazon-todays-deals/
- Documentation: https://dataguru.cc/documentation/amazon-todays-deals/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of deals to return (1-50). Default: `10`. |

**Response fields:** `collection`, `event_name`, `source_url`, `returned_results`, `results`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/amazon/deals" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"limit": 10}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "collection": "string",
  "event_name": "string",
  "source_url": "https://example.com/...",
  "returned_results": 0,
  "results": [
    {
      "position": 0,
      "asin": "string",
      "deal_id": "1234567890",
      "title": "string",
      "url": "https://example.com/...",
      "image": "string",
      "price": "string",
      "list_price": "string",
      "discount": "string",
      "deal_badge": "string",
      "rating": "string",
      "reviews_count": "string"
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Amazon Today's Deals",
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
