import allure

from pages.login_page import LoginPage


@allure.feature('Основная функциональность')
class TestMainFunctionality:
    @allure.title('Клик по «Конструктор» открывает конструктор')
    def test_constructor_click_opens_constructor(self, constructor_page, login_page):
        login_page.open_login()
        constructor_page.click_constructor()

        assert constructor_page.constructor_tab_is_active()

    @allure.title('Клик по «Лента заказов» открывает ленту заказов')
    def test_orders_feed_click_opens_feed(self, constructor_page):
        constructor_page.open_constructor()
        constructor_page.click_orders_feed()

        assert 'feed' in constructor_page.get_current_url()

    @allure.title('Клик по ингредиенту открывает модальное окно с деталями')
    def test_ingredient_click_opens_details_modal(self, constructor_page):
        constructor_page.open_constructor()
        constructor_page.click_ingredient(0)

        assert constructor_page.ingredient_details_is_visible()

    @allure.title('Модальное окно ингредиента закрывается крестиком')
    def test_ingredient_modal_closes_by_cross(self, constructor_page):
        constructor_page.open_constructor()
        constructor_page.click_ingredient(0)
        constructor_page.ingredient_details_is_visible()

        constructor_page.close_modal()

        assert constructor_page.ingredient_details_is_not_visible()

    @allure.title('Счётчик ингредиента увеличивается при добавлении в заказ')
    def test_ingredient_counter_increases(self, constructor_page):
        constructor_page.open_constructor()

        counter_before = constructor_page.get_ingredient_counter_value(0)

        constructor_page.add_ingredient_to_basket(0)
        constructor_page.wait_for_counter_greater_than(counter_before)

        counter_after = constructor_page.get_ingredient_counter_value(0)
        assert counter_after > counter_before