from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px
from adpilot.data import load_data
from adpilot.metrics import add_metrics, classify_performance
from adpilot.formatters import format_krw, format_percent

st.set_page_config(page_title='AD Pilot AI', page_icon='📊', layout='wide')
st.markdown("""<style>
[data-testid="stMetric"] {background:#eff4fa;border:1px solid #dce5f0;border-radius:12px;padding:16px;}
[data-testid="stSidebar"] {background:#e8eff8;}
</style>""",unsafe_allow_html=True)
st.title('AD PILOT AI')
from adpilot.portfolio import priority, scenarios
import hashlib
st.caption('광고 성과 분석 및 세일즈 전략 에이전트 | V3.0 · Advertising Intelligence · 가상 기준')
menu=st.sidebar.radio('메뉴',['Dashboard','Performance Analysis','Sales Opportunity','Budget Simulation','AI Sales Strategy','Report Download'])
file=st.sidebar.file_uploader('광고 데이터 업로드',type=['xlsx','csv'])
try:
    raw=load_data(file,file.name) if file else load_data(Path(__file__).with_name('sample_data.xlsx'),'sample_data.xlsx')
    df, errors=add_metrics(raw)
except Exception as e:
    st.error(f'데이터 읽기 실패: {e}'); st.stop()
st.sidebar.caption('업로드하지 않으면 가상 샘플 데이터를 사용합니다.')
months=sorted(df.month.unique()); month=st.sidebar.selectbox('기준 월',months,index=len(months)-1)
cats=st.sidebar.multiselect('카테고리',sorted(df.category.unique()),default=sorted(df.category.unique()))
hist=df[df.category.isin(cats)]
vendors=st.sidebar.multiselect('광고주',sorted(hist.advertiser.unique()),default=[] ,help='선택하지 않으면 전체 광고주')
if vendors: hist=hist[hist.advertiser.isin(vendors)]
cur=hist[hist.month.eq(month)].copy()
if cur.empty: st.warning('선택 조건에 데이터가 없습니다.'); st.stop()
def ratio(a,b): return a/b if b else None
s=cur[['gmv','ad_spend','ad_revenue','target_spend']].sum()
cols=st.columns(4)
for c,(label,value) in zip(cols,[('전체 매출',format_krw(s.gmv)),('광고비',format_krw(s.ad_spend)),('ROAS',format_percent(ratio(s.ad_revenue,s.ad_spend))),('목표 달성률',format_percent(ratio(s.ad_spend,s.target_spend)))]): c.metric(label,value)
view=cur.copy()
for c in ['roas','achievement_rate','ctr','cvr','gmv_growth','ads_penetration']: view[c]=view[c]*100
view=view.rename(columns={'roas':'ROAS (%)','achievement_rate':'목표 달성률 (%)','ctr':'CTR (%)','cvr':'CVR (%)','gmv_growth':'GMV MoM (%)','ads_penetration':'Ads Penetration (%)','ad_spend_gap':'목표 부족액 (원)','signal':'전략 분류'})
if menu=='Dashboard':
    st.subheader('Executive Summary | 증액 우선 검토 TOP 5')
    top=priority(cur)
    st.caption('가상 기준 ROAS 400% 이상, 목표 달성률 100% 미만인 광고주를 부족액 내림차순으로 정렬합니다. 증액 확정이나 예측 확률이 아닙니다.')
    display=top[['advertiser','roas','achievement_rate','ad_spend_gap']].copy()
    display['roas']=(display.roas*100).round(1); display['achievement_rate']=(display.achievement_rate*100).round(1)
    st.dataframe(display.rename(columns={'advertiser':'광고주','roas':'ROAS (%)','achievement_rate':'목표 달성률 (%)','ad_spend_gap':'목표 부족액 (원)'}),hide_index=True,use_container_width=True)
    consent=st.checkbox('선택 범위의 가상 광고주 요약 데이터를 Gemini로 전송하는 데 동의합니다.',key='portfolio_consent')
    sig=hashlib.sha256(cur.to_csv(index=False).encode()).hexdigest()
    if st.button('AI Executive Summary 생성',disabled=not consent):
        st.session_state.pop('portfolio_result',None)
        try:
            from adpilot.agent import summarize_portfolio
            with st.spinner('전체 광고주 요약 중...'):
                st.session_state['portfolio_result']=(sig,summarize_portfolio(cur,top,month))
        except Exception as e: st.error(f'AI 요약 실패 ({type(e).__name__}). API 설정 및 사용량을 확인하세요.')
    result=st.session_state.get('portfolio_result')
    if consent and result and result[0]==sig:
        st.markdown(result[1]); st.download_button('AI 요약 다운로드',result[1].encode('utf-8-sig'),'executive_summary.md')
    st.subheader('월별 광고 성과'); trend=hist[hist.month<=month].groupby('month',as_index=False)[['ad_spend','ad_revenue']].sum(); st.plotly_chart(px.line(trend,x='month',y=['ad_spend','ad_revenue'],markers=True,labels={'value':'금액 (원)','month':'월'}),use_container_width=True)
    st.subheader('광고주별 ROAS'); st.plotly_chart(px.bar(view,x='advertiser',y='ROAS (%)',color='전략 분류'),use_container_width=True)
