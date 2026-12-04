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
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        try:
            WebDriverWait(self.driver, 5).until(
                EC.invisibility_of_element_located(
                    (By.XPATH, '//div[contains(@class,"Modal_modal_overlay")]')
                )
            )
        except Exception:
            pass
        button = self.wait_for_clickable(self.LOGIN_BUTTON)
        self.driver.execute_script('arguments[0].click();', button)