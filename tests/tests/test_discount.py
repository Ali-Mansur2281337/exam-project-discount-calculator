import sys
from pathlib import Path

INNER_PKG_DIR = Path(__file__).resolve().parents[2] / "discount_app" / "discount_app"
if str(INNER_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(INNER_PKG_DIR))

import pytest

from discount_app.models import CustomerType, OrderInput, PromoCode
from discount_app.service import DiscountService
from discount_app.storage import HistoryStorage


def test_standard_customer_no_discount_below_threshold() -> None:
    service = DiscountService()
    order = OrderInput(
        order_amount=5000.0,
        customer_type=CustomerType.STANDARD,
        promo_code=PromoCode.NONE,
        items_count=1,
        is_holiday=False,
    )
    result = service.calculate(order)
    assert result.discount_amount == pytest.approx(0.0)
    assert result.final_price == pytest.approx(5000.0)


def test_standard_customer_high_discount_above_threshold() -> None:
    service = DiscountService()
    order = OrderInput(
        order_amount=20000.0,
        customer_type=CustomerType.STANDARD,
    )
    result = service.calculate(order)
    assert result.discount_amount == pytest.approx(1000.0)
    assert result.final_price == pytest.approx(19000.0)


def test_vip_customer_with_promo_and_holiday() -> None:
    service = DiscountService()
    order = OrderInput(
        order_amount=10000.0,
        customer_type=CustomerType.VIP,
        promo_code=PromoCode.SAVE10,
        items_count=2,
        is_holiday=True,
    )
    result = service.calculate(order)
    assert result.discount_amount == pytest.approx(3000.0)
    assert result.final_price == pytest.approx(7000.0)


def test_student_customer_tiers() -> None:
    service = DiscountService()
    low_order = OrderInput(order_amount=2000.0, customer_type=CustomerType.STUDENT)
    high_order = OrderInput(order_amount=5000.0, customer_type=CustomerType.STUDENT)

    low_res = service.calculate(low_order)
    high_res = service.calculate(high_order)

    assert low_res.discount_amount == pytest.approx(140.0)
    assert high_res.discount_amount == pytest.approx(600.0)


def test_corporate_customer_items_threshold_boundary() -> None:
    service = DiscountService()
    at_boundary = OrderInput(
        order_amount=10000.0,
        customer_type=CustomerType.CORPORATE,
        items_count=10,
    )
    below_boundary = OrderInput(
        order_amount=10000.0,
        customer_type=CustomerType.CORPORATE,
        items_count=9,
    )

    assert service.calculate(at_boundary).discount_amount == pytest.approx(2000.0)
    assert service.calculate(below_boundary).discount_amount == pytest.approx(1000.0)


def test_max_discount_cap_50_percent() -> None:
    service = DiscountService()
    order = OrderInput(
        order_amount=1000.0,
        customer_type=CustomerType.CORPORATE,
        promo_code=PromoCode.MEGA25,
        items_count=15,
        is_holiday=True,
    )
    result = service.calculate(order)
    assert result.discount_amount == pytest.approx(300.0)
    assert result.final_price == pytest.approx(700.0)



@pytest.mark.parametrize("bad_amount", [0.0, -100.0])
def test_invalid_order_amount_raises_value_error(bad_amount: float) -> None:
    service = DiscountService()
    order = OrderInput(order_amount=bad_amount, customer_type=CustomerType.STANDARD)
    with pytest.raises(ValueError, match="Order amount must be positive"):
        service.calculate(order)


def test_invalid_items_count_raises_value_error() -> None:
    service = DiscountService()
    order = OrderInput(
        order_amount=1000.0,
        customer_type=CustomerType.STANDARD,
        items_count=0,
    )
    with pytest.raises(ValueError, match="Items count must be positive"):
        service.calculate(order)


def test_history_storage_save_and_read(tmp_path) -> None:
    history_file = tmp_path / "history.txt"
    storage = HistoryStorage(file_path=history_file)
    service = DiscountService()

    order = OrderInput(order_amount=4000.0, customer_type=CustomerType.VIP)
    result = service.calculate(order)
    summary = storage.save_result(result)

    content = storage.read_history()
    assert summary in content
    assert "4000.00" in content
