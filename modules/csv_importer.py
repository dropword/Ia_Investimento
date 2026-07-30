import pandas as pd

def import_csv(path: str) -> pd.DataFrame:
    """Importa CSV no formato BR (sep=';', decimal=',') e normaliza colunas.

    - Combina `Data` + `Hora` em `datetime` (dayfirst=True).
    - Normaliza nomes para: `symbol, datetime, open, high, low, close, volume, quantity`.
    - Converte números com separador de milhares '.' e decimal ',' para float/int.
    """
    # Tenta ler como texto para tratar manualmente (evita parse automático ambíguo)
    try:
        df = pd.read_csv(path, sep=';', encoding='latin1', dtype=str)
    except Exception:
        df = pd.read_csv(path, sep=';', encoding='utf-8', dtype=str, errors='ignore')

    # Combina Data + Hora em datetime
    if 'Data' in df.columns and 'Hora' in df.columns:
        df['datetime'] = pd.to_datetime(df['Data'].str.strip() + ' ' + df['Hora'].str.strip(), dayfirst=True, format='%d/%m/%Y %H:%M:%S', errors='coerce')
    else:
        # tenta colunas em inglês ou outras variantes
        for c in ['datetime', 'date', 'timestamp']:
            if c in df.columns:
                df['datetime'] = pd.to_datetime(df[c], errors='coerce', dayfirst=True)
                break

    # Mapeamento de colunas (inclui variantes com problemas de encoding)
    col_map = {
        'Ativo': 'symbol',
        'Abertura': 'open',
        'Máximo': 'high',
        'M�ximo': 'high',
        'Mínimo': 'low',
        'M�nimo': 'low',
        'Fechamento': 'close',
        'Volume': 'volume',
        'Quantidade': 'quantity'
    }

    for src, dst in col_map.items():
        if src in df.columns:
            df[dst] = df[src]

    # Função auxiliar para converter números no formato BR (ex: '27.803,00')
    def br_to_float(s):
        if pd.isna(s):
            return None
        if isinstance(s, (int, float)):
            return s
        # remove pontos de milhares e troca vírgula decimal
        try:
            cleaned = str(s).replace('.', '').replace(',', '.')
            return pd.to_numeric(cleaned, errors='coerce')
        except Exception:
            return pd.to_numeric(s, errors='coerce')

    # Converter colunas numéricas padronizadas
    for num_col in ['open', 'high', 'low', 'close', 'volume', 'quantity']:
        if num_col in df.columns:
            df[num_col] = df[num_col].apply(br_to_float)

    # Ordena e retorna colunas essenciais
    cols = [c for c in ['symbol', 'datetime', 'open', 'high', 'low', 'close', 'volume', 'quantity'] if c in df.columns]
    return df[cols]
