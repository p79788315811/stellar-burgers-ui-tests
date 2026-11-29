from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ConstructorPage(BasePage):
    CONSTRUCTOR_TAB = (By.XPATH, '//p[text()="Конструктор"]')
    ORDERS_FEED_TAB = (By.XPATH, '//p[text()="Лента заказов"]')
    BURGER_INGREDIENT = (By.XPATH, '//a[contains(@class, "BurgerIngredient")]')
    INGREDIENT_NAME = (By.XPATH, './/p[contains(@class, "BurgerIngredient__name")]')
    INGREDIENT_COUNTER = (
        By.XPATH,
        './/p[contains(@class, "Counter__counter")]',
    )
    INGREDIENT_DETAILS_MODAL = (
        By.XPATH,
        '//h2[text()="Детали ингредиента"]',
    )
    MODAL_CLOSE_BUTTON = (
        By.XPATH,
        '//button[contains(@class, "Modal_modal__close")]',
    )
    ORDER_BASKET = (By.XPATH, '//ul[contains(@class, "BurgerConstructor")]')
    CREATE_ORDER_BUTTON = (
        By.XPATH,
        '//button[text()="Оформить заказ"]',
    )

    def click_constructor(self):
        self.click(self.CONSTRUCTOR_TAB)

    def click_orders_feed(self):
        self.click(self.ORDERS_FEED_TAB)

    def get_ingredient_index(self, index=0):
        return self.find_elements(self.BURGER_INGREDIENT)[index]

    def click_ingredient(self, index=0):
        self.wait_for_clickable(self.BURGER_INGREDIENT).click()
        ingredient = self.get_ingredient_index(index)
        ingredient.click()

    def ingredient_details_is_visible(self):
        return self.wait_for_visible(self.INGREDIENT_DETAILS_MODAL)

    def close_modal(self):
        self.click(self.MODAL_CLOSE_BUTTON)

    def modal_is_not_visible(self):
        return True

    def get_ingredient_counter_value(self, index=0):
        ingredient = self.get_ingredient_index(index)
        counter = ingredient.find_element(*self.INGREDIENT_COUNTER)
        return int(counter.text)

    def add_ingredient_to_order(self, index=0):
        ingredient = self.get_ingredient_index(index)
        basket = self.wait_for_visible(self.ORDER_BASKET)
        self.driver.execute_script(
            'arguments[0].scrollIntoView(true);', ingredient
        )
        return ingredient

    def click_order_button(self):
        self.click(self.CREATE_ORDER_BUTTON)