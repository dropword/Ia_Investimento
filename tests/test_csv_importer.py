import pandas as pd
from modules.csv_importer import import_csv

def test_import_csv_br_format(tmp_path):
    csv_content = (
        "Ativo;Data;Hora;Abertura;Máximo;Mínimo;Fechamento;Volume;Quantidade\n"
        "MNQFUT;01/01/2026;09:00:00;1.000,00;1.100,00;900,00;1.050,00;1.000,00;10\n"
    )
    p = tmp_path / "sample.csv"
    p.write_text(csv_content, encoding='latin1')

    df = import_csv(str(p))

    assert 'symbol' in df.columns
    assert 'datetime' in df.columns
    assert df['symbol'].iloc[0] == 'MNQFUT'
    assert df['open'].iloc[0] == 1000.0
    assert df['high'].iloc[0] == 1100.0
    assert df['low'].iloc[0] == 900.0
    assert df['close'].iloc[0] == 1050.0
    assert df['quantity'].iloc[0] == 10
    assert pd.notna(df['datetime'].iloc[0])
