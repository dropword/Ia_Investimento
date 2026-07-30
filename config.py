import os

# Configuração do Ativo no MetaTrader 5 (Alterável conforme o vencimento)
SYMBOL = "UsaTechSep26"

# Caminhos de Banco de Dados e Histórico
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "data", "mnq_analytics.db")
# CSV padrão (se quiser usar outro, altere aqui)
CSV_PATH = r"C:\Users\Paulo\Documents\Minha IA\MNQFUT_M_0_1min.csv"

# Parâmetros padrão das análises
LOOKBACK_DAYS_SUP_RES = 5    # Filtro de dias para Suporte e Resistência
TOP_SUP_RES_COUNT = 10       # Quantidade de pontos de Suporte/Resistência
