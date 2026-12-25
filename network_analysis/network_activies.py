import asyncio
import random
from playwright.async_api import async_playwright

url = "https://rabbil.com/"


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        # Network Activity

        # Request Event
        async def on_request(req):
            if "/api/" in req.url:
                print(f"Request Method: {req.method} -----> Request URL: {req.url}")

        # Response Event
        async def on_response(resp):
            if "/api/" in resp.url:
                print(f"Response Status: {resp.status} <----- Response URL: {resp.url}")


        page.on("request", on_request)
        page.on("response", on_response)

        await page.goto(url, wait_until="domcontentloaded")
        await page.wait_for_timeout(5000)

        print("Done")
        await browser.close()

asyncio.run(main())