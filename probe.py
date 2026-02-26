import asyncio
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup

async def probe_findamasters():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        print("Navigating to FindAMasters...")
        await page.goto('https://www.findamasters.com/masters-degrees/')
        await page.wait_for_timeout(3000)
        content = await page.content()
        soup = BeautifulSoup(content, 'html.parser')
        links = soup.find_all('a', href=True)
        print(f"Found {len(links)} links on the page.")
        for link in links[:10]:
            print(link['href'])
        await browser.close()

if __name__ == "__main__":
    asyncio.run(probe_findamasters())
