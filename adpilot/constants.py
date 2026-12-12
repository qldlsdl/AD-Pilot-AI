"""화면과 계산이 함께 쓰는 이름, 기준값, 색입니다."""

SAMPLE_MONTHS = [f"2026-{month:02d}" for month in range(6, 12)]
SAMPLE_SEED = 2026
SAMPLE_LABEL = "가상 샘플 데이터 · 광고주 30곳 · 2026년 6월~11월"
MAX_UPLOAD_ROWS = 20_000

# 매출 효율이 좋고 목표 광고비를 아직 다 쓰지 않았으면 증액을 검토합니다.
OPPORTUNITY_ROAS = 4.0
# 이 값보다 ROAS가 낮으면 예산을 늘리기보다 효율부터 점검합니다.
CAUTION_ROAS = 4.0

COLUMN_LABELS = {
    "advertiser": "광고주",
    "category": "카테고리",
    "month": "월",
    "gmv": "GMV",
    "ad_spend": "광고비",
    "ad_revenue": "광고 기여 매출",
    "target_spend": "목표 광고비",
    "impressions": "노출 수",
    "clicks": "클릭 수",
    "orders": "주문 수",
}

# 업로드 파일은 아래 이름 중 하나면 같은 열로 인식합니다.
COLUMN_ALIASES = {
    "advertiser": ["광고주", "광고주명", "업체명", "advertiser", "vendor_name"],
    "category": ["카테고리", "업종", "category"],
    "month": ["월", "기준월", "년월", "month"],
    "gmv": ["GMV", "gmv", "총거래액"],
    "ad_spend": ["광고비", "소진 광고비", "ad_spend", "ad spend"],
    "ad_revenue": [
        "광고 기여 매출",
        "광고 기여매출",
        "광고기여매출",
        "기여매출",
        "ad_revenue",
        "attributed_sales", "ad_sales",
    ],
    "target_spend": ["목표 광고비", "목표광고비", "target_ad_spend", "target_spend"],
    "impressions": ["노출 수", "노출수", "impressions"],
    "clicks": ["클릭 수", "클릭수", "clicks"],
    "orders": ["주문 수", "주문수", "orders"],
}

SAMPLE_COLUMNS = [COLUMN_LABELS[name] for name in [
    "advertiser",
    "category",
    "month",
    "gmv",
    "ad_spend",
    "ad_revenue",
    "target_spend",
    "impressions",
    "clicks",
    "orders",
]]

NUMERIC_COLUMNS = [
    "gmv",
    "ad_spend",
    "ad_revenue",
    "target_spend",
    "impressions",
    "clicks",
    "orders",
]

COLUMN_HELP = {
    "advertiser": ("광고를 집행한 업체 이름", "새벽이슬뷰티"),
    "category": ("업종 또는 상품군", "뷰티"),
    "month": ("성과가 발생한 달. 2026-07 또는 2026년 7월", "2026-07"),
    "gmv": ("그 달의 총거래액. 단위는 원", "128000000"),
    "ad_spend": ("실제로 사용한 광고비. 단위는 원", "24000000"),
    "ad_revenue": ("광고 덕분에 생겼다고 보는 매출. 단위는 원", "86000000"),
    "target_spend": ("그 달에 쓰기로 한 목표 광고비. 단위는 원", "30000000"),
    "impressions": ("광고가 화면에 보인 횟수", "900000"),
    "clicks": ("광고를 클릭한 횟수", "15000"),
    "orders": ("광고를 통해 들어온 주문 수", "420"),
}

NAVY = "#0B2545"
BLUE = "#1B4F8A"
SKY = "#2563EB"
LIGHT_BLUE = "#3B82F6"
PALE_BLUE = "#DBEAFE"
BACKGROUND = "#F4F7FB"
TEXT = "#0F172A"
MUTED = "#64748B"
LINE = "#E2E8F0"
GREEN = "#047857"
AMBER = "#B45309"
RED = "#B91C1C"

SIGNAL_COLORS = {
    "증액 검토": BLUE,
    "유지": LIGHT_BLUE,
    "효율 점검": AMBER,
    "계산 불가": "#94A3B8",
}
