from src.pages.base_page import BasePage
from src.enums.web_metadata import WebData
from src.enums.page_selectors import Selectors
from src.enums.page_flag import ExpectedData
from src.enums.endpoints import Endpoints



class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self._endpoint = Endpoints.LOGIN.value

    async def authorization(self, username, password):
        await self.navigate_to()
        await self.wait_for_selector_fill(Selectors.LOGIN_USERNAME_SELECTOR.value, username)
        await self.wait_for_selector_fill(Selectors.LOGIN_PASSWORD_SELECTOR.value, password)
        await self.wait_for_selector_click(Selectors.LOGIN_LOGIN_BUTTTON_SELECTOR.value)
        await self.assert_text_present_on_page(ExpectedData.INVENTORY_PAGE.value)

    async def logout(self):
        await self.wait_for_selector_click(Selectors.LOGIN_BURGER_MENU_SELECTOR.value)
        await self.wait_for_selector_click(Selectors.LOGIN_LOGOUT_SELECTOR.value)
        await self.assert_text_present_on_page(ExpectedData.LOGIN_PAGE.value)