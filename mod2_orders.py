from mod3_customers import (
    estimate_cart,
    message_for_customer,
    check_audit_event,
)


def make_order_code(number: int) -> str:
    """Generate order code."""
    return f"ORD-{number:05d}"


def place_order(
    name: str,
    items: list[tuple[float, int]],
    number: int,
) -> dict:
    """Place order."""
    code = make_order_code(number)
    total = estimate_cart(items)
    message = message_for_customer(name, code)
    log_valid = check_audit_event(name, code)

    return {
        "code": code,
        "total": total,
        "message": message,
        "log_valid": log_valid,
    }


def short_receipt(order: dict) -> str:
    """Short receipt."""
    return (
        f"ЧЕК: {order['code']} | "
        f"сумма={order['total']} | "
        f"лог_валиден={order['log_valid']}"
    )
