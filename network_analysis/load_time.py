import asyncio
import random
import time

from playwright.async_api import async_playwright

url = "https://www.daraz.com.bd/?spm=a2a0e.tm80335411.header.dhome#?"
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


async def human_think(min_time=0.3, max_time=1.5):
    await asyncio.sleep(random.uniform(min_time, max_time))


async def human_scroll(page):
    for _ in range(random.randint(5, 8)):
        await page.mouse.wheel(0, random.randint(500, 1000))
        await page.wait_for_timeout(random.randint(500, 1200))


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(user_agent=random.choice(USER_AGENTS))
        page = await context.new_page()

        await human_think(0.5, 1.5)
        print("Processing...")
        start = time.time()
        await page.goto(url, wait_until="domcontentloaded")
        end = time.time()
        load_time_ms = round((end - start) * 1000, 2)
        print(f"Loading time: {load_time_ms} ms")

        await human_think(1.0, 2.5)
        await human_scroll(page)
        await human_think(1.0, 2.0)
        print("Complete!")
        await browser.close()


asyncio.run(main())