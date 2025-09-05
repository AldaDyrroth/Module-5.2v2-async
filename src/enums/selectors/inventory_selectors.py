from enum import Enum


class InventorySelectors(Enum):

    INVENTORY_GOOD_SELECTOR = ".inventory_item >> text='Add to cart'"
    INVENTORY_GOOD_2_SELECTOR = ".inventory_item >> text='Sauce Labs Bolt T-Shirt'"
    INVENTORY_RED_MARK_SELECTOR = '.shopping_cart_badge'
    INVENTORY_SHOPPING_CART_SELECTOR = '#shopping_cart_container'
    INVENTORY_REMOVE_SELECTOR = ".inventory_item >> text='Remove'"
    INVENTORY_SORTING_SELECTOR = ".product_sort_container"
    INVENTORY_SORT_PARAM_PRICE_SELECTOR = ".product_sort_container >> text='Price (low to high)'"
    INVENTORY_SORT_PARAM_NAME_SELECTOR = ".product_sort_container >> text='Price (low to high)'"
    INVENTORY_BURGER_MENU_SELECTOR = "#react-burger-menu-btn"
    INVENTORY_RESET_SELECTOR = "#reset_sidebar_link"
    INVENTORY_CLOSE_BURGER_SELECTOR = "#react-burger-cross-btn"
