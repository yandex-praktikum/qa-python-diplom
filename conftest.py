from unittest.mock import create_autospec

import pytest

from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.ingredient import Ingredient
from tests.test_data import BUN, INGREDIENTS, REPLACEMENT_BUN


@pytest.fixture
def burger():
    return Burger()


@pytest.fixture
def bun():
    mock_bun = create_autospec(Bun, instance=True)
    mock_bun.get_name.return_value, mock_bun.get_price.return_value = BUN
    return mock_bun


@pytest.fixture
def replacement_bun():
    mock_bun = create_autospec(Bun, instance=True)
    mock_bun.get_name.return_value, mock_bun.get_price.return_value = REPLACEMENT_BUN
    return mock_bun


@pytest.fixture
def ingredients():
    mocks = []
    for ingredient_type, name, price in INGREDIENTS:
        ingredient = create_autospec(Ingredient, instance=True)
        ingredient.get_type.return_value = ingredient_type
        ingredient.get_name.return_value = name
        ingredient.get_price.return_value = price
        mocks.append(ingredient)
    return mocks


@pytest.fixture
def burger_with_bun(burger, bun):
    burger.set_buns(bun)
    return burger


@pytest.fixture
def burger_with_ingredients(burger, ingredients):
    for ingredient in ingredients:
        burger.add_ingredient(ingredient)
    return burger
