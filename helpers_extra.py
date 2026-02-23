def make_slug(text: str) -> str:
    """Normalize string for identifiers."""
    text = text.strip().lower()
    return "-".join(text.split())


def truncate(text: str, max_len: int = 20) -> str:
    """Trim string to max_len."""
    if len(text) <= max_len:
        return text
    return text[:max_len] + "..."


def safe_equals(a: str, b: str) -> bool:
    """Constant-time string comparison."""
    if len(a) != len(b):
        return False
    result = 0
    for x, y in zip(a, b):
        result |= ord(x) ^ ord(y)
    return result == 0
