import allure
import pytest

from praktikum.burger import Burger
from tests.test_data import MOVE_CASES, PRICE_CASES, RECEIPT_CASES, REMOVAL_CASES


@allure.title("У нового бургера нет булочки и ингредиентов")
def test_new_burger_is_empty(burger):
    assert burger.bun is None
    assert burger.ingredients == []


@allure.title("У каждого бургера свой список ингредиентов")
def test_burgers_have_independent_ingredients(burger, ingredients):
    another_burger = Burger()

    burger.add_ingredient(ingredients[0])

    assert another_burger.ingredients == []


@allure.title("Выбранная булочка сохраняется в бургере")
def test_set_buns(burger, bun):
    burger.set_buns(bun)

    assert burger.bun is bun


@allure.title("Новая булочка заменяет ранее выбранную")
def test_set_buns_replaces_previous_bun(burger_with_bun, replacement_bun):
    burger_with_bun.set_buns(replacement_bun)

    assert burger_with_bun.bun is replacement_bun


@allure.title("Ингредиенты сохраняются в порядке добавления")
def test_add_ingredient(burger, ingredients):
    sauce, filling, _ = ingredients

    burger.add_ingredient(sauce)
    burger.add_ingredient(filling)

    assert burger.ingredients == [sauce, filling]


@allure.title("Удаление ингредиента по индексу {index}")
@pytest.mark.parametrize("index, expected_order", REMOVAL_CASES)
def test_remove_ingredient(burger_with_ingredients, ingredients, index, expected_order):
    burger_with_ingredients.remove_ingredient(index)

    assert burger_with_ingredients.ingredients == [ingredients[i] for i in expected_order]


@allure.title("Перемещение ингредиента с позиции {index} на позицию {new_index}")
@pytest.mark.parametrize("index, new_index, expected_order", MOVE_CASES)
def test_move_ingredient(
    burger_with_ingredients, ingredients, index, new_index, expected_order
):
    burger_with_ingredients.move_ingredient(index, new_index)

    assert burger_with_ingredients.ingredients == [ingredients[i] for i in expected_order]


@allure.title("Удаление по недопустимому индексу {index} сохраняет состав")
@pytest.mark.parametrize("index", [3, -4])
def test_remove_ingredient_with_invalid_index(burger_with_ingredients, ingredients, index):
    with pytest.raises(IndexError):
        burger_with_ingredients.remove_ingredient(index)

    assert burger_with_ingredients.ingredients == ingredients


@allure.title("Перемещение с недопустимого индекса {index} сохраняет состав")
@pytest.mark.parametrize("index", [3, -4])
def test_move_ingredient_with_invalid_index(burger_with_ingredients, ingredients, index):
    with pytest.raises(IndexError):
        burger_with_ingredients.move_ingredient(index, 0)

    assert burger_with_ingredients.ingredients == ingredients


@allure.title("Расчёт цены бургера с {ingredient_count} ингредиентами")
@pytest.mark.parametrize("ingredient_count, expected_price", PRICE_CASES)
def test_get_price(burger_with_bun, ingredients, ingredient_count, expected_price):
    for ingredient in ingredients[:ingredient_count]:
        burger_with_bun.add_ingredient(ingredient)

    assert burger_with_bun.get_price() == expected_price


@allure.title("Формирование чека бургера с {ingredient_count} ингредиентами")
@pytest.mark.parametrize(
    "ingredient_count, expected_lines",
    RECEIPT_CASES,
    ids=["bun_only", "sauce_and_filling"],
)
def test_get_receipt(burger_with_bun, ingredients, ingredient_count, expected_lines):
    for ingredient in ingredients[:ingredient_count]:
        burger_with_bun.add_ingredient(ingredient)

    assert burger_with_bun.get_receipt().split("\n") == expected_lines


@allure.title("Цена и чек обновляются после изменения состава бургера")
def test_price_and_receipt_after_editing_burger(burger_with_ingredients, bun, replacement_bun):
    burger = burger_with_ingredients
    burger.set_buns(bun)
    assert burger.get_price() == 314.5

    burger.set_buns(replacement_bun)
    burger.remove_ingredient(1)
    burger.move_ingredient(1, 0)

    assert burger.get_price() == 440.5
    assert burger.get_receipt() == (
        "(==== white bun ====)\n"
        "= sauce sour cream =\n"
        "= sauce hot sauce =\n"
        "(==== white bun ====)\n\n"
        "Price: 440.5"
    )
