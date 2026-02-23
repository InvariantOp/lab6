
# Модуль №1 (п.1). Импорт из mod2_orders.py

from mod2_orders import place_order, short_receipt, make_order_code


def demo_import_chain() -> str:
    """Демонстрация цепочки импортов."""
    items = [(199.90, 1), (49.99, 2)]
    order = place_order("Иван Петров", items, number=12)
    return short_receipt(order) + "\n" + order["message"]


def just_order_code(number: int) -> str:
    """Генерация кода заказа."""
    return make_order_code(number)


def quick_test() -> bool:
    """Быстрая проверка работы цепочки."""
    text = demo_import_chain()
    return ("ЧЕК:" in text) and ("ORD-" in text)
