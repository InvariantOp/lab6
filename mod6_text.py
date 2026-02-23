from mod7_security import (
    normalize_login,
    create_access_token,
    verify_token,
)


def build_greeting(name: str) -> str:
    """Greeting message."""
    norm = normalize_login(name)
    return f"Привет, {norm}! Добро пожаловать в мини-магазин."


def build_audit_line(user: str, action: str) -> str:
    """Build audit log line."""
    token = create_access_token(user, "SALT")
    norm = normalize_login(user)
    return (
        "[AUDIT] "
        f"user={norm} "
        f"action={action} "
        f"token={token}"
    )


def audit_line_has_valid_token(line: str, user: str) -> bool:
    """Check that audit line contains valid token."""
    expected = create_access_token(user, "SALT")
    parts = line.split()
    return any(verify_token(part, expected) for part in parts)
