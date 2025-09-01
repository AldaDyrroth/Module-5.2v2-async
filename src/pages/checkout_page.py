from src.pages.base_page import BasePage
from src.enums.web_metadata import WebData
from src.enums.endpoints import Endpoints
from src.enums.page_selectors import Selectors
from src.enums.page_flag import ExpectedData

class CheckoutPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self._endpoint = Endpoints.CHECKOUT_STEP_ONE.value

    async def fill_creds(self, data):

        await self.wait_for_selector_fill(Selectors.CHECKOUT_FIRSTNAME_SELECTOR.value, data[0])
        await self.wait_for_selector_fill(Selectors.CHECKOUT_LASTNAME_SELECTOR.value, data[1])
        await self.wait_for_selector_fill(Selectors.CHECKOUT_POSTAL_CODE_SELECTOR.value, data[2])
        await self.assert_input_value(Selectors.CHECKOUT_POSTAL_CODE_SELECTOR.value, data[2])

    async def go_to_second_step(self):
        await self.wait_for_selector_click(Selectors.CHECKOUT_CONTINUE_SELECTOR.value)
        await self.assert_text_present_on_page(ExpectedData.CHECKOUT_STEP_TWO.value)

    async def go_to_second_step_error(self):
        await self.wait_for_selector_click(Selectors.CHECKOUT_CONTINUE_SELECTOR.value)
        await self.assert_text_present_on_page(ExpectedData.ERROR_CHECKOUT.value)
