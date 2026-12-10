# Stellar Burgers. Задание 1

## Тесты `Burger`

| Тест | Что проверяет |
| --- | --- |
| `test_new_burger_is_empty` | У нового бургера нет булочки и ингредиентов |
| `test_burgers_have_independent_ingredients` | У каждого бургера свой список ингредиентов |
| `test_set_buns` | Сохраняется выбранная булочка |
| `test_set_buns_replaces_previous_bun` | Новая булочка заменяет предыдущую |
| `test_add_ingredient` | Сохраняется порядок добавления ингредиентов |
| `test_remove_ingredient` | Удаляется нужный ингредиент, остальные сохраняют порядок |
| `test_move_ingredient` | Ингредиент перемещается на нужную позицию |
| `test_remove_ingredient_with_invalid_index` | При неверном индексе удаления возникает `IndexError`, состав сохраняется |
| `test_move_ingredient_with_invalid_index` | При неверном исходном индексе возникает `IndexError`, состав сохраняется |
| `test_get_price` | Цена включает двойную стоимость булочки и стоимость ингредиентов |
| `test_get_receipt` | Формат чека с ингредиентами и без них |
| `test_price_and_receipt_after_editing_burger` | Цена и чек обновляются после изменения состава |
