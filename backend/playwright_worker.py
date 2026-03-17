import asyncio
from playwright.async_api import async_playwright

async def extract_content(url, selector=None):
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto(url)
        await page.wait_for_load_state('networkidle')
        content = None
        if selector:
            try:
                content = await page.inner_text(selector)
            except Exception:
                content = None
        if not content:
            content = await page.content()
        await browser.close()
        return content

# Example usage:
# asyncio.run(extract_content('https://example.com', 'h1'))
