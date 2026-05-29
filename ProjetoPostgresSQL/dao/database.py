import os
import pg8000
from dotenv import load_dotenv

load_dotenv() # -> carrega o arquivo .env

def get_db_conection():
    #Retrona a conexão ativa com o postgresSQL
    try:
        return pg8000.connect(
            host=os.environ.get('DB_HOST'),
            database=os.environ.get('DB_NAME'),
            user=os.environ('DB_USER'),
            password=os.environ.get('DB_PASSWORD'),
            port=os.environ.get('DB_PORT')
        )
    except Exception as e:
        print (f'Erro de conexão: {e}')
        return None    


def executar_query(sql, params=None, fetch=False):
    """Executar instrução SQL contra inejção de código"""    
    conn = get_db_conection()
    if not conn: return None
    response = None
    try:
        cursor = conn.cursor()
        cursor.execute(sql, params) if params else cursor.execute(sql)
        if fetch:
            #significa que tem um select
            brutos = cursor.fetchall()
            colunas = [col[0] for col in cursor.description]
            response = [dict(zip(colunas,linha)) for linha in brutos]
        else:
            # se não for fetch, significa que será uma alteração no banco
            # insert, update ou delete
            conn.commit()
            response = True
        cursor.close()
    except Exception as e:
        print(f'Erro sql: {e}'); conn.rollback()
    finally:
        conn.close()
    return response


