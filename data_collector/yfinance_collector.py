# /data_collector/yfinance_collector.py

import yfinance as yf

def buscar_preco_atual(ticker_symbol):
    """
    Busca o preço de mercado atual para um ticker (ex: 'BTC-USD').
    Retorna o preço como um float ou None se falhar.
    """
    try:
        ticker = yf.Ticker(ticker_symbol)
        # 'regularMarketPrice' é um bom indicador do preço atual
        preco_atual = ticker.info.get('regularMarketPrice')
        
        if preco_atual:
            print(f"Preço atual de {ticker_symbol} encontrado: {preco_atual}")
            return float(preco_atual)
        else:
            print(f"Não foi possível encontrar o preço atual para {ticker_symbol}.")
            return None
    except Exception as e:
        print(f"Erro ao buscar dados do yfinance para {ticker_symbol}: {e}")
        return None