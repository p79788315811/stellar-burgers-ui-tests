import allure
from selenium.webdriver.common.by import By

from data.config import BASE_URL
from pages.base_page import BasePage


class LoginPage(BasePage):
    EMAIL_FIELD = (By.XPATH, '//label[text()="Email"]/parent::*//input')
    PASSWORD_FIELD = (By.XPATH, '//label[text()="Пароль"]/parent::*//input')
    LOGIN_BUTTON = (By.XPATH, '//button[text()="Войти"]')
    REGISTER_LINK = (By.XPATH, '//a[text()="Зарегистрироваться"]')
    ORDER_MODAL = (By.XPATH, '//div[contains(@class, "Modal_modal_overlay")]')

    @allure.step('Открыть страницу входа')
    def open_login(self):
        self.open_url(f'{BASE_URL}/login')

    @allure.step('Заполнить поле Email')
    def fill_email(self, email):
        self.find_element(self.EMAIL_FIELD).send_keys(email)

    @allure.step('Заполнить поле Пароль')
    def fill_password(self, password):
        self.find_element(self.PASSWORD_FIELD).send_keys(password)

    @allure.step('Нажать кнопку «Войти»')
    def submit_login(self):
        self.wait_for_invisible(self.ORDER_MODAL)
        button = self.wait_for_clickable(self.LOGIN_BUTTON)
        self.js_click_element(button)