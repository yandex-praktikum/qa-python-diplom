import pytest
from unittest.mock import Mock

from praktikum.burger import Burger


class TestBurger:

    # Проверка создания пустого бургера
    def test_init_creates_empty_burger(self):
        burger = Burger()

        assert burger.bun is None
        assert burger.ingredients == []

    # Проверка установки булочки
    def test_set_buns_sets_bun(self):
        burger = Burger()
        bun = Mock()

        burger.set_buns(bun)

        assert burger.bun == bun

    # Проверка добавления ингредиента
    def test_add_ingredient_adds_ingredient(self):
        burger = Burger()
        ingredient = Mock()

        burger.add_ingredient(ingredient)

        assert burger.ingredients == [ingredient]

    # Проверка удаления ингредиента
    @pytest.mark.parametrize(
        "index, expected_indexes",
        [
            (0, [1, 2]),
            (1, [0, 2]),
            (2, [0, 1])
        ]
    )
    def test_remove_ingredient_removes_ingredient(
        self, index, expected_indexes
    ):
        burger = Burger()
        ingredients = [Mock(), Mock(), Mock()]
        burger.ingredients = ingredients.copy()

        burger.remove_ingredient(index)

        assert burger.ingredients == [
            ingredients[i] for i in expected_indexes
        ]

    # Проверка перемещения ингредиента
    @pytest.mark.parametrize(
        "index, new_index, expected_order",
        [
            (0, 2, [1, 2, 0]),
            (2, 0, [2, 0, 1]),
            (0, 1, [1, 0, 2]),
            (1, 2, [0, 2, 1])
        ]
    )
    def test_move_ingredient_changes_order(
        self, index, new_index, expected_order
    ):
        burger = Burger()
        ingredients = [Mock(), Mock(), Mock()]
        burger.ingredients = ingredients.copy()

        burger.move_ingredient(index, new_index)

        assert burger.ingredients == [
            ingredients[i] for i in expected_order
        ]

    # Проверка расчёта стоимости бургера
    @pytest.mark.parametrize(
        "ingredient_prices, expected_price",
        [
            ([], 200),
            ([50], 250),
            ([50, 75], 325),
            ([100, 200, 300], 800)
        ]
    )
    def test_get_price_returns_correct_price(
        self, ingredient_prices, expected_price
    ):
        burger = Burger()

        bun = Mock()
        bun.get_price.return_value = 100
        burger.set_buns(bun)

        for price in ingredient_prices:
            ingredient = Mock()
            ingredient.get_price.return_value = price
            burger.add_ingredient(ingredient)

        assert burger.get_price() == expected_price

    # Проверка формирования чека
    def test_get_receipt_returns_correct_receipt(self):
        burger = Burger()

        bun = Mock()
        bun.get_name.return_value = "black bun"
        bun.get_price.return_value = 100
        burger.set_buns(bun)

        ingredient = Mock()
        ingredient.get_type.return_value = "SAUCE"
        ingredient.get_name.return_value = "hot sauce"
        ingredient.get_price.return_value = 50
        burger.add_ingredient(ingredient)

        expected_receipt = (
            "(==== black bun ====)\n"
            "= sauce hot sauce =\n"
            "(==== black bun ====)\n"
            "\n"
            "Price: 250"
        )

        assert burger.get_receipt() == expected_receipt	
