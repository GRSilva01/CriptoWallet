# /analisador_em_tempo_real.py

import matplotlib.pyplot as plt
import matplotlib.animation as animation
import pandas as pd
import mysql.connector
from database.db_config import DB_CONFIG

# --- CONFIGURAÇÕES ---
INTERVALO_DE_ATUALIZACAO = 5000 # 5 segundos

# --- MUDANÇA 1: Criando a grade de subplots ---
# plt.subplots(2, 1) cria uma figura com 2 linhas e 1 coluna.
# sharex=True faz com que os dois gráficos compartilhem o mesmo eixo X (tempo),
# então, ao dar zoom em um, o outro acompanha.
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 9), sharex=True)

def buscar_dados_do_banco(cripto_nome):
    """Lê os dados mais recentes de uma cripto específica do banco."""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        query = f"SELECT preco, timestamp FROM historico_precos WHERE nome_cripto = '{cripto_nome}' ORDER BY timestamp"
        df = pd.read_sql(query, conn)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        return df
    except mysql.connector.Error as err:
        print(f"Erro ao ler dados do MySQL: {err}")
        return pd.DataFrame()
    finally:
        if 'conn' in locals() and conn.is_connected():
            conn.close()

def atualizar_graficos(frame):
    """
    Função que a animação vai chamar para redesenhar os gráficos.
    """
    # --- MUDANÇA 2: Limpar e desenhar cada gráfico separadamente ---
    
    # Limpa os eixos individuais
    ax1.clear()
    ax2.clear()

    # --- Gráfico 1: Bitcoin (no eixo de cima, ax1) ---
    df_btc = buscar_dados_do_banco("Bitcoin")
    if not df_btc.empty:
        ax1.plot(df_btc['timestamp'], df_btc['preco'], marker='o', linestyle='-', color='blue')
        ax1.set_title('Evolução do Preço do Bitcoin')
        ax1.set_ylabel('Preço (USD)')
        ax1.grid(True)

    # --- Gráfico 2: Ethereum (no eixo de baixo, ax2) ---
    df_eth = buscar_dados_do_banco("Ethereum")
    if not df_eth.empty:
        ax2.plot(df_eth['timestamp'], df_eth['preco'], marker='o', linestyle='-', color='red')
        ax2.set_title('Evolução do Preço do Ethereum')
        ax2.set_ylabel('Preço (USD)')
        ax2.grid(True)

    # Configuração final da figura
    ax2.set_xlabel('Data e Hora da Coleta') # O label do X só precisa ir no de baixo
    fig.suptitle('Dashboard de Criptomoedas (Em Tempo Real)', fontsize=16)
    
    # --- MUDANÇA 3: Ajusta o layout para não sobrepor os títulos ---
    fig.tight_layout(rect=[0, 0.03, 1, 0.95]) # Ajusta para o super-título caber

# Cria o objeto de animação que vai chamar a função 'atualizar_graficos'
ani = animation.FuncAnimation(fig, atualizar_graficos, interval=INTERVALO_DE_ATUALIZACAO, cache_frame_data=False)

print("Iniciando visualizador em tempo real. Feche a janela do gráfico para parar.")
plt.show()