import asyncio
import json
import time

from playwright.async_api import async_playwright

url = "https://rabbil.com/"


async def main():
    api_logs = []

    start_time = {}

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        # Network Activity

        # Response Event
        async def on_request(req):
            if req.resource_type in ("xhr", "fetch") and "cdn-cgi" not in req.url:
                start_time[req] = time.perf_counter()

        async def on_response(resp):
            if resp.request.resource_type in ("xhr", "fetch") and "cdn-cgi" not in resp.url:
                req = resp.request
                req_url = req.url
                method = req.method
                status = resp.status
                req_body = req.post_data

                start = start_time.pop(req, None)
                end = time.perf_counter()

                duraton_ms = round((end - start) * 1000,2) if start else 0

                try:
                    res_body = await resp.json()
                except Exception:
                    res_body = None

                api_logs.append({
                    "method": method,
                    "url": req_url,
                    "duration_ms": duraton_ms,
                    "status": status,
                    "res_body": res_body,
                    "req_body": req_body,
                })

        page.on("request", on_request)

        page.on("response", on_response)

        await page.goto(url, wait_until="domcontentloaded")
        await page.wait_for_timeout(5000)

        with open("api_logs_with_duration.json", "w", encoding="utf-8") as file:
            json.dump(api_logs, file, ensure_ascii=False, indent=4)

        print("Done")
        await browser.close()

asyncio.run(main())