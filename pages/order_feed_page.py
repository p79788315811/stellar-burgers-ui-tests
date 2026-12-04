from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data.config import DEFAULT_TIMEOUT
from pages.base_page import BasePage


class OrderFeedPage(BasePage):
    ORDERS_FEED_TAB = (By.XPATH, '//p[text()="Лента Заказов"]')
    ORDERS_ALL_TIME = (By.XPATH, '//p[text()="Выполнено за все время:"]/../following-sibling::*//*[contains(@class, "order")]')
    ORDER_FEED_COUNTER_TOTAL = (
        By.XPATH,
        '//p[text()="Выполнено за все время:"]/following-sibling::*[contains(@class,"OrderFeed")]',
    )
    ORDER_IN_PROGRESS_LIST = (
        By.XPATH,
        '//p[text()="В работе:"]/following-sibling::ul',
    )
    ORDER_TODAY_COUNTER = (
        By.XPATH,
        '//p[text()="Выполнено за сегодня:"]/following-sibling::*[contains(@class,"OrderFeed")]',
    )
    ALL_ORDERS_LIST = (By.XPATH, '//ul[contains(@class, "OrderFeed")]')

    def open_feed(self):
        self.click(self.ORDERS_FEED_TAB)

    def get_all_time_counter(self):
        self.wait_for_visible(self.ORDER_FEED_COUNTER_TOTAL)
        return int(self.get_text(self.ORDER_FEED_COUNTER_TOTAL))

    def wait_for_counter_greater_than(self, locator, prev_value, timeout=90):
        def _condition(_driver):
            try:
                elements = self.find_elements(locator)
                if not elements:
                    return False
                return int(elements[0].text) > prev_value
            except Exception:
                return False
        WebDriverWait(self.driver, timeout).until(_condition)

    def get_counter_value(self, locator):
        self.wait_for_visible(locator)
        return int(self.get_text(locator))