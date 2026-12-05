from unittest.mock import MagicMock

import pytest

from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import (
    INGREDIENT_TYPE_FILLING,
    INGREDIENT_TYPE_SAUCE,
)


@pytest.fixture
def burger():
    return Burger()


class TestBurger:
    def test_new_burger_has_no_bun_and_no_ingredients(self):
        burger = Burger()

        assert burger.bun is None
        assert burger.ingredients == []

    def test_set_buns_sets_bun(self, burger):
        bun = MagicMock(spec=Bun)

        burger.set_buns(bun)

        assert burger.bun is bun

    def test_set_buns_replaces_previous_bun(self, burger):
        old_bun = MagicMock(spec=Bun)
        new_bun = MagicMock(spec=Bun)

        burger.set_buns(old_bun)
        burger.set_buns(new_bun)

        assert burger.bun is new_bun

    @pytest.mark.parametrize("ingredients_count", [1, 2, 3])
    def test_add_ingredient_appends_ingredients_in_order(
        self, burger, ingredients_count
    ):
        ingredients = [
            MagicMock(spec=Ingredient) for _ in range(ingredients_count)
        ]

        for ingredient in ingredients:
            burger.add_ingredient(ingredient)

        assert burger.ingredients == ingredients
        assert len(burger.ingredients) == ingredients_count

    @pytest.mark.parametrize("index", [0, 1, 2, -1])
    def test_remove_ingredient_removes_item_by_index(self, burger, index):
        ingredients = [MagicMock(spec=Ingredient) for _ in range(3)]
        for ingredient in ingredients:
            burger.add_ingredient(ingredient)
        expected = ingredients.copy()

        expected.pop(index)
        burger.remove_ingredient(index)

        assert burger.ingredients == expected

    @pytest.mark.parametrize(
        "index, new_index, expected_order",
        [
            (0, 0, [0, 1, 2, 3]),
            (0, 2, [1, 2, 0, 3]),
            (0, 3, [1, 2, 3, 0]),
            (1, 3, [0, 2, 3, 1]),
            (2, 0, [2, 0, 1, 3]),
            (3, 0, [3, 0, 1, 2]),
        ],
    )
    def test_move_ingredient_changes_order(
        self, burger, index, new_index, expected_order
    ):
        ingredients = [MagicMock(spec=Ingredient) for _ in range(4)]
        for ingredient in ingredients:
            burger.add_ingredient(ingredient)

        burger.move_ingredient(index, new_index)

        assert [id(ingredient) for ingredient in burger.ingredients] == [
            id(ingredients[position]) for position in expected_order
        ]

    @pytest.mark.parametrize(
        "bun_price, ingredient_prices, expected_price",
        [
            (100, [], 200),
            (0, [], 0),
            (100, [50], 250),
            (100, [100, 200, 300], 800),
            (12.5, [7.5, 30.0], 62.5),
        ],
    )
    def test_get_price_sums_double_bun_price_and_ingredients(
        self, bun_price, ingredient_prices, expected_price
    ):
        bun = MagicMock(spec=Bun)
        bun.get_price.return_value = bun_price
        burger = Burger()
        burger.set_buns(bun)
        ingredients = []

        for price in ingredient_prices:
            ingredient = MagicMock(spec=Ingredient)
            ingredient.get_price.return_value = price
            burger.add_ingredient(ingredient)
            ingredients.append(ingredient)

        price = burger.get_price()

        assert price == pytest.approx(expected_price)
        bun.get_price.assert_called_once_with()
        for ingredient in ingredients:
            ingredient.get_price.assert_called_once_with()

    @pytest.mark.parametrize(
        "bun_name, bun_price, ingredients_data, expected_receipt",
        [
            (
                "black bun",
                100,
                [],
                "(==== black bun ====)\n"
                "(==== black bun ====)\n"
                "\n"
                "Price: 200",
            ),
            (
                "white bun",
                200,
                [(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)],
                "(==== white bun ====)\n"
                "= sauce hot sauce =\n"
                "(==== white bun ====)\n"
                "\n"
                "Price: 500",
            ),
            (
                "red bun",
                300,
                [
                    (INGREDIENT_TYPE_SAUCE, "chili sauce", 300),
                    (INGREDIENT_TYPE_FILLING, "cutlet", 100),
                ],
                "(==== red bun ====)\n"
                "= sauce chili sauce =\n"
                "= filling cutlet =\n"
                "(==== red bun ====)\n"
                "\n"
                "Price: 1000",
            ),
        ],
    )
    def test_get_receipt_returns_formatted_receipt(
        self, bun_name, bun_price, ingredients_data, expected_receipt
    ):
        bun = MagicMock(spec=Bun)
        bun.get_name.return_value = bun_name
        bun.get_price.return_value = bun_price
        burger = Burger()
        burger.set_buns(bun)

        for ingredient_type, name, price in ingredients_data:
            ingredient = MagicMock(spec=Ingredient)
            ingredient.get_type.return_value = ingredient_type
            ingredient.get_name.return_value = name
            ingredient.get_price.return_value = price
            burger.add_ingredient(ingredient)

        receipt = burger.get_receipt()

        assert receipt == expected_receipt
        assert bun.get_name.call_count == 2
        bun.get_price.assert_called_once_with()
