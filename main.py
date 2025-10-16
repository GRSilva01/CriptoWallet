# /main.py

# Importa as funções que criamos nos outros arquivos
from database.db_manager import criar_tabela, inserir_preco
from data_collector.yfinance_collector import buscar_preco_atual
from analysis.data_analyzer import analisar_e_plotar_historico
import time

def rodar_pipeline():
    """
    Orquestra todo o processo: cria tabela, coleta dados, insere no banco e analisa.
    """
    print("--- INICIANDO PROJETO CARTEIRA INTELIGENTE ---")
    
    # 1. Garante que a tabela no banco de dados existe
    criar_tabela()

    # 2. Define quais criptos queremos monitorar
    criptos_para_monitorar = {
        "Bitcoin": "BTC-USD",
        "Ethereum": "ETH-USD"
    }

    # 3. Busca o preço atual de cada uma e insere no banco
    print("\n--- COLETANDO DADOS ATUAIS ---")
    for nome, ticker in criptos_para_monitorar.items():
        preco = buscar_preco_atual(ticker)
        if preco is not None:
            inserir_preco(nome_cripto=nome, preco=preco)
        # Pequena pausa para não sobrecarregar a API
        time.sleep(1) 

    # 4. Roda a análise para cada cripto com base no histórico do banco
    print("\n--- GERANDO ANÁLISES ---")
    for nome in criptos_para_monitorar.keys():
        analisar_e_plotar_historico(nome)

# --- Ponto de entrada do programa ---
if __name__ == "__main__":
    rodar_pipeline()