from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class RegistrationPage(BasePage):
    NAME_FIELD = (By.XPATH, '//label[text()="Имя"]/parent::*//input')
    EMAIL_FIELD = (By.XPATH, '//label[text()="Email"]/parent::*//input')
    PASSWORD_FIELD = (By.XPATH, '//label[text()="Пароль"]/parent::*//input')
    REGISTER_BUTTON = (By.XPATH, '//button[text()="Зарегистрироваться"]')
    LOGIN_LINK = (By.XPATH, '//a[text()="Войти"]')

    def fill_name(self, name):
        self.find_element(self.NAME_FIELD).send_keys(name)

    def fill_email(self, email):
        self.find_element(self.EMAIL_FIELD).send_keys(email)

    def fill_password(self, password):
        self.find_element(self.PASSWORD_FIELD).send_keys(password)

    def submit_registration(self):
        self.click(self.REGISTER_BUTTON)

    def click_login_link(self):
        self.click(self.LOGIN_LINK)