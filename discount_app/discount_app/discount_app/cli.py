from discount_app.models import CustomerType, OrderInput, PromoCode
from discount_app.service import DiscountService
from discount_app.storage import HistoryStorage


def parse_customer_type(raw_value: str) -> CustomerType:
    normalized = raw_value.strip().lower()
    return CustomerType(normalized)


def parse_promo_code(raw_value: str) -> PromoCode:
    normalized = raw_value.strip().upper()
    if not normalized:
        return PromoCode.NONE
    return PromoCode(normalized)


def parse_bool_flag(raw_value: str) -> bool:
    return raw_value.strip().lower() in {"y", "yes", "true", "1"}


def run_cli() -> None:
    print("=== Discount Calculator v2 ===")
    service = DiscountService()
    storage = HistoryStorage()

    try:
        amount = float(input("Enter order amount: "))
        customer_type = parse_customer_type(
            input("Customer type (standard/vip/student/corporate): ")
        )
        promo_code = parse_promo_code(
            input("Promo code (SAVE10/FLAT500/MEGA25/WELCOME/NONE): ")
        )
        items_count = int(input("Items count: "))
        is_holiday = parse_bool_flag(input("Is holiday? (y/n): "))

        order = OrderInput(
            order_amount=amount,
            customer_type=customer_type,
            promo_code=promo_code,
            items_count=items_count,
            is_holiday=is_holiday,
        )
        result = service.calculate(order)
        summary = storage.save_result(result)
        print(summary)
    except (ValueError, KeyError) as exc:
        print(f"Invalid input: {exc}")


if __name__ == "__main__":
    run_cli()
