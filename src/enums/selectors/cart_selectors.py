from enum import Enum


class CartSelectors(Enum):

    CART_REMOVE_SELECTOR = ".cart_item >> text='Remove'"
    CART_RETURN_SELECTOR = ".cart_footer >> text='Continue Shopping'"
    CART_CHECKOUT_SELECTOR = "#checkout"
    CART_ITEM_SELECTOR = "[data-test='item-quantity']"
