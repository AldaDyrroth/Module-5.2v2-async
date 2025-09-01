from src.pages.base_page import BasePage
from src.enums.web_metadata import WebData
from src.enums.endpoints import Endpoints
from src.enums.page_selectors import Selectors
from src.enums.page_flag import ExpectedData
from src.utils.decorators import Deco


class CartPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self._endpoint = Endpoints.CART.value

    @Deco.count_of_calls
    async def remove_item_from_cart(self):
        await self.wait_for_selector_click(Selectors.CART_REMOVE_SELECTOR.value)

    async def continue_shopping(self):
        await self.wait_for_selector_click(Selectors.CART_RETURN_SELECTOR.value)
        await self.assert_text_present_on_page(ExpectedData.INVENTORY_PAGE.value)

    async def go_to_checkout_cart(self):
        await self.wait_for_selector_click(Selectors.CART_CHECKOUT_SELECTOR.value)
        await self.assert_text_present_on_page(ExpectedData.CHECKOUT_STEP_ONE.value)

    async def check_count_items(self, count):
        await self.assert_count_of_elements(Selectors.CART_ITEM_SELECTOR.value, count)