from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class OrderFeedPage(BasePage):
    ORDERS_FEED_TAB = (By.XPATH, '//p[text()="Лента заказов"]')
    ORDERS_ALL_TIME = (By.XPATH, '//p[text()="Выполнено за всё время:"]/../following-sibling::*//*[contains(@class, "order")]')
    ORDER_FEED_COUNTER_TOTAL = (
        By.XPATH,
        '//h2[text()="Выполнено за всё время:"]/following-sibling::*[contains(@class,"OrderFeed")]',
    )
    ORDER_IN_PROGRESS_LIST = (
        By.XPATH,
        '//p[text()="В работе:"]/following-sibling::ul',
    )
    ALL_ORDERS_LIST = (By.XPATH, '//ul[contains(@class, "OrderFeed")]')

    def open_feed(self):
        self.click(self.ORDERS_FEED_TAB)

    def get_all_time_counter(self):
        return int(self.get_text(self.ORDER_FEED_COUNTER_TOTAL))