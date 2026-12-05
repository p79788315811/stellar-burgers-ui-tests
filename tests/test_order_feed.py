import json
import random
import string
import urllib.request

import allure
import pytest

from data.config import BASE_URL
from pages.constructor_page import ConstructorPage
from pages.login_page import LoginPage


@allure.feature('Раздел «Лента заказов»')
class TestOrderFeed:
    @allure.title('Счётчик «Выполнено за всё время» увеличивается после заказа')
    def test_all_time_counter_increases_after_order(self, browser, constructor_page, login_page, order_feed_page):
        login_page.open_login()
        constructor_page.click_orders_feed()

        counter_before = order_feed_page.get_all_time_counter()

        self._place_order(browser, constructor_page, login_page)
        constructor_page.click_orders_feed()
        browser.refresh()

        order_feed_page.wait_for_counter_greater_than(
            order_feed_page.ORDER_FEED_COUNTER_TOTAL, counter_before
        )
        counter_after = order_feed_page.get_all_time_counter()
        assert counter_after > counter_before

    @allure.title('Счётчик «Выполнено за сегодня» увеличивается после заказа')
    def test_today_counter_increases_after_order(self, browser, constructor_page, login_page, order_feed_page):
        login_page.open_login()
        constructor_page.click_orders_feed()

        today_before = order_feed_page.get_counter_value(order_feed_page.ORDER_TODAY_COUNTER)

        self._place_order(browser, constructor_page, login_page)
        constructor_page.click_orders_feed()
        browser.refresh()

        order_feed_page.wait_for_counter_greater_than(
            order_feed_page.ORDER_TODAY_COUNTER, today_before
        )
        today_after = order_feed_page.get_counter_value(order_feed_page.ORDER_TODAY_COUNTER)
        assert today_after > today_before

    @allure.title('Номер нового заказа появляется в разделе «В работе»')
    def test_new_order_number_in_progress(self, browser, constructor_page, login_page, order_feed_page):
        login_page.open_login()
        order_number = int(self._place_order(browser, constructor_page, login_page))

        constructor_page.click_orders_feed()

        in_progress_numbers = order_feed_page.get_in_progress_numbers()
        assert order_number in in_progress_numbers

    def _place_order(self, browser, constructor_page, login_page):
        email, password = _register_via_api()
        login_page.open_login()
        login_page.fill_email(email)
        login_page.fill_password(password)
        login_page.submit_login()

        constructor_page.add_ingredient_to_basket(0)
        constructor_page.add_ingredient_to_basket(1)
        constructor_page.add_ingredient_to_basket(2)
        constructor_page.click_order_button()
        order_number = constructor_page.get_order_number()
        constructor_page.close_order_modal()
        return order_number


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