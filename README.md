# Задание 1: Юнит-тесты

## Автотесты для проверки программы, которая помогает заказать бургер в Stellar Burgers

Созданы юнит-тесты, покрывающие классы `Bun`, `Burger`, `Ingredient`, `Database`,
а также точку входа `praktikum.py`.

Процент покрытия — 100% (отчёт: `htmlcov/index.html`).

В тестах используются:

- моки (`unittest.mock.MagicMock`) — для изоляции `Burger` от реальных булочек
  и ингредиентов, а также для проверки вызовов методов;
- параметризация (`pytest.mark.parametrize`) — для проверки разных наборов
  цен, ингредиентов и сценариев перемещения/удаления.

## Структура проекта

- `praktikum` — пакет, содержащий код программы;
- `tests` — пакет, содержащий тесты, разделённые по классам:
  - `test_bun.py` — тесты класса `Bun`;
  - `test_burger.py` — тесты класса `Burger`;
  - `test_database.py` — тесты класса `Database`;
  - `test_ingredient.py` — тесты класса `Ingredient`;
  - `test_praktikum.py` — тест точки входа программы.

## Запуск автотестов

**Установка зависимостей**

> `$ python -m pip install -r requirements.txt`

**Запуск автотестов**

> `$ python -m pytest`

**Запуск автотестов и создание отчёта о покрытии**

> `$ python -m pytest --cov=praktikum --cov-report=term-missing --cov-report=html`

HTML-отчёт о покрытии сохраняется в `htmlcov/index.html`.
