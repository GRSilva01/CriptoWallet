# /analysis/data_analyzer.py

import pandas as pd
import matplotlib.pyplot as plt
import mysql.connector
from database.db_config import DB_CONFIG # Importa a config do banco

def analisar_e_plotar_historico(cripto_nome):
    """
    Lê os dados do banco, filtra por uma cripto e gera um gráfico de evolução.
    """
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        query = f"SELECT preco, timestamp FROM historico_precos WHERE nome_cripto = '{cripto_nome}' ORDER BY timestamp"
        df = pd.read_sql(query, conn)
        
    except mysql.connector.Error as err:
        print(f"Erro ao ler dados do MySQL: {err}")
        return # Sai da função se não conseguir ler
    finally:
        if 'conn' in locals() and conn.is_connected():
            conn.close()

    if df.empty:
        print(f"Nenhum dado encontrado para '{cripto_nome}' no banco de dados.")
        return

    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    print(f"\n--- Análise de {cripto_nome} ---")
    media_preco = df['preco'].mean()
    print(f"Preço médio registrado: ${media_preco:,.2f}")

    plt.figure(figsize=(12, 6))
    plt.plot(df['timestamp'], df['preco'], marker='o', linestyle='-')
    plt.title(f'Evolução do Preço de {cripto_nome} (Dados do Banco)')
    plt.xlabel('Data e Hora da Coleta')
    plt.ylabel('Preço (USD)')
    plt.grid(True)
    plt.show()