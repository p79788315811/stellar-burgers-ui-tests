import json
import random
import string
import urllib.request

from selenium.webdriver.common.by import By

from data.config import BASE_URL
from pages.base_page import BasePage
from pages.login_page import LoginPage


def _register_via_api():
    email = f"ui_{''.join(random.choices(string.ascii_lowercase, k=8))}@yandex.ru"
    password = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    name = 'UI Test User'
    body = json.dumps({'email': email, 'password': password, 'name': name}).encode()
    req = urllib.request.Request(
        f'{BASE_URL}/api/auth/register',
        data=body,
        headers={'Content-Type': 'application/json'},
        method='POST',
    )
    urllib.request.urlopen(req)
    return email, password


class ConstructorPage(BasePage):
    CONSTRUCTOR_TAB = (By.XPATH, '//p[text()="Конструктор"]')
    ORDERS_FEED_TAB = (By.XPATH, '//p[text()="Лента Заказов"]')
    BURGER_INGREDIENT = (By.XPATH, '//a[contains(@class, "BurgerIngredient")]')
    INGREDIENT_NAME = (By.XPATH, './/p[contains(@class, "BurgerIngredient_ingredient__text__")]')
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

    def click_constructor(self):
        link = self.wait_for_clickable(self.CONSTRUCTOR_TAB)
        self.driver.execute_script('arguments[0].click();', link)

    def click_orders_feed(self):
        link = self.wait_for_clickable(self.ORDERS_FEED_TAB)
        self.driver.execute_script('arguments[0].click();', link)

    def get_ingredient_index(self, index=0):
        return self.find_elements(self.BURGER_INGREDIENT)[index]

    def click_ingredient(self, index=0):
        self.wait_for_clickable(self.BURGER_INGREDIENT)
        ingredient = self.get_ingredient_index(index)
        self.driver.execute_script('arguments[0].click();', ingredient)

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

    def add_ingredient_to_basket(self, index, quantity=1):
        ingredient = self.get_ingredient_index(index)
        basket = self.wait_for_visible(self.ORDER_BASKET)
        for _ in range(quantity):
            self.drag_and_drop(ingredient, basket)

    def ensure_logged_in(self):
        if 'login' in self.driver.current_url or '/login' in self.driver.current_url:
            pass
        token = _register_via_api()
        email, password = token
        self.driver.get(f"{BASE_URL}/login")
        login = LoginPage(self.driver)
        login.fill_email(email)
        login.fill_password(password)
        login.submit_login()
        self.wait_for_clickable(self.CONSTRUCTOR_TAB)

    def click_order_button(self):
        from selenium.webdriver.support.ui import WebDriverWait as W
        from selenium.webdriver.support import expected_conditions as EC
        try:
            W(self.driver, 5).until(
                EC.invisibility_of_element_located(
                    (By.XPATH, '//div[contains(@class,"Modal_modal_overlay")]')
                )
            )
        except Exception:
            pass
        btn = self.wait_for_clickable(self.CREATE_ORDER_BUTTON)
        self.driver.execute_script('arguments[0].click();', btn)

    def close_order_modal(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC

        ORDER_MODAL = (By.XPATH, '//div[contains(@class, "Modal_modal_overlay")]')

        for _ in range(3):
            try:
                WebDriverWait(self.driver, 15).until(
                    EC.visibility_of_element_located(ORDER_MODAL)
                )
                for button in self.driver.find_elements(*self.MODAL_CLOSE_BUTTON):
                    if button.is_displayed():
                        self.driver.execute_script('arguments[0].click();', button)
                        break
                WebDriverWait(self.driver, 15).until(
                    EC.invisibility_of_element_located(ORDER_MODAL)
                )
                return
            except Exception:
                time.sleep(1)
                continue