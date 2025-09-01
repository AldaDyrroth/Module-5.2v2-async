from src.pages.base_page import BasePage
from src.enums.web_metadata import WebData
from src.enums.endpoints import Endpoints
from src.enums.page_selectors import Selectors
from src.enums.page_flag import ExpectedData
from src.utils.decorators import Deco

class InventoryPage(BasePage):

    def __init__(self, page):
        super().__init__(page)
        self._endpoint = Endpoints.INVENTORY.value

    @Deco.count_of_calls
    async def add_item_to_cart(self, item: str = None):
        await self.wait_for_selector_click(Selectors.INVENTORY_GOOD_SELECTOR.value if item is None else item)
        await self.assert_element_is_visible(Selectors.INVENTORY_RED_MARK_SELECTOR.value)

    @Deco.count_of_calls
    async def remove_item_from_cart(self):
        await self.wait_for_selector_click(Selectors.INVENTORY_REMOVE_SELECTOR.value)
        # await self.assert_element_is_not_visible(Selectors.INVENTORY_RED_MARK_SELECTOR.value)


    async def sort_items_by_price_growing(self):
        await self.wait_for_selector_click(Selectors.INVENTORY_SORTING_SELECTOR.value)
        await self.wait_for_selector_click(Selectors.INVENTORY_SORT_PARAM_PRICE_SELECTOR.value)
        await self.assert_text_in_first_element(Selectors.INVENTORY_GOOD_SELECTOR, WebData.MIN_PRICE.value)
        await self.assert_text_in_last_element(Selectors.INVENTORY_GOOD_SELECTOR, WebData.MAX_PRICE.value)

        await self.wait_for_selector_click(Selectors.INVENTORY_RED_MARK_SELECTOR.value)
        await self.assert_text_present_on_page(ExpectedData.CART_PAGE.value)

    async def sort_items_by_title_z_to_a(self):
        await self.wait_for_selector_click(Selectors.INVENTORY_SORTING_SELECTOR.value)
        await self.wait_for_selector_click(Selectors.INVENTORY_SORT_PARAM_NAME_SELECTOR.value)
        await self.assert_text_in_first_element(Selectors.INVENTORY_GOOD_SELECTOR.value, WebData.FIRST_TITLE.value)
        await self.assert_text_in_last_element(Selectors.INVENTORY_GOOD_SELECTOR.value, WebData.LAST_TITLE.value)

    async def go_to_cart_page(self):
        await self.wait_for_selector_click(Selectors.INVENTORY_SHOPPING_CART_SELECTOR.value)
        await self.assert_text_present_on_page(ExpectedData.CART_PAGE.value)

    async def check_count_of_goods_on_inventory(self, text:int = 1):
        await self.assert_text_in_element(Selectors.INVENTORY_RED_MARK_SELECTOR.value, text)

    async def reset_app(self):
        await self.wait_for_selector_click(Selectors.INVENTORY_BURGER_MENU_SELECTOR.value)
        await self.wait_for_selector_click(Selectors.INVENTORY_RESET_SELECTOR.value)
        await self.wait_for_selector_click(Selectors.INVENTORY_CLOSE_BURGER_SELECTOR.value)
