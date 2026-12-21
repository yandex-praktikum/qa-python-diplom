import pytest
from unittest.mock import Mock

from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestBurger:
    # ---------- __init__ ----------
    def test_init_default_state(self):
        burger = Burger()
        assert burger.bun is None
        assert burger.ingredients == []

    # ---------- set_buns ----------
    def test_set_buns(self):
        burger = Burger()
        bun = Mock()
        burger.set_buns(bun)
        assert burger.bun is bun

    # ---------- add_ingredient ----------
    @pytest.mark.parametrize(
        "ingredient",
        [
            Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
            Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 200),
        ],
    )
    def test_add_ingredient(self, ingredient):
        burger = Burger()
        burger.add_ingredient(ingredient)
        assert burger.ingredients == [ingredient]

    # ---------- remove_ingredient ----------
    @pytest.mark.parametrize("index", [0, 1, 2])
    def test_remove_ingredient(self, index):
        burger = Burger()
        ingredients = [Mock(), Mock(), Mock()]
        for ing in ingredients:
            burger.add_ingredient(ing)
        burger.remove_ingredient(index)
        expected = ingredients[:index] + ingredients[index + 1:]
        assert burger.ingredients == expected

    def test_remove_ingredient_out_of_range(self):
        burger = Burger()
        with pytest.raises(IndexError):
            burger.remove_ingredient(0)

    # ---------- move_ingredient ----------
    @pytest.mark.parametrize(
        "index, new_index, expected_order",
        [
            (0, 2, [1, 2, 0]),  # первый в конец
            (2, 0, [2, 0, 1]),  # последний в начало
            (1, 1, [0, 1, 2]),  # на то же место
            (0, 1, [1, 0, 2]),  # на одну позицию вперёд
        ],
    )
    def test_move_ingredient(self, index, new_index, expected_order):
        burger = Burger()
        items = [Mock(), Mock(), Mock()]
        for item in items:
            burger.add_ingredient(item)
        burger.move_ingredient(index, new_index)
        assert burger.ingredients == [items[i] for i in expected_order]

    # ---------- get_price ----------
    def test_get_price_empty_ingredients(self):
        burger = Burger()
        bun = Mock()
        bun.get_price.return_value = 100
        burger.set_buns(bun)
        assert burger.get_price() == 200  # 100 * 2

    def test_get_price_with_ingredients(self):
        burger = Burger()
        bun = Mock()
        bun.get_price.return_value = 100
        burger.set_buns(bun)

        ing1 = Mock()
        ing1.get_price.return_value = 50
        ing2 = Mock()
        ing2.get_price.return_value = 70

        burger.add_ingredient(ing1)
        burger.add_ingredient(ing2)

        assert burger.get_price() == 100 * 2 + 50 + 70

    # ---------- get_receipt ----------
    def test_get_receipt(self):
        burger = Burger()
        bun = Mock()
        bun.get_name.return_value = "black bun"
        bun.get_price.return_value = 100.0
        burger.set_buns(bun)

        ing1 = Mock()
        ing1.get_type.return_value = INGREDIENT_TYPE_SAUCE
        ing1.get_name.return_value = "hot sauce"
        ing1.get_price.return_value = 50.0

        ing2 = Mock()
        ing2.get_type.return_value = INGREDIENT_TYPE_FILLING
        ing2.get_name.return_value = "cutlet"
        ing2.get_price.return_value = 70.0

        burger.add_ingredient(ing1)
        burger.add_ingredient(ing2)

        expected = (
            "(==== black bun ====)\n"
            "= sauce hot sauce =\n"
            "= filling cutlet =\n"
            "(==== black bun ====)\n"
            "\n"
            "Price: 320.0"
        )
        assert burger.get_receipt() == expected