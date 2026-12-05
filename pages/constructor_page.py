import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from data.config import BASE_URL, DEFAULT_TIMEOUT
from pages.base_page import BasePage


class ConstructorPage(BasePage):
    CONSTRUCTOR_TAB = (By.XPATH, '//p[text()="Конструктор"]')
    ORDERS_FEED_TAB = (By.XPATH, '//p[text()="Лента Заказов"]')
    BURGER_INGREDIENT = (By.XPATH, '//a[contains(@class, "BurgerIngredient")]')
    INGREDIENT_COUNTER = (
        By.XPATH,
        './/p[contains(@class, "counter_counter__num__")]',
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
    ORDER_MODAL = (By.XPATH, '//div[contains(@class, "Modal_modal_overlay")]')
    ACTIVE_TAB = (By.XPATH, '//p[text()="Конструктор"]/ancestor::a')
    ORDER_NUMBER = (By.XPATH, '//h2[contains(@class, "Modal_modal__title")]')

    def open_constructor(self):
        self.open_url(BASE_URL)

    @allure.step('Открыть раздел «Конструктор»')
    def click_constructor(self):
        link = self.wait_for_clickable(self.CONSTRUCTOR_TAB)
        self.js_click_element(link)

    @allure.step('Открыть раздел «Лента заказов»')
    def click_orders_feed(self):
        link = self.wait_for_clickable(self.ORDERS_FEED_TAB)
        self.js_click_element(link)

    @allure.step('Проверить, что вкладка «Конструктор» активна')
    def constructor_tab_is_active(self):
        active_tab = self.find_element(self.ACTIVE_TAB)
        return '_link_active__' in active_tab.get_attribute('class')

    @allure.step('Получить URL страницы')
    def get_current_url(self):
        return self.driver.current_url

    def get_ingredient_index(self, index=0):
        return self.find_elements(self.BURGER_INGREDIENT)[index]

    @allure.step('Кликнуть по ингредиенту под номером {index}')
    def click_ingredient(self, index=0):
        self.wait_for_clickable(self.BURGER_INGREDIENT)
        ingredient = self.get_ingredient_index(index)
        self.js_click_element(ingredient)

    @allure.step('Проверить, что открылось окно с деталями ингредиента')
    def ingredient_details_is_visible(self):
        return self.wait_for_visible(self.INGREDIENT_DETAILS_MODAL)

    @allure.step('Закрыть модальное окно крестиком')
    def close_modal(self):
        self.click(self.MODAL_CLOSE_BUTTON)

    @allure.step('Проверить, что окно с деталями ингредиента закрыто')
    def ingredient_details_is_not_visible(self):
        return self.wait_for_invisible(self.INGREDIENT_DETAILS_MODAL)

    @allure.step('Получить значение счётчика ингредиента {index}')
    def get_ingredient_counter_value(self, index=0):
        ingredient = self.get_ingredient_index(index)
        counter = ingredient.find_element(*self.INGREDIENT_COUNTER)
        return int(counter.text)

    @allure.step('Дождаться увеличения счётчика ингредиента {index} выше {prev_value}')
    def wait_for_counter_greater_than(self, prev_value, index=0, timeout=60):
        def _condition(_driver):
            try:
                return self.get_ingredient_counter_value(index) > prev_value
            except Exception:
                return False
        self.wait_until(_condition, timeout=timeout)

    @allure.step('Добавить ингредиент {index} в заказ {quantity} раз')
    def add_ingredient_to_basket(self, index, quantity=1):
        ingredient = self.get_ingredient_index(index)
        basket = self.wait_for_visible(self.ORDER_BASKET)
        for _ in range(quantity):
            self.drag_and_drop(ingredient, basket)

    @allure.step('Нажать кнопку «Оформить заказ»')
    def click_order_button(self):
        self.wait_for_invisible(self.ORDER_MODAL)
        btn = self.wait_for_clickable(self.CREATE_ORDER_BUTTON)
        self.js_click_element(btn)

    @allure.step('Дождаться модального окна заказа и закрыть его')
    def close_order_modal(self):
        self.wait_for_visible(self.ORDER_MODAL)
        for button in self.find_elements(self.MODAL_CLOSE_BUTTON):
            if button.is_displayed():
                self.js_click_element(button)
                break
        self.wait_for_invisible(self.ORDER_MODAL)

    @allure.step('Получить номер созданного заказа')
    def get_order_number(self):
        def _real_number(_driver):
            text = self.get_text(self.ORDER_NUMBER)
            return text if text and int(text) != 9999 else False
        return WebDriverWait(self.driver, 30).until(_real_number)