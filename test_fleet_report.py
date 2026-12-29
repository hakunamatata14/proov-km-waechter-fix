# test_fleet_report.py
import pytest

from fleet_report import fleet_summary
from fleet_utils import km_to_miles

SAMPLE = [
    {"id": "VOS-4471", "odometer": 14900, "last_service_km": 0},
    {"id": "VOS-2210", "odometer": 48400, "last_service_km": 45000},
]


def test_summary_counts_due_cars():
    # Only VOS-4471 is nearly worn, so exactly one car is due.
    assert fleet_summary(SAMPLE)["due"] == 1


def test_summary_survives_a_car_with_no_reading():
    # VOS-7788 has no "last_service_km" (like in fleet_sample.json). It must not crash the report.
    fleet = SAMPLE + [{"id": "VOS-7788", "odometer": 92000}]
    summary = fleet_summary(fleet)
    assert summary["count"] == 3
    assert summary["due"] == 1                  # the unknown car is not flagged


def test_unknown_readings_are_left_out_of_the_average():
    fleet = SAMPLE + [{"id": "VOS-7788", "odometer": 92000}]
    assert fleet_summary(fleet)["average_wear"] == fleet_summary(SAMPLE)["average_wear"]


def test_average_wear_is_not_floored():
    fleet = [
        {"id": "A", "odometer": 14900, "last_service_km": 0},
        {"id": "B", "odometer": 3000, "last_service_km": 0},
    ]
    assert fleet_summary(fleet)["average_wear"] == pytest.approx(59.67, abs=0.01)


def test_empty_fleet_is_safe():
    assert fleet_summary([]) == {"count": 0, "due": 0, "average_wear": 0.0}


def test_fleet_with_only_unknown_readings_is_safe():
    summary = fleet_summary([{"id": "VOS-7788", "odometer": 92000}])
    assert summary == {"count": 1, "due": 0, "average_wear": 0.0}


def test_km_to_miles_conversion():
    assert km_to_miles(100) == pytest.approx(62.137, abs=0.01)
