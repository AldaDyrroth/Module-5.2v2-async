from enum import Enum


class CheckoutSelectors(Enum):

    CHECKOUT_FIRSTNAME_SELECTOR = '#first-name'
    CHECKOUT_LASTNAME_SELECTOR = '#last-name'
    CHECKOUT_POSTAL_CODE_SELECTOR = '#postal-code'
    CHECKOUT_CONTINUE_SELECTOR = '#continue'
    CHECKOUT_CANCEL_SELECTOR = '#cancel' #error-message-container error
    CHECKOUT_ERROR_SELECTOR = "[data-test='error']"
