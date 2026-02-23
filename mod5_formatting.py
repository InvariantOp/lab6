from mod6_text import (
    build_greeting,
    build_audit_line,
    audit_line_has_valid_token,
)


def format_order_confirmation(customer: str, order_code: str) -> str:
    """Format order confirmation."""
    greeting = build_greeting(customer)
    return (
        f"{greeting}\n"
        f"Ваш заказ #{order_code} принят и готовится."
    )


def build_order_log(customer: str, order_code: str) -> str:
    """Build order log line."""
    action = f"создал заказ {order_code}"
    return build_audit_line(customer, action)


def validate_order_log(log_line: str, customer: str) -> bool:
    """Validate order log."""
    return audit_line_has_valid_token(log_line, customer)
