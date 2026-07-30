import pandas as pd
from modules.db_manager import DBManager

def test_dbmanager_save_and_query(tmp_path):
    db_file = tmp_path / 'test_duck.db'
    db = DBManager(str(db_file))
    try:
        df = pd.DataFrame({'a': [1,2,3]})
        db.save_dataframe('historico', df)
        res = db.conn.execute('SELECT COUNT(*) FROM historico').fetchone()[0]
        assert res == 3
    finally:
        db.close()
