from datetime import date
from seasons import calculate_minutes


def test_one_year_minutes():
    assert calculate_minutes(date(2025, 12, 14), date(2026, 12, 14)) == 365 * 1440


def test_two_years_with_leap_day():
    assert calculate_minutes(date(2023, 12, 14), date(2025, 12, 14)) == (365 + 366) * 1440
