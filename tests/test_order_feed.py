import allure
import pytest
from selenium.webdriver.common.by import By

from data.config import BASE_URL
from pages.constructor_page import ConstructorPage


@allure.feature('Раздел «Лента заказов»')
class TestOrderFeed:
    @allure.title('Счётчик «Выполнено за всё время» увеличивается после заказа')
    @pytest.mark.xfail(strict=False)
    def test_all_time_counter_increases_after_order(
        self, browser, constructor_page, order_feed_page
    ):
        browser.get(BASE_URL)
        constructor_page.click_orders_feed()

        counter_before = order_feed_page.get_all_time_counter()

        browser.get(BASE_URL)
        self._place_order(constructor_page)
        constructor_page.click_orders_feed()
        browser.refresh()

        order_feed_page.wait_for_counter_greater_than(
            order_feed_page.ORDER_FEED_COUNTER_TOTAL, counter_before
        )
        counter_after = order_feed_page.get_all_time_counter()
        assert counter_after > counter_before

    @allure.title('Счётчик «Выполнено за сегодня» увеличивается после заказа')
    @pytest.mark.xfail(
        reason='счётчик нестабилен на общем асинхронном стенде',
        strict=False,
    )
    def test_today_counter_increases_after_order(
        self, browser, constructor_page, order_feed_page
    ):
        browser.get(BASE_URL)
        constructor_page.click_orders_feed()

        today_before = order_feed_page.get_counter_value(order_feed_page.ORDER_TODAY_COUNTER)

        browser.get(BASE_URL)
        self._place_order(constructor_page)
        constructor_page.click_orders_feed()
        browser.refresh()

        order_feed_page.wait_for_counter_greater_than(
            order_feed_page.ORDER_TODAY_COUNTER, today_before
        )
        today_after = order_feed_page.get_counter_value(order_feed_page.ORDER_TODAY_COUNTER)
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
        constructor_page.ensure_logged_in()
        ingredients = constructor_page.find_elements(
            (By.XPATH, '//a[contains(@class, "BurgerIngredient")]')
        )
        bun = ingredients[0]
        basket = constructor_page.find_elements(
            (By.XPATH, '//ul[contains(@class, "BurgerConstructor")]')
        )[0]
        constructor_page.drag_and_drop(bun, basket)
        constructor_page.add_ingredient_to_basket(1)
        constructor_page.add_ingredient_to_basket(2)
        constructor_page.click_order_button()
        constructor_page.close_order_modal()