from pathlib import Path
import pandas as pd
from adpilot.constants import COLUMN_ALIASES, NUMERIC_COLUMNS, MAX_UPLOAD_ROWS

def load_data(source, filename):
    df = pd.read_csv(source, encoding='utf-8-sig') if filename.lower().endswith('.csv') else pd.read_excel(source)
    if df.empty or len(df)>MAX_UPLOAD_ROWS:
        raise ValueError('데이터는 1~20,000행이어야 합니다.')
    aliases = {str(a).strip().casefold(): k for k, vals in COLUMN_ALIASES.items() for a in [k,*vals]}
    df = df.rename(columns=lambda c: aliases.get(str(c).strip().casefold(),c))
    if df.columns.duplicated().any(): raise ValueError('중복 컬럼이 있습니다.')
    missing = set(COLUMN_ALIASES)-set(df.columns)
    if missing: raise ValueError('필수 컬럼 누락: '+', '.join(sorted(missing)))
    df = df[list(COLUMN_ALIASES)].copy()
    for c in ['advertiser','category']:
        if df[c].isna().any() or df[c].astype(str).str.strip().eq('').any(): raise ValueError(f'{c} 빈 값')
        df[c]=df[c].astype(str).str.strip()
    df['month']=pd.to_datetime(df['month'].astype(str).str.replace(r'(\d{4})년\s*(\d{1,2})월',r'\1-\2',regex=True),errors='coerce').dt.strftime('%Y-%m')
    if df.month.isna().any(): raise ValueError('월 형식은 YYYY-MM이어야 합니다.')
    for c in NUMERIC_COLUMNS:
        df[c]=pd.to_numeric(df[c].astype(str).str.replace(',',''),errors='coerce')
        if df[c].isna().any() or (df[c]<0).any() or df[c].isin([float('inf'),-float('inf')]).any(): raise ValueError(f'{c}: 유효한 0 이상의 숫자가 필요합니다.')
    if df.duplicated(['advertiser','month']).any(): raise ValueError('광고주별 월 데이터가 중복됩니다.')
    return df
