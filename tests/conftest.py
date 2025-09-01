from playwright.async_api import async_playwright

import pytest


@pytest.fixture
async def async_browser():
    async with async_playwright() as a:
        browser = await a.chromium.launch(headless=False)
        yield browser
        await browser.close()

def pytest_configure(config):
    config.addinivalue_line(
        "markers", "auth: тесты авторизации"
    )
    config.addinivalue_line(
        "markers", "e2e: сквозные тесты"
    )
    config.addinivalue_line(
        "markers", "removing: удаление товаров"
    )

def pytest_collection_modifyitems(config, items):
    for item in items:
        if "slow" in item.keywords:
            item.add_marker(pytest.mark.skip(reason="Пропускаем медленные тесты"))

def pytest_runtest_setup(item):
    if "need_env" in item.keywords and not os.getenv("MY_ENV_VAR"):
        pytest.skip("Требуется переменная окружения MY_ENV_VAR")

