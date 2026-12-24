import asyncio
import random

from playwright.async_api import async_playwright

USER_AGENTS = [
    # Windows Chrome
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
    # Windows Edge
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36 Edg/142.0.0.0",
    # Windows Firefox
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:133.0) Gecko/20100101 Firefox/133.0",
    # Mac Chrome
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
    # Mac Safari
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.2 Safari/605.1.15",
    # Linux Chrome
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
    # Linux Firefox
    "Mozilla/5.0 (X11; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
]

KEYWORDS = ["laptop", "keyboard", "router", "monitor", "ssd"]


async def human_think(min_time=0.3, max_time=1.5):
    await asyncio.sleep(random.uniform(min_time, max_time))


async def human_type(element, text):
    await element.click()
    await human_think(0.3, 0.8)
    for char in text:
        await element.press_sequentially(char, delay=random.randint(30, 150))
    await human_think(0.3, 0.8)


async def search(page, keyword):
    await human_think(0.5, 2.0)
    await page.goto("https://www.amazon.com", wait_until="domcontentloaded")
    await human_think(1.0, 2.5)

    box = page.locator("#twotabsearchtextbox")
    await human_type(box, keyword)
    await human_think(0.5, 1.2)
    await box.press("Enter")

    await page.wait_for_selector("[data-component-type='s-search-result']", timeout=15000)
    await human_think(1.0, 2.0)
    print(keyword, "search result found")


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context(user_agent=random.choice(USER_AGENTS))

        pages = []
        for i in range(len(KEYWORDS)):
            EachPage = await context.new_page()
            pages.append(EachPage)

        tasks = []
        for i in range(len(KEYWORDS)):
            EachTask = search(pages[i], KEYWORDS[i])
            tasks.append(EachTask)

        await asyncio.gather(*tasks)
        await asyncio.sleep(50)
        await browser.close()


asyncio.run(main())