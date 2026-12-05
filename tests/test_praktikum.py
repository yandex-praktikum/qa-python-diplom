import runpy
from pathlib import Path

from praktikum.praktikum import main

MODULE_PATH = Path(__file__).parent.parent / "praktikum" / "praktikum.py"

EXPECTED_RECEIPT = (
    "(==== black bun ====)\n"
    "= sauce sour cream =\n"
    "= filling cutlet =\n"
    "= filling dinosaur =\n"
    "(==== black bun ====)\n"
    "\n"
    "Price: 700\n"
)


def test_main_prints_receipt(capsys):
    main()

    captured = capsys.readouterr()

    assert captured.out == EXPECTED_RECEIPT


def test_module_entry_point_prints_receipt(capsys):
    runpy.run_path(str(MODULE_PATH), run_name="__main__")

    captured = capsys.readouterr()

    assert captured.out == EXPECTED_RECEIPT
