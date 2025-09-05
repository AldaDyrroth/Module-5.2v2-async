from playwright.async_api import async_playwright

import pytest


@pytest.fixture
async def async_browser():
    async with async_playwright() as a:
        browser = await a.chromium.launch(headless=False)
        yield browser
        await browser.close()
