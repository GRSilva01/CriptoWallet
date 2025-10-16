# /database/db_manager.py

import mysql.connector
from mysql.connector import errorcode
from datetime import datetime
from .db_config import DB_CONFIG # Importa a configuração do arquivo ao lado

def criar_tabela():
    """Conecta ao banco e cria a tabela 'historico_precos' se ela não existir."""
    TABLE_NAME = 'historico_precos'
    TABLE_SQL = f"""
    CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nome_cripto VARCHAR(50) NOT NULL,
        preco DECIMAL(15, 2) NOT NULL,
        timestamp DATETIME NOT NULL
    ) ENGINE=InnoDB;
    """
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        cursor.execute(TABLE_SQL)
        print(f"Tabela '{TABLE_NAME}' verificada/criada com sucesso!")
    except mysql.connector.Error as err:
        print(f"Erro no banco de dados: {err.msg}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()

def inserir_preco(nome_cripto, preco):
    """Insere um novo registro de preço de uma cripto no banco de dados."""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        sql_insert = "INSERT INTO historico_precos (nome_cripto, preco, timestamp) VALUES (%s, %s, %s)"
        timestamp_atual = datetime.now()
        dados = (nome_cripto, preco, timestamp_atual)
        
        cursor.execute(sql_insert, dados)
        conn.commit()
        
        print(f"Dados inseridos: {nome_cripto}, Preço: {preco:.2f}")

    except mysql.connector.Error as err:
        print(f"Erro ao inserir dados: {err}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()