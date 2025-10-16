# /coletor_continuo.py

import time
from database.db_manager import criar_tabela, inserir_preco
from data_collector.yfinance_collector import buscar_preco_atual

# --- CONFIGURAÇÕES ---
# Intervalo em segundos. 300 segundos = 5 minutos.
INTERVALO_DE_COLETA = 60 

criptos_para_monitorar = {
    "Bitcoin": "BTC-USD",
    "Ethereum": "ETH-USD"
}

def iniciar_coleta_continua():
    """
    Função principal que roda em loop para coletar e salvar os dados.
    """
    print("--- INICIANDO COLETOR CONTÍNUO ---")
    
    # 1. Garante que a tabela no banco de dados existe (só roda uma vez)
    criar_tabela()
    print("Tabela do banco de dados verificada.")
    print(f"A coleta de preços será feita a cada {INTERVALO_DE_COLETA / 60:.0f} minutos.")
    print("Para parar o coletor, pressione Ctrl+C")

    # 2. Loop infinito para continuar coletando
    while True:
        try:
            print("\n--- INICIANDO NOVO CICLO DE COLETA ---")
            
            # 3. Busca o preço de cada cripto e insere no banco
            for nome, ticker in criptos_para_monitorar.items():
                preco = buscar_preco_atual(ticker)
                if preco is not None:
                    inserir_preco(nome_cripto=nome, preco=preco)
                time.sleep(1) # Pausa pequena entre as chamadas da API

            # 4. Espera o tempo definido antes de começar o próximo ciclo
            print(f"--- Ciclo concluído. Aguardando {INTERVALO_DE_COLETA / 60:.0f} minutos... ---")
            time.sleep(INTERVALO_DE_COLETA)

        except KeyboardInterrupt:
            # Permite parar o loop de forma limpa com Ctrl+C
            print("\nColetor interrompido pelo usuário. Saindo...")
            break
        except Exception as e:
            # Pega outros possíveis erros (como falha de internet)
            print(f"Ocorreu um erro: {e}")
            print("Tentando novamente no próximo ciclo...")
            time.sleep(60) # Espera 1 minuto antes de tentar de novo

# --- Ponto de entrada do programa ---
if __name__ == "__main__":
    iniciar_coleta_continua()