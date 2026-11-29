from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    EMAIL_FIELD = (By.XPATH, '//label[text()="Email"]/parent::*//input')
    PASSWORD_FIELD = (By.XPATH, '//label[text()="Пароль"]/parent::*//input')
    LOGIN_BUTTON = (By.XPATH, '//button[text()="Войти"]')
    REGISTER_LINK = (By.XPATH, '//a[text()="Зарегистрироваться"]')

    def fill_email(self, email):
        self.find_element(self.EMAIL_FIELD).send_keys(email)

    def fill_password(self, password):
        self.find_element(self.PASSWORD_FIELD).send_keys(password)

    def submit_login(self):
        self.click(self.LOGIN_BUTTON)