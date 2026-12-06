import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class OrderFeedPage(BasePage):
    ORDERS_FEED_TAB = (By.XPATH, '//p[text()="Лента Заказов"]')
    ORDER_FEED_COUNTER_TOTAL = (
        By.XPATH,
        '//p[contains(translate(text(),"ё","е"),"Выполнено за все время")]'
        '/following-sibling::*[contains(@class,"OrderFeed_number")]',
    )
    ORDER_TODAY_COUNTER = (
        By.XPATH,
        '//p[text()="Выполнено за сегодня:"]'
        '/following-sibling::*[contains(@class,"OrderFeed_number")]',
    )
    ORDER_IN_PROGRESS_ITEMS = (
        By.XPATH,
        '//p[text()="В работе:"]/following-sibling::ul//li',
    )

    @allure.step('Получить счётчик «Выполнено за всё время»')
    def get_all_time_counter(self):
        self.wait_for_visible(self.ORDER_FEED_COUNTER_TOTAL)
        return int(self.get_text(self.ORDER_FEED_COUNTER_TOTAL))

    @allure.step('Получить счётчик «Выполнено за сегодня»')
    def get_today_counter(self):
        self.wait_for_visible(self.ORDER_TODAY_COUNTER)
        return int(self.get_text(self.ORDER_TODAY_COUNTER))

    @allure.step('Дождаться увеличения счётчика «Выполнено за всё время» выше {prev_value}')
    def wait_for_all_time_counter_greater_than(self, prev_value, timeout=90):
        self.wait_for_counter_greater_than(self.ORDER_FEED_COUNTER_TOTAL, prev_value, timeout=timeout)

    @allure.step('Дождаться увеличения счётчика «Выполнено за сегодня» выше {prev_value}')
    def wait_for_today_counter_greater_than(self, prev_value, timeout=90):
        self.wait_for_counter_greater_than(self.ORDER_TODAY_COUNTER, prev_value, timeout=timeout)

    @allure.step('Дождаться увеличения счётчика {locator} выше {prev_value}')
    def wait_for_counter_greater_than(self, locator, prev_value, timeout=90):
        def _condition(_driver):
            try:
                elements = self.find_elements(locator)
                if not elements:
                    return False
                return int(elements[0].text) > prev_value
            except Exception:
                return False
        self.wait_until(_condition, timeout=timeout)

    @allure.step('Получить номера заказов в разделе «В работе»')
    def get_in_progress_numbers(self):
        return [int(item.text) for item in self.find_elements(self.ORDER_IN_PROGRESS_ITEMS)]