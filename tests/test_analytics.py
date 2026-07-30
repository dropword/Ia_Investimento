import pandas as pd
from modules.analytics import run_analytics

def test_run_analytics_sma():
    # cria 60 linhas com close 1..60
    dates = pd.date_range(start='2026-01-01', periods=60, freq='T')
    df = pd.DataFrame({'datetime': dates, 'close': list(range(1, 61))})

    results = run_analytics(df)
    # results é uma lista de dicts com as últimas 5 linhas
    assert isinstance(results, list)
    last = results[-1]
    # SMA20 deve ser média de 41..60 = 50.5
    assert abs(last['sma20'] - 50.5) < 1e-8
    # SMA50 deve ser média de 11..60 = 35.5
    assert abs(last['sma50'] - 35.5) < 1e-8
