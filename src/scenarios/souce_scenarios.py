from src.pages.inventory_page import InventoryPage
from src.pages.cart_page import CartPage
from src.pages.checkout_page import CheckoutPage
from src.pages.login_page import LoginPage



class PositiveScenarios:
    def __init__(self,
                 inventory: InventoryPage,
                 cart: CartPage,
                 checkout: CheckoutPage,
                 login: LoginPage,
            ):
        self.inventory = inventory
        self.cart = cart
        self.checkout = checkout
        self.login = login


    async def login_on_site(self):
        """
        Сценарий: просто логинимся
        """
        await self.login.authorization()


    async def save_cart_at_session(self, items:int = 1):
        """
        Сценарий: добавляем товар в корзину, выходим, снова логинимся и смотрим, что корзина сохранена
        """

        await self.login.authorization()
        for item in range(items):
            await self.inventory.add_item_to_cart()

        await self.login.logout()
        await self.login.authorization()
        await self.inventory.check_count_of_goods_on_inventory(items)


    async def remove_items_from_inventory(self):
        """
        Сценарий: Удаление товаров из корзины со страницы inventory
        """
        await self.login.authorization()

        await self.inventory.add_item_to_cart()
        await self.inventory.remove_item_from_cart()

        await self.inventory.go_to_cart_page()
        await self.cart.check_count_items(0)

    async def remove_items_from_cart(self):
        """
        Сценарий: Удаление товаров из корзины со страницы Cart
        """
        await self.login.authorization()

        await self.inventory.add_item_to_cart()
        await self.inventory.go_to_cart_page()

        await self.cart.remove_item_from_cart()
        await self.cart.check_count_items(0)

    async def reset_app(self):
        """
        Сценарий: Reset App State очищает весь кэш сессии со страницы inventory
        """
        items = 3
        await self.login.authorization()

        for item in range(items):
            await self.inventory.add_item_to_cart()
        await self.inventory.reset_app()
        await self.inventory.go_to_cart_page()

        await self.cart.check_count_items(0)

    async def success_purchase(self, user_data):
        """
        Сценарий: Полный путь покупки
        """
        await self.login.authorization()
        await self.inventory.add_item_to_cart()
        await self.inventory.go_to_cart_page()

        await self.cart.check_count_items(1)
        await self.cart.go_to_checkout_cart()

        await self.checkout.fill_creds(user_data)
        await self.checkout.go_to_second_step()




class NegativeScenarios:
    def __init__(self,
                 inventory: InventoryPage,
                 cart: CartPage,
                 checkout: CheckoutPage,
                 login: LoginPage,
            ):
        self.inventory = inventory
        self.cart = cart
        self.checkout = checkout
        self.login = login

    async def input_space_in_creds(self, fail_user_data):
        """
        Сценарий: Удаление товаров из корзины со страницы Cart
        """
        await self.login.authorization()
        await self.inventory.go_to_cart_page()
        await self.cart.go_to_checkout_cart()
        await self.checkout.go_to_second_step_error()
        await self.checkout.fill_creds(fail_user_data)
        await self.checkout.go_to_second_step_error()



