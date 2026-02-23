from mod4_products import (
    calc_line_total,
    build_confirmation,
    build_and_check_log,
)


def estimate_cart(
    items: list[tuple[float, int]],
) -> float:
    """Calculate cart total."""
    total = 0.0
    for price, qty in items:
        total += calc_line_total(price, qty)
    return round(total, 2)


def message_for_customer(
    name: str,
    order_code: str,
) -> str:
    """Message for customer."""
    return build_confirmation(name, order_code)


def check_audit_event(
    name: str,
    order_code: str,
) -> bool:
    """Check audit event."""
    return build_and_check_log(name, order_code)
