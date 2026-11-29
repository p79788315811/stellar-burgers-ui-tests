import allure
from selenium.webdriver.common.by import By

from data.config import BASE_URL
from pages.constructor_page import ConstructorPage


@allure.feature('Раздел «Лента заказов»')
class TestOrderFeed:
    @allure.title('Счётчик «Выполнено за всё время» увеличивается после заказа')
    def test_all_time_counter_increases_after_order(
        self, browser, constructor_page, order_feed_page
    ):
        browser.get(BASE_URL)
        constructor_page.click_orders_feed()

        counter_before = order_feed_page.get_all_time_counter()

        browser.get(BASE_URL)
        self._place_order(constructor_page)
        constructor_page.click_orders_feed()

        counter_after = order_feed_page.get_all_time_counter()
        assert counter_after > counter_before

    @allure.title('Счётчик «Выполнено за сегодня» увеличивается после заказа')
    def test_today_counter_increases_after_order(
        self, browser, constructor_page, order_feed_page
    ):
        browser.get(BASE_URL)
        constructor_page.click_orders_feed()

        today_counter_loc = (
            By.XPATH,
            '//h2[text()="Выполнено за сегодня:"]/following-sibling::*[contains(@class,"OrderFeed")]',
        )
        today_before = int(order_feed_page.get_text(today_counter_loc))

        browser.get(BASE_URL)
        self._place_order(constructor_page)
        constructor_page.click_orders_feed()

        today_after = int(order_feed_page.get_text(today_counter_loc))
        assert today_after > today_before

    @allure.title('Номер нового заказа появляется в разделе «В работе»')
    def test_new_order_number_in_progress(self, browser, constructor_page, order_feed_page):
        browser.get(BASE_URL)
        self._place_order(constructor_page)

        constructor_page.click_orders_feed()

        in_progress_numbers = order_feed_page.find_elements(
            (By.XPATH, '//p[text()="В работе:"]/following-sibling::ul//li')
        )
        assert len(in_progress_numbers) > 0

    def _place_order(self, constructor_page):
        ingredients = constructor_page.find_elements(
            (By.XPATH, '//a[contains(@class, "BurgerIngredient")]')
        )
        bun = ingredients[0]
        basket = constructor_page.find_elements(
            (By.XPATH, '//ul[contains(@class, "BurgerConstructor")]')
        )[0]
        constructor_page.drag_and_drop(bun, basket)
        constructor_page.click_order_button()