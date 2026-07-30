import pandas as pd

def run_analytics(df: pd.DataFrame, symbol: str = None):
    """Executa análises básicas e retorna um resumo (scaffold).

    Atualmente calcula médias móveis simples (SMA20, SMA50) como exemplo.
    """
    df = df.copy()
    if 'close' in df.columns:
        df['sma20'] = df['close'].rolling(window=20).mean()
        df['sma50'] = df['close'].rolling(window=50).mean()

    # Retorna últimas 5 linhas como exemplo
    return df.tail(5).to_dict(orient='records')
