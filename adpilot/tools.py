import pandas as pd
import json

def make_tools(history, month, vendor):
    rows = history[(history.advertiser == vendor) & (history.month <= month)].copy()
    current = rows[rows.month == month]
    if len(current) != 1:
        raise ValueError('광고주별 기준 월 데이터는 한 행이어야 합니다.')
    r = current.iloc[0]
    def get_kpis():
        """선택 광고주의 기준 월 KPI를 조회합니다. 비율은 % 단위입니다."""
        d = {k: r[k] for k in ['gmv','ad_spend','ad_revenue','target_spend','ad_spend_gap','cpc','signal']}
        for k in ['roas','achievement_rate','ctr','cvr','gmv_growth','ads_penetration']:
            d[k+'_pct'] = r[k]*100
        return json.loads(pd.Series(d).to_json(force_ascii=False))
    def get_trend():
        """선택 광고주의 기준 월까지 월별 매출, 광고비 및 ROAS 추이를 조회합니다."""
        d = rows[['month','gmv','ad_spend','ad_revenue','roas']].copy()
        d['roas_pct'] = d.pop('roas')*100
        return json.loads(d.to_json(orient='records',force_ascii=False))
    def simulate_budget(increase_pct: float):
        """광고비 증액률 0~100%에 대해 ROAS 유지 및 ±10% 가정의 매출을 계산합니다."""
        if not 0 <= increase_pct <= 100 or pd.isna(r.roas):
            return {'error':'증액률 범위 또는 ROAS 확인 필요'}
        budget = float(r.ad_spend)*(1+increase_pct/100)
        return {'increase_pct':increase_pct,'new_budget':round(budget),'incremental_budget':round(budget-r.ad_spend),'conservative_sales':round(budget*r.roas*.9),'base_sales':round(budget*r.roas),'optimistic_sales':round(budget*r.roas*1.1),'assumption':'ROAS ±10% 단순 가정, 실제 성과 보장 없음'}
    return {f.__name__:f for f in [get_kpis,get_trend,simulate_budget]}
