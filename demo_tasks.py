from __future__ import annotations

import random
import math
import locale
from decimal import Decimal, ROUND_HALF_UP
from dataclasses import dataclass, field

from mod1_entry import demo_import_chain


@dataclass
class Product:
    code: str
    name: str
    price: Decimal
    discount_percent: int = 0


@dataclass
class Customer:
    id: int
    name: str
    level: str = "обычный"


@dataclass
class Order:
    number: int
    customer: Customer
    lines: list[tuple[Product, int]] = field(
        default_factory=list
    )


def step2_demo_imports() -> str:
    """Step 2."""
    return demo_import_chain()


def step4_random_discount(
    product: Product,
) -> int:
    """Random discount."""
    product.discount_percent = random.randint(0, 25)
    return product.discount_percent


def step4_shuffle_showcase(
    products: list[Product],
) -> list[Product]:
    """Shuffle products."""
    copy_list = products[:]
    random.shuffle(copy_list)
    return copy_list


def step5_circle_area(radius: float) -> float:
    """Circle area."""
    return math.pi * radius * radius


def step5_hypotenuse(a: float, b: float) -> float:
    """Hypotenuse."""
    return math.hypot(a, b)


def step5_log_growth(
    start: float,
    end: float,
) -> float:
    """Log growth."""
    if start <= 0 or end <= 0:
        return 0.0
    return math.log(end / start)


def step6_set_locale() -> str:
    """Set locale."""
    options = [
        "ru_RU.UTF-8",
        "ru_RU",
        "Russian_Russia.1251",
    ]
    for opt in options:
        try:
            locale.setlocale(locale.LC_ALL, opt)
            return opt
        except locale.Error:
            continue
    return locale.setlocale(locale.LC_ALL, "")


def step6_format_money(amount: Decimal) -> str:
    """Format money."""
    return locale.currency(
        float(amount),
        grouping=True,
    )


def step6_locale_info() -> dict:
    """Locale info."""
    return locale.localeconv()


def step7_add_tax(
    amount: Decimal,
    tax_percent: Decimal,
) -> Decimal:
    """Add tax."""
    total = amount * (
        Decimal("1")
        + tax_percent / Decimal("100")
    )
    return total.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP,
    )


def step7_split_payment(
    amount: Decimal,
    parts: int,
) -> list[Decimal]:
    """Split payment."""
    if parts <= 0:
        return []

    share = (
        amount / Decimal(parts)
    ).quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP,
    )

    return [
        share.normalize()
        for _ in range(parts)
    ]
