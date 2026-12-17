from abc import ABC, abstractmethod

from discount_app.models import CustomerType, OrderInput, PromoCode

STANDARD_THRESHOLD = 10000.0
STANDARD_HIGH_RATE = 0.05
VIP_THRESHOLD = 5000.0
VIP_HIGH_RATE = 0.15
VIP_LOW_RATE = 0.10
STUDENT_THRESHOLD = 3000.0
STUDENT_HIGH_RATE = 0.12
STUDENT_LOW_RATE = 0.07
CORPORATE_MIN_ITEMS = 10
CORPORATE_HIGH_RATE = 0.20
CORPORATE_LOW_RATE = 0.10

PROMO_SAVE10_RATE = 0.10
PROMO_FLAT500_AMOUNT = 500.0
PROMO_MEGA25_THRESHOLD = 8000.0
PROMO_MEGA25_HIGH_RATE = 0.25
PROMO_MEGA25_LOW_RATE = 0.05
PROMO_WELCOME_AMOUNT = 200.0
HOLIDAY_BONUS_RATE = 0.05


class CustomerDiscountStrategy(ABC):
    @abstractmethod
    def calculate_discount(self, order: OrderInput) -> float:
        """Рассчитать базовую скидку для клиента."""


class StandardCustomerStrategy(CustomerDiscountStrategy):
    def calculate_discount(self, order: OrderInput) -> float:
        if order.order_amount > STANDARD_THRESHOLD:
            return order.order_amount * STANDARD_HIGH_RATE
        return 0.0


class VipCustomerStrategy(CustomerDiscountStrategy):
    def calculate_discount(self, order: OrderInput) -> float:
        rate = VIP_HIGH_RATE if order.order_amount > VIP_THRESHOLD else VIP_LOW_RATE
        return order.order_amount * rate


class StudentCustomerStrategy(CustomerDiscountStrategy):
    def calculate_discount(self, order: OrderInput) -> float:
        rate = (
            STUDENT_HIGH_RATE
            if order.order_amount > STUDENT_THRESHOLD
            else STUDENT_LOW_RATE
        )
        return order.order_amount * rate


class CorporateCustomerStrategy(CustomerDiscountStrategy):
    def calculate_discount(self, order: OrderInput) -> float:
        rate = (
            CORPORATE_HIGH_RATE
            if order.items_count >= CORPORATE_MIN_ITEMS
            else CORPORATE_LOW_RATE
        )
        return order.order_amount * rate


CUSTOMER_STRATEGIES: dict[CustomerType, CustomerDiscountStrategy] = {
    CustomerType.STANDARD: StandardCustomerStrategy(),
    CustomerType.VIP: VipCustomerStrategy(),
    CustomerType.STUDENT: StudentCustomerStrategy(),
    CustomerType.CORPORATE: CorporateCustomerStrategy(),
}


def calculate_promo_bonus(order: OrderInput) -> float:
    promo = order.promo_code
    if promo == PromoCode.SAVE10:
        return order.order_amount * PROMO_SAVE10_RATE
    if promo == PromoCode.FLAT500:
        return PROMO_FLAT500_AMOUNT
    if promo == PromoCode.MEGA25:
        rate = (
            PROMO_MEGA25_HIGH_RATE
            if order.order_amount > PROMO_MEGA25_THRESHOLD
            else PROMO_MEGA25_LOW_RATE
        )
        return order.order_amount * rate
    if promo == PromoCode.WELCOME:
        return PROMO_WELCOME_AMOUNT
    return 0.0
