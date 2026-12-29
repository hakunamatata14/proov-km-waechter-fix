# test_km_wachter.py
import pytest

from km_wachter import needs_service, wear_percent, SERVICE_INTERVAL_KM, WARN_AT_PERCENT


def car(km_since_service):
    return {"id": "T-1", "odometer": 50000 + km_since_service, "last_service_km": 50000}


def test_rules_are_unchanged():
    assert SERVICE_INTERVAL_KM == 15000
    assert WARN_AT_PERCENT == 80


def test_almost_due_car_is_flagged():
    # A car at 14,900 of its 15,000 km window is about 99% worn and MUST be flagged.
    assert needs_service({"id": "VOS-4471", "odometer": 14900, "last_service_km": 0}) is True


def test_missing_reading_is_not_treated_as_zero():
    # A car with NO last-service reading must not be treated as fully worn.
    assert needs_service({"id": "VOS-7788", "odometer": 92000}) is False


def test_wear_is_a_real_percentage_not_floored():
    assert wear_percent(14900, 15000) == pytest.approx(99.333, abs=0.01)
    assert wear_percent(7500, 15000) == pytest.approx(50.0)
    assert wear_percent(0, 15000) == 0


def test_wear_can_go_over_100_percent():
    assert wear_percent(30000, 15000) == pytest.approx(200.0)


def test_just_below_the_warning_threshold_is_not_flagged():
    assert needs_service(car(11999)) is False   # 79.99 percent


def test_exactly_at_the_warning_threshold_is_flagged():
    assert needs_service(car(12000)) is True    # exactly 80 percent


def test_just_above_the_warning_threshold_is_flagged():
    assert needs_service(car(12001)) is True


def test_fresh_car_is_not_flagged():
    assert needs_service(car(0)) is False