elif menu=='Performance Analysis':
    st.subheader('광고주별 KPI'); st.dataframe(view,hide_index=True,use_container_width=True)
elif menu=='Sales Opportunity':
    st.subheader('세일즈 기회 매트릭스'); st.caption('가상 기준 ROAS 400%, 목표 달성률 100% · 예측 확률 아님')
    fig=px.scatter(view,x='목표 달성률 (%)',y='ROAS (%)',color='전략 분류',hover_name='advertiser'); fig.add_vline(x=100,line_dash='dash'); fig.add_hline(y=400,line_dash='dash'); st.plotly_chart(fig,use_container_width=True)
    st.dataframe(view[['advertiser','ROAS (%)','목표 달성률 (%)','목표 부족액 (원)','전략 분류']],hide_index=True)
elif menu=='Budget Simulation':
    vendor=st.selectbox('광고주',cur.advertiser.tolist()); r=cur[cur.advertiser.eq(vendor)].iloc[0]
    if pd.isna(r.roas): st.warning('ROAS 계산 불가'); st.stop()
    st.dataframe(scenarios(r),hide_index=True,use_container_width=True)
    st.caption('10/20/30% 증액 비교: ROAS 유지 및 ±10% 가정. 실제 미래 성과 예측 아님.')
    growth=st.slider('광고비 증액 (%)',0,100,20); new=r.ad_spend*(1+growth/100); st.metric('변경 광고비',format_krw(new)); st.dataframe(pd.DataFrame({'시나리오':['보수적','기준','낙관적'],'광고 기여 매출 (원)':[round(new*r.roas*k) for k in [.9,1,1.1]]}),hide_index=True); st.caption('ROAS ±10% 가정의 단순 시뮬레이션이며 실제 성과를 보장하지 않습니다.')
elif menu=='AI Sales Strategy':
    from adpilot.agent import run_agent, MODEL
    st.subheader('AI 광고 세일즈 전략 에이전트')
    st.caption(f'Gemini 모델: {MODEL} | 가상 데이터 기반 의사결정 지원')
    vendor=st.selectbox('분석 대상 광고주',sorted(cur.advertiser.unique()))
    goal=st.selectbox('분석 목표',['종합 세일즈 전략','광고비 목표 부족액 개선','광고 효율 개선','광고비 증액 기회 분석'])
    consent=st.checkbox('선택한 광고주 데이터가 Gemini API로 전송됨을 확인했습니다. 가상 데이터만 사용합니다.')
    import hashlib
    signature=(month,vendor,goal,hashlib.sha256(hist.to_csv(index=False).encode()).hexdigest())
    if st.button('AI 전략 생성',disabled=not consent,type='primary'):
        st.session_state.pop('agent_result',None)
        try:
            with st.spinner('AI가 광고 데이터를 분석하고 전략을 수립하고 있습니다...'):
                answer,log=run_agent(hist,month,vendor,goal)
            st.session_state['agent_result']=(signature,answer,log)
        except Exception as e:
            st.error(f'AI 실행 실패 ({type(e).__name__}). API 키, 모델 접근 권한, 사용량 및 네트워크를 확인하세요.')
    result=st.session_state.get('agent_result')
    if consent and result and result[0]==signature:
        _,answer,log=result
        st.markdown(answer)
        st.caption('실행 기록은 실제 Python 도구 호출이며, 필수 사전 분석과 모델 선택 호출을 구분합니다.')
        with st.expander('Agent Execution Log — 실제 도구 실행 기록',expanded=True):
            for i,entry in enumerate(log,1):
                st.write(f"{i}. {entry['tool']} ({entry.get('source','AI 도구 호출')})")
                if isinstance(entry['result'],list): st.dataframe(pd.DataFrame(entry['result']),hide_index=True)
                else: st.dataframe(pd.DataFrame(list(entry['result'].items()),columns=['항목','값']).astype(str),hide_index=True)
        st.download_button('AI 전략 보고서 다운로드',answer.encode('utf-8-sig'),'ai_sales_strategy.md','text/markdown')
        st.caption('AI 제안은 담당자 검토용이며 실제 성과를 보장하지 않습니다.')
else:
    st.subheader('분석 결과 다운로드'); st.download_button('CSV 다운로드',view.to_csv(index=False).encode('utf-8-sig'),'analysis_result.csv','text/csv')
