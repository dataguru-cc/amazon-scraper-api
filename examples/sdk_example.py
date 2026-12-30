"""Amazon scraper API: DataGuru Python SDK example.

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
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py amazon-appstore
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def amazon_appstore(dg):
    """Amazon Appstore: Scrape an Amazon Appstore (MAS) app listing for title, price, developer info, permissions, screenshots and technical details."""
    return dg.call(
        "amazon-appstore",
        product_url="https://www.amazon.com/Netflix-Inc/dp/B005ZXWMUS",
    )


def amazon_bestsellers(dg):
    """Amazon Best Sellers: Get the current Amazon Best Sellers ranking for a category, with rank, title, price and rating."""
    return dg.call(
        "amazon-bestsellers",
        category="electronics",
    )


def amazon_category_directory(dg):
    """Amazon Category Directory: Get the Amazon department directory with names, slugs, Best Sellers URLs, and browse node ids where Amazon links them."""
    return dg.call("amazon-category-directory")


def amazon_category_listings(dg):
    """Amazon Category Listings: List the products Amazon features on a category page from a browse node id or category URL, with ASINs, titles, prices, ratings, images and product URLs."""
    return dg.call(
        "amazon-category-listings",
        category="172282",
        limit=10,
    )


def amazon_keyword_search(dg):
    """Amazon Keyword Search: Search Amazon by keyword and get matching products with titles, prices, ratings and review counts."""
    return dg.call(
        "amazon-keyword-search",
        query="wireless mouse",
    )


def amazon_products_search(dg):
    """Amazon Product Details: Get product details from an Amazon product URL, including price, availability, ratings, reviews, images and seller."""
    return dg.call(
        "amazon-products-search",
        product_url="https://www.amazon.com/Logitech-Wireless-Mouse-M185-Swift/dp/B004YAVF8I/ref=sr_1_1?dib=eyJ2IjoiMSJ9.0P4JRjoVwDFJUHZ3_u9cSo_V4-jIdvCoPNXHypowr5O9-zUqgykAycFSZ1yfRT88jlFn4I084fPzsvDCu0IIMVLziVY368NBA1lGyKAG7hK4bl34clMOuh4MSmZh1OF8Ip0pwslRtJrG7vwSpfCydTgUSDAKCUl_lgsrS1EhXRI_FeyTegbQVdeGq-hnR60SSn3TKwn1mEz5ibY2uAXFrJPTxlq-9O_KJYeij8xc7Rk.JoAR_4SslfT9bcafqePe5JVvppGjTf-wNvteZBPWUDQ&dib_tag=se&keywords=wireless+mouse&qid=1795005554&sr=8-1",
    )


def amazon_shop_listings(dg):
    """Amazon Seller Listings: Get products sold by an Amazon seller from a seller id or seller storefront URL, with ASINs, titles, prices, ratings, images, and product URLs."""
    return dg.call(
        "amazon-shop-listings",
        shop="ATVPDKIKX0DER",
        limit=10,
    )


def amazon_todays_deals(dg):
    """Amazon Today's Deals: Get current Amazon Today's Deals, including deal price, list price, discount, badge, ASINs, titles, images and product URLs."""
    return dg.call(
        "amazon-todays-deals",
        limit=10,
    )


EXAMPLES = {
    "amazon-appstore": amazon_appstore,
    "amazon-bestsellers": amazon_bestsellers,
    "amazon-category-directory": amazon_category_directory,
    "amazon-category-listings": amazon_category_listings,
    "amazon-keyword-search": amazon_keyword_search,
    "amazon-products-search": amazon_products_search,
    "amazon-shop-listings": amazon_shop_listings,
    "amazon-todays-deals": amazon_todays_deals,
}
DEFAULT = ['amazon-appstore', 'amazon-bestsellers', 'amazon-category-directory', 'amazon-category-listings', 'amazon-keyword-search', 'amazon-products-search', 'amazon-shop-listings', 'amazon-todays-deals']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
