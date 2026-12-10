from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE


BUN = ("black bun", 100.0)
REPLACEMENT_BUN = ("white bun", 200.0)

INGREDIENTS = (
    (INGREDIENT_TYPE_SAUCE, "hot sauce", 25.5),
    (INGREDIENT_TYPE_FILLING, "cutlet", 74.0),
    (INGREDIENT_TYPE_SAUCE, "sour cream", 15.0),
)

REMOVAL_CASES = (
    (0, (1, 2)),
    (1, (0, 2)),
    (2, (0, 1)),
    (-1, (0, 1)),
)

MOVE_CASES = (
    (0, 2, (1, 2, 0)),
    (2, 0, (2, 0, 1)),
    (1, 1, (0, 1, 2)),
    (-1, 1, (0, 2, 1)),
    (0, -1, (1, 0, 2)),
)

PRICE_CASES = (
    (0, 200.0),
    (1, 225.5),
    (2, 299.5),
)

RECEIPT_CASES = (
    (
        0,
        [
            "(==== black bun ====)",
            "(==== black bun ====)",
            "",
            "Price: 200.0",
        ],
    ),
    (
        2,
        [
            "(==== black bun ====)",
            "= sauce hot sauce =",
            "= filling cutlet =",
            "(==== black bun ====)",
            "",
            "Price: 299.5",
        ],
    ),
)
