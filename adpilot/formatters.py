"""숫자를 화면과 축 눈금에 읽기 쉬운 글자로 바꿉니다."""

from __future__ import annotations

import math
from datetime import datetime

import pandas as pd


def previous_month(month: str) -> str:
    """'2026-07'의 바로 전 달인 '2026-06'을 돌려줍니다."""
    year, mon = map(int, str(month).split("-"))
    if mon == 1:
        return f"{year - 1}-12"
    return f"{year}-{mon - 1:02d}"


def month_label(month: str) -> str:
    """'2026-07'을 '2026년 7월'로 바꿉니다."""
    year, mon = map(int, str(month).split("-"))
    return f"{year}년 {mon}월"


def month_to_date(month: str) -> datetime:
    year, mon = map(int, str(month).split("-"))
    return datetime(year, mon, 1)


def is_missing(value) -> bool:
    if value is None:
        return True
    try:
        return bool(pd.isna(value))
    except TypeError:
        return False


def format_krw(value) -> str:
    """큰 금액은 억·만 단위로, 작은 금액은 원으로 표시합니다."""
    if is_missing(value):
        return "—"
    amount = float(value)
    if not math.isfinite(amount):
        return "—"
    sign = "-" if amount < 0 else ""
    amount = abs(amount)
    if amount >= 100_000_000:
        return f"{sign}{amount / 100_000_000:.1f}억 원"
    if amount >= 10_000:
        return f"{sign}{amount / 10_000:,.0f}만 원"
    return f"{sign}{amount:,.0f}원"


def format_percent(value, signed: bool = False) -> str:
    """0.123을 12.3%로 바꿉니다. 비율을 그대로 받지, 이미 곱한 12.3은 받지 않습니다."""
    if is_missing(value):
        return "—"
    number = float(value) * 100
    if not math.isfinite(number):
        return "—"
    if signed:
        return f"{number:+.1f}%"
    return f"{number:.1f}%"


def format_roas(value) -> str:
    if is_missing(value):
        return "—"
    number = float(value)
    if not math.isfinite(number):
        return "—"
    return f"{number:.2f}"


def choose_money_unit(values) -> tuple[float, str]:
    """그래프 축이 너무 긴 원 단위가 되지 않도록 억 또는 만으로 나눕니다."""
    series = pd.to_numeric(pd.Series(values), errors="coerce").dropna()
    peak = float(series.abs().max()) if not series.empty else 0.0
    if not math.isfinite(peak) or peak >= 100_000_000:
        return 100_000_000.0, "억 원"
    if peak >= 10_000:
        return 10_000.0, "만 원"
    return 1.0, "원"


def axis_tickformat(unit_name: str) -> str:
    if unit_name == "억 원":
        return ",.1f"
    return ",.0f"
