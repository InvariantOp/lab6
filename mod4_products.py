from mod5_formatting import (
    format_order_confirmation,
    build_order_log,
    validate_order_log,
)


def calc_line_total(price: float, qty: int) -> float:
    """Calculate line total."""
    return round(price * qty, 2)


def build_confirmation(customer: str, order_code: str) -> str:
    """Build confirmation message."""
    return format_order_confirmation(customer, order_code)


def build_and_check_log(customer: str, order_code: str) -> bool:
    """Build and validate log."""
    log_line = build_order_log(customer, order_code)
    return validate_order_log(log_line, customer)
