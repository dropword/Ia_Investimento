class MT5Streamer:
    """Scaffold para integração MetaTrader5.

    Implementação real deve usar a API `MetaTrader5` e gerenciamento de sessão.
    """
    def __init__(self, symbol: str):
        self.symbol = symbol

    def start(self):
        raise NotImplementedError("MT5 streaming não implementado. Forneça credenciais/implementação.")

    def stop(self):
        pass
