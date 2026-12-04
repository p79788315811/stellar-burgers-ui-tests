# Stellar Burgers — автотесты UI

Автотесты интерфейса веб-приложения Stellar Burgers (диплом, часть 2, задание 3). Паттерн **Page Object**, браузеры Chrome и Firefox, Allure-отчёт.

## Проверяемая функциональность

**Основная функциональность**
- переход по клику на «Конструктор»;
- переход по клику на «Лента заказов»;
- клик по ингредиенту открывает модальное окно с деталями;
- модальное окно закрывается крестиком;
- счётчик ингредиента увеличивается при добавлении в заказ.

**Раздел «Лента заказов»**
- счётчик «Выполнено за всё время» увеличивается после заказа;
- счётчик «Выполнено за сегодня» увеличивается после заказа;
- номер нового заказа появляется в разделе «В работе».

## Структура

- `pages/base_page.py` — базовый класс Page Object.
- `pages/constructor_page.py`, `pages/order_feed_page.py`, `pages/login_page.py`, `pages/registration_page.py` — страницы.
- `data/config.py` — базовый URL и таймауты.
- `conftest.py` — фикстуры драйверов (Chrome/Firefox).
- `tests/test_main_functionality.py`, `tests/test_order_feed.py` — тесты.

## Запуск

```bash
pip install -r requirements.txt

# Chrome (по умолчанию)
pytest tests/ --alluredir=allure-results

# Firefox
pytest tests/ --browser=firefox --alluredir=allure-results

allure serve allure-results
```

Приложение: `https://stellarburgers.education-services.ru`.