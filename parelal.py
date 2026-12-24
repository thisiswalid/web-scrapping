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


async def human_think(min_time=0.3, max_time=1.5):
    await asyncio.sleep(random.uniform(min_time, max_time))


async def open_page(page, url):
    await human_think(0.5, 2.0)
    await page.goto(url, wait_until="domcontentloaded")
    await human_think()
    title = await page.title()
    print(f"{url} -> {title}")


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context(user_agent=random.choice(USER_AGENTS))

        urls = [
            "https://google.com",
            "https://www.youtube.com",
            "https://www.amazon.com",
            "https://www.bing.com",
            "https://www.github.com",
        ]

        # Page Create
        pages = []
        for i in range(len(urls)):
            EachPage = await context.new_page()
            pages.append(EachPage)

        # Task Create
        tasks = []
        for i in range(len(urls)):
            EachTask = open_page(pages[i], urls[i])
            tasks.append(EachTask)

        await asyncio.gather(*tasks)
        print("Done")

        await asyncio.sleep(30)
        await browser.close()


asyncio.run(main())