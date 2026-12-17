from discount_app.models import OrderInput, OrderResult
from discount_app.strategies import (
    CUSTOMER_STRATEGIES,
    HOLIDAY_BONUS_RATE,
    calculate_promo_bonus,
)

MAX_DISCOUNT_RATIO = 0.50


class DiscountService:
    def validate_order(self, order: OrderInput) -> None:
        if order.order_amount <= 0:
            raise ValueError("Order amount must be positive")
        if order.items_count <= 0:
            raise ValueError("Items count must be positive")

    def calculate(self, order: OrderInput) -> OrderResult:
        self.validate_order(order)

        strategy = CUSTOMER_STRATEGIES[order.customer_type]
        base_discount = strategy.calculate_discount(order)
        promo_bonus = calculate_promo_bonus(order)
        holiday_bonus = (
            order.order_amount * HOLIDAY_BONUS_RATE if order.is_holiday else 0.0
        )

        total_discount = base_discount + promo_bonus + holiday_bonus
        max_discount = order.order_amount * MAX_DISCOUNT_RATIO
        capped_discount = min(total_discount, max_discount)
        final_price = max(0.0, order.order_amount - capped_discount)

        return OrderResult(
            order_amount=order.order_amount,
            discount_amount=capped_discount,
            final_price=final_price,
            customer_type=order.customer_type,
            promo_code=order.promo_code,
            is_holiday=order.is_holiday,
        )
