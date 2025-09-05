from src.pages.base_page import BasePage
from src.enums.endpoints import Endpoints
from src.enums.selectors.checkout_selectors import CheckoutSelectors

from src.enums.page_flag import ExpectedData

class CheckoutPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self._endpoint = Endpoints.CHECKOUT_STEP_ONE.value

    async def fill_creds(self, data):

        await self.wait_for_selector_fill(CheckoutSelectors.CHECKOUT_FIRSTNAME_SELECTOR.value, data.first_name)
        await self.wait_for_selector_fill(CheckoutSelectors.CHECKOUT_LASTNAME_SELECTOR.value, data.last_name)
        await self.wait_for_selector_fill(CheckoutSelectors.CHECKOUT_POSTAL_CODE_SELECTOR.value, data.postcode)
        await self.assert_input_value(CheckoutSelectors.CHECKOUT_POSTAL_CODE_SELECTOR.value, data.postcode)

    async def go_to_second_step(self):
        await self.wait_for_selector_click(CheckoutSelectors.CHECKOUT_CONTINUE_SELECTOR.value)
        await self.assert_text_present_on_page(ExpectedData.CHECKOUT_STEP_TWO.value)

    async def go_to_second_step_error(self):
        await self.wait_for_selector_click(CheckoutSelectors.CHECKOUT_CONTINUE_SELECTOR.value)
        await self.assert_text_present_on_page(ExpectedData.ERROR_CHECKOUT.value)
