import duckdb
import pandas as pd

class DBManager:
    def __init__(self, path):
        self.path = path
        self.conn = duckdb.connect(database=path)

    def save_dataframe(self, table: str, df: pd.DataFrame):
        # Salva um DataFrame em uma tabela DuckDB (substitui se existir)
        self.conn.register('tmp_df', df)
        self.conn.execute(f"DROP TABLE IF EXISTS {table}")
        self.conn.execute(f"CREATE TABLE {table} AS SELECT * FROM tmp_df")

    def close(self):
        self.conn.close()
