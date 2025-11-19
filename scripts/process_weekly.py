# process_weekly.py - aggregates weekly and generates s-curve
import pandas as pd, glob
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
OUT = ROOT / "outputs"
PROCESSED.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)
files = glob.glob(str(RAW / "*.*"))
for f in files:
    df = pd.read_csv(f) if f.lower().endswith('.csv') else pd.read_excel(f)
    df.columns = [c.strip().lower() for c in df.columns]
    df['previsto'] = pd.to_numeric(df.get('previsto',0), errors='coerce').fillna(0)
    df['real'] = pd.to_numeric(df.get('real',0), errors='coerce').fillna(0)
    # agrupamento básico por atividade (padrão) - ajuste conforme seu schema
    agg = df.groupby(df.index).agg(previsto=('previsto','sum'), real=('real','sum')).reset_index()
    agg['previsto_cum'] = agg['previsto'].cumsum()
    agg['real_cum'] = agg['real'].cumsum()
    stem = Path(f).stem
    outp = PROCESSED / f"{stem}_aggregated.csv"
    outp2 = OUT / f"s_curve_{stem}.csv"
    agg.to_csv(outp, index=False)
    agg.to_csv(outp2, index=False)
    print(outp, outp2)
