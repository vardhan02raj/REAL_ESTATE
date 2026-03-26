from playwright.sync_api import sync_playwright

BASE_URL = "https://www.magicbricks.com/property-for-sale/residential-real-estate?cityName=Indore"

MAX_PAGES = 25

all_links = set()

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    for page_num in range(1, MAX_PAGES + 1):

        url = f"{BASE_URL}&page={page_num}"
        print(f"\nOpening Page {page_num}")

        page.goto(url, timeout=60000)
        page.wait_for_selector("div.mb-srp__card")

        cards = page.locator("div.mb-srp__card").all()

        for card in cards:

            anchor = card.locator("a[href*='propertyDetails']").first

            if anchor:
                href = anchor.get_attribute("href")

                if href:
                    if href.startswith("/"):
                        href = "https://www.magicbricks.com" + href

                    all_links.add(href)

        print("Links so far:", len(all_links))

    browser.close()

with open("indore_buy_links.txt", "w") as f:
    for link in all_links:
        f.write(link + "\n")

print("\n✅ Buy property links saved:", len(all_links))