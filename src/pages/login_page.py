from dotenv import load_dotenv
import os
import sys

from src.pages.base_page import BasePage
from src.enums.selectors.login_selectors import Selectors
from src.enums.page_flag import ExpectedData
from src.enums.endpoints import Endpoints


load_dotenv()
sys.path.insert(1, os.path.join(sys.path[0], '..'))

class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self._endpoint = Endpoints.LOGIN.value

    async def authorization(self):
        await self.navigate_to()
        await self.wait_for_selector_fill(Selectors.LOGIN_USERNAME_SELECTOR.value, os.getenv("USER_NAME"))
        await self.wait_for_selector_fill(Selectors.LOGIN_PASSWORD_SELECTOR.value, os.getenv("USER_PASS"))
        await self.wait_for_selector_click(Selectors.LOGIN_LOGIN_BUTTTON_SELECTOR.value)
        await self.assert_text_present_on_page(ExpectedData.INVENTORY_PAGE.value)

    async def logout(self):
        await self.wait_for_selector_click(Selectors.LOGIN_BURGER_MENU_SELECTOR.value)
        await self.wait_for_selector_click(Selectors.LOGIN_LOGOUT_SELECTOR.value)
        await self.assert_text_present_on_page(ExpectedData.LOGIN_PAGE.value)