from modules.csv_importer import import_csv
from modules.db_manager import DBManager
from modules.analytics import run_analytics
from config import DB_PATH, CSV_PATH, SYMBOL

def main():
    db = DBManager(DB_PATH)
    try:
        df = import_csv(CSV_PATH)
        db.save_dataframe('historico', df)
        results = run_analytics(df, symbol=SYMBOL)
        print('Resultados (exemplo):')
        for r in results:
            print(r)
    finally:
        db.close()

if __name__ == '__main__':
    main()
