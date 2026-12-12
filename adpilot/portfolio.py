import pandas as pd

def priority(cur):
    x=cur[(cur.roas>=4)&(cur.achievement_rate<1)&(cur.ad_spend_gap>0)].copy()
    return x.sort_values(['ad_spend_gap','roas','advertiser'],ascending=[False,False,True]).head(5)

def scenarios(r, rates=(10,20,30)):
    return pd.DataFrame([{'증액률 (%)':p,'추가 광고비 (원)':round(r.ad_spend*p/100),'변경 광고비 (원)':round(r.ad_spend*(1+p/100)), '보수적 광고 매출 (원)':round(r.ad_spend*(1+p/100)*r.roas*.9),'기준 광고 매출 (원)':round(r.ad_spend*(1+p/100)*r.roas),'낙관적 광고 매출 (원)':round(r.ad_spend*(1+p/100)*r.roas*1.1),'기준 ROAS (%)':round(r.roas*100,1)} for p in rates])
