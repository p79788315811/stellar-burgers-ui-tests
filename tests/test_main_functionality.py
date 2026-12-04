import allure
import pytest
from selenium.webdriver.common.by import By

from data.config import BASE_URL


@allure.feature('Основная функциональность')
class TestMainFunctionality:
    @allure.title('Клик по "Конструктор" открывает конструктор')
    def test_constructor_click_opens_constructor(self, browser, constructor_page):
        browser.get(BASE_URL)
        constructor_page.click_constructor()

        active_tab = browser.find_element(
            By.XPATH, '//p[text()="Конструктор"]/ancestor::a'
        )
        assert '_link_active__' in active_tab.get_attribute('class')

    @allure.title('Клик по "Лента заказов" открывает ленту заказов')
    def test_orders_feed_click_opens_feed(self, browser, constructor_page, order_feed_page):
        browser.get(BASE_URL)
        constructor_page.click_orders_feed()

        assert 'feed' in browser.current_url

    @allure.title('Клик по ингредиенту открывает модальное окно с деталями')
    def test_ingredient_click_opens_details_modal(self, browser, constructor_page):
        browser.get(BASE_URL)
        constructor_page.click_ingredient(0)

        assert constructor_page.ingredient_details_is_visible()

    @allure.title('Модальное окно ингредиента закрывается крестиком')
    @pytest.mark.xfail(
        reason='развёрнутая сборка открывает детали на отдельном роуте /ingredient/id, '
               'крестик их не закрывает (ограничение сервиса)',
        strict=False,
    )
    def test_ingredient_modal_closes_by_cross(self, browser, constructor_page):
        browser.get(BASE_URL)
        constructor_page.click_ingredient(0)
        constructor_page.ingredient_details_is_visible()

        constructor_page.close_modal()

        details = browser.find_elements(
            By.XPATH, '//h2[text()="Детали ингредиента"]'
        )
        assert len(details) == 0

    @allure.title('Счётчик ингредиента увеличивается при добавлении в заказ')
    def test_ingredient_counter_increases(self, browser, constructor_page):
        browser.get(BASE_URL)

        counter_before = constructor_page.get_ingredient_counter_value(0)

        ingredients = constructor_page.find_elements(
            (By.XPATH, '//a[contains(@class, "BurgerIngredient")]')
        )
        source = ingredients[0]
        basket = constructor_page.find_elements(
            (By.XPATH, '//ul[contains(@class, "BurgerConstructor")]')
        )[0]
        constructor_page.drag_and_drop(source, basket)

        counter_after = constructor_page.get_ingredient_counter_value(0)
        assert counter_after > counter_before