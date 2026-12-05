import pytest

from praktikum.bun import Bun


class TestBun:
    @pytest.mark.parametrize(
        "name, price",
        [
            ("black bun", 100),
            ("white bun", 200.5),
            ("red bun", 0),
            ("булочка с кунжутом", 99.99),
        ],
    )
    def test_bun_returns_name_and_price(self, name, price):
        bun = Bun(name, price)

        assert bun.get_name() == name
        assert bun.get_price() == price
