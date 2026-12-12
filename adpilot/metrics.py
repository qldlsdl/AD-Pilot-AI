"""업로드된 숫자로 ROAS, 목표 달성률, 성장률, CTR, CVR, CPC를 계산합니다."""

from __future__ import annotations

import pandas as pd

from adpilot.constants import CAUTION_ROAS, OPPORTUNITY_ROAS
from adpilot.formatters import previous_month


def safe_divide(numerator: pd.Series, denominator: pd.Series) -> pd.Series:
    """분모가 0이면 결과를 비웁니다. 0으로 나누면 오류가 나기 때문입니다."""
    numerator = pd.to_numeric(numerator, errors="coerce")
    denominator = pd.to_numeric(denominator, errors="coerce")
    denominator = denominator.mask(denominator == 0)
    return numerator / denominator


def classify_performance(roas: float, achievement: float) -> str:
    """가상 기준 ROAS 400%, 목표 달성률 100%로 분류합니다."""
    if pd.isna(roas) or pd.isna(achievement):
        return "계산 불가"
    if roas >= OPPORTUNITY_ROAS:
        return "증액 우선 검토" if achievement < 1 else "추가 성장 발굴"
    return "효율 개선 우선" if achievement < 1 else "예산 최적화"


def add_metrics(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """행마다 지표를 붙이고, 0 때문에 계산하지 못한 건수를 함께 돌려줍니다."""
    zero_counts = {"roas": 0, "achievement": 0, "ctr": 0, "click": 0, "growth": 0}
    if df.empty:
        return df.copy(), zero_counts

    out = df.sort_values(["advertiser", "month"]).reset_index(drop=True).copy()
    out["roas"] = safe_divide(out["ad_revenue"], out["ad_spend"])
    out["achievement_rate"] = safe_divide(out["ad_spend"], out["target_spend"])
    out["ctr"] = safe_divide(out["clicks"], out["impressions"])
    out["cvr"] = safe_divide(out["orders"], out["clicks"])
    out["cpc"] = safe_divide(out["ad_spend"], out["clicks"])

    out["ad_spend_gap"] = out["target_spend"] - out["ad_spend"]
    out["ads_penetration"] = safe_divide(out["ad_spend"], out["gmv"])
    out["prev_month"] = out.groupby("advertiser", sort=False)["month"].shift(1)
    out["prev_gmv"] = out.groupby("advertiser", sort=False)["gmv"].shift(1)
    adjacent = out["prev_month"].eq(out["month"].map(previous_month))
    can_grow = adjacent & out["prev_gmv"].notna() & out["prev_gmv"].ne(0)
    out["gmv_growth"] = pd.NA
    out.loc[can_grow, "gmv_growth"] = (
        out.loc[can_grow, "gmv"] - out.loc[can_grow, "prev_gmv"]
    ) / out.loc[can_grow, "prev_gmv"]
    out["gmv_growth"] = pd.to_numeric(out["gmv_growth"], errors="coerce")

    out["signal"] = [
        classify_performance(roas, achievement)
        for roas, achievement in zip(out["roas"], out["achievement_rate"], strict=True)
    ]
    zero_counts = {
        "roas": int(out["ad_spend"].eq(0).sum()),
        "achievement": int(out["target_spend"].eq(0).sum()),
        "ctr": int(out["impressions"].eq(0).sum()),
        "click": int(out["clicks"].eq(0).sum()),
        "growth": int((adjacent & out["prev_gmv"].eq(0)).sum()),
    }
    return out.drop(columns=["prev_month", "prev_gmv"]), zero_counts
