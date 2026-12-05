import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from pages.constructor_page import ConstructorPage
from pages.login_page import LoginPage
from pages.order_feed_page import OrderFeedPage
from data.config import DEFAULT_TIMEOUT


def pytest_addoption(parser):
    parser.addoption(
        '--browser',
        action='store',
        default='chrome',
        help='Browser to run tests: chrome or firefox',
    )


@pytest.fixture
def browser(request):
    browser_name = request.config.getoption('--browser').lower()
    driver = _create_driver(browser_name)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()


def _create_driver(browser_name):
    if browser_name == 'firefox':
        options = FirefoxOptions()
        options.binary_location = r'C:\Program Files\Mozilla Firefox\firefox.exe'
        options.add_argument('--width=1440')
        options.add_argument('--height=900')
        return webdriver.Firefox(options=options)

    options = ChromeOptions()
    options.add_argument('--window-size=1440,900')
    driver_path = os.environ.get('CHROMEDRIVER_PATH')
    if driver_path:
        return webdriver.Chrome(options=options, service=ChromeService(executable_path=driver_path))
    return webdriver.Chrome(options=options)


@pytest.fixture
def constructor_page(browser):
    return ConstructorPage(browser)


@pytest.fixture
def login_page(browser):
    return LoginPage(browser)


@pytest.fixture
def order_feed_page(browser):
    return OrderFeedPage(browser)