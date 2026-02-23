from helpers_extra import make_slug, truncate, safe_equals


def normalize_login(login: str) -> str:
    """Normalize login."""
    return truncate(make_slug(login), 24)


def create_access_token(login: str, salt: str) -> str:
    """Create simple educational token."""
    base = f"{normalize_login(login)}:{salt}"
    total = sum(ord(ch) for ch in base)
    return f"TKN-{total}-{len(base)}"


def verify_token(token: str, expected: str) -> bool:
    """Verify token equality."""
    return safe_equals(token, expected)
