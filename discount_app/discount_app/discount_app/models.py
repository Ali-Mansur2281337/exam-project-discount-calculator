from dataclasses import dataclass
from enum import StrEnum


class CustomerType(StrEnum):
    STANDARD = "standard"
    VIP = "vip"
    STUDENT = "student"
    CORPORATE = "corporate"


class PromoCode(StrEnum):
    NONE = "NONE"
    SAVE10 = "SAVE10"
    FLAT500 = "FLAT500"
    MEGA25 = "MEGA25"
    WELCOME = "WELCOME"


@dataclass(frozen=True)
class OrderInput:
    order_amount: float
    customer_type: CustomerType
    promo_code: PromoCode = PromoCode.NONE
    items_count: int = 1
    is_holiday: bool = False


@dataclass(frozen=True)
class OrderResult:
    order_amount: float
    discount_amount: float
    final_price: float
    customer_type: CustomerType
    promo_code: PromoCode
    is_holiday: bool

    def format_summary(self) -> str:
        return (
            f"Order: {self.order_amount:.2f}, Type: {self.customer_type.value}, "
            f"Discount: {self.discount_amount:.2f}, Final: {self.final_price:.2f}"
        )
