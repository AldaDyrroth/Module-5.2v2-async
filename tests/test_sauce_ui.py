from dotenv import load_dotenv
import os
import sys
import pytest
import pytest_asyncio

from src.pages.inventory_page import InventoryPage
from src.pages.cart_page import CartPage
from src.pages.checkout_page import CheckoutPage
from src.pages.login_page import LoginPage
from src.scenarios.souce_scenarios import PositiveScenarios, NegativeScenarios


load_dotenv()
sys.path.insert(1, os.path.join(sys.path[0], '..'))


@pytest_asyncio.fixture(scope="function")
async def page(async_browser):
    page = await async_browser.new_page()
    yield page
    await page.close()

@pytest_asyncio.fixture
async def async_scenarios_souce(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    cart_page = CartPage(page)
    checkout_page = CheckoutPage(page)
    yield PositiveScenarios(inventory_page, cart_page, checkout_page, login_page)

@pytest_asyncio.fixture
async def negative_scenarios_souce(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    cart_page = CartPage(page)
    checkout_page = CheckoutPage(page)
    yield NegativeScenarios(inventory_page, cart_page, checkout_page, login_page)



@pytest.mark.asyncio
class TestSouce:

    async def test_success_purchase(self, async_scenarios_souce):
        await async_scenarios_souce.success_purchase(os.getenv("USER_NAME"), os.getenv("USER_PASS"))

    async def test_save_goods_in_cart(self, async_scenarios_souce):
        await async_scenarios_souce.save_cart_at_session(os.getenv("USER_NAME"), os.getenv("USER_PASS"), 5)

    @pytest.mark.removing
    async def test_remove_items_from_inventory(self, async_scenarios_souce):
        await async_scenarios_souce.remove_items_from_inventory(os.getenv("USER_NAME"), os.getenv("USER_PASS"))

    @pytest.mark.removing
    async def test_remove_items_from_cart(self, async_scenarios_souce):
        await async_scenarios_souce.remove_items_from_cart(os.getenv("USER_NAME"), os.getenv("USER_PASS"))

    async def test_reset_app(self, async_scenarios_souce):
        await async_scenarios_souce.reset_app(os.getenv("USER_NAME"), os.getenv("USER_PASS"))

    async def test_fill_user_creds(self, negative_scenarios_souce):
        await negative_scenarios_souce.input_space_in_creds(os.getenv("USER_NAME"), os.getenv("USER_PASS"))



