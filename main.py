from decimal import Decimal

from demo_tasks import (
    step2_demo_imports,
    step4_random_discount,
    step4_shuffle_showcase,
    step5_circle_area,
    step5_hypotenuse,
    step5_log_growth,
    step6_set_locale,
    step6_format_money,
    step6_locale_info,
    step7_add_tax,
    step7_split_payment,
    step9_order_total,
    step9_apply_discount_all,
    step9_customers_dict,
    step9_upgrade_customer,
    step9_create_order_from_params,
    build_test_data,
)


def step10_run_all() -> None:
    """Run all steps."""
    print("=== Шаг 2 ===")
    print(step2_demo_imports())
    print()

    products, catalog, customers = build_test_data()

    print("=== Шаг 4 ===")
    discount = step4_random_discount(products[0])
    print(
        f"Скидка на '{products[0].name}': {discount}%"
    )
    shuffled = step4_shuffle_showcase(products)
    print(
        "Витрина:",
        [p.name for p in shuffled],
    )
    print()

    print("=== Шаг 5 ===")
    print(
        "Площадь круга:",
        step5_circle_area(3),
    )
    print(
        "Гипотенуза:",
        step5_hypotenuse(3, 4),
    )
    print(
        "Лог-рост:",
        step5_log_growth(10, 25),
    )
    print()

    print("=== Шаг 6 ===")
    locale_name = step6_set_locale()
    info = step6_locale_info()
    print("Локаль:", locale_name)
    print(
        "Разделитель:",
        info.get("decimal_point"),
    )
    print(
        "Формат денег:",
        step6_format_money(
            Decimal("1234.56")
        ),
    )
    print()

    print("=== Шаг 7 ===")
    print(
        "С налогом:",
        step7_add_tax(
            Decimal("1000.00"),
            Decimal("20"),
        ),
    )
    print(
        "Разделить:",
        step7_split_payment(
            Decimal("999.99"),
            3,
        ),
    )
    print()

    print("=== Шаг 9 ===")
    order = step9_create_order_from_params(
        number=101,
        customer_id=1,
        customer_name="Иван",
        catalog=catalog,
        positions=[("A1", 1), ("C3", 2)],
    )

    step9_apply_discount_all(products, 10)

    customer_index = step9_customers_dict(customers)

    step9_upgrade_customer(order.customer, "золото")

    total = step9_order_total(order)

    print("Клиенты:", customer_index)
    print("Клиент:", order.customer)
    print("Итог:", total)
    print("Готово.")


if __name__ == "__main__":
    step10_run_all()
