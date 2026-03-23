import requests
import json
import base64
from datetime import datetime, timedelta
import logging


def clear_dag_run(AIRFLOW_BASE_URL, DAG_ID, headers, current_utc_time):
    data_run_id = str(current_utc_time).replace("Z", "") 
    clear_endpoint_url = f"{AIRFLOW_BASE_URL}/api/v1/dags/{DAG_ID}/dagRuns/manual__{data_run_id}+00:00/clear"
    payload = {
        "dry_run": False
    }
    try:
        response = requests.post(clear_endpoint_url, headers=headers, data=json.dumps(payload))
        if response.status_code == 200:
            logging.info(f"DAG '{DAG_ID}' limpa com sucesso!")
        else:
            logging.info(f"{clear_endpoint_url}")
            logging.info(f"Erro ao limpar DAG '{DAG_ID}'. Status: {response.status_code}")
            logging.info(response.text)
    except requests.exceptions.ConnectionError:
        logging.info(f"Erro de conexão ao tentar limpar DAG '{DAG_ID}'.")
    except Exception as e:
        logging.info(f"Ocorreu um erro inesperado ao limpar DAG '{DAG_ID}': {e}")


def trigger_dag_run(AIRFLOW_BASE_URL, DAG_ID, headers, start_date, conf):
    start_date_plus_3_hours = start_date + timedelta(hours=3)
    current_utc_time = start_date_plus_3_hours.isoformat(timespec='seconds') + 'Z'

    payload = {
        "logical_date": current_utc_time,
        "conf": conf
    }

# --- URL do Endpoint ---
    endpoint_url = f"{AIRFLOW_BASE_URL}/api/v1/dags/{DAG_ID}/dagRuns"

# --- Fazendo a Requisição POST ---
    try:
        response = requests.post(endpoint_url, headers=headers, data=json.dumps(payload))

    # Verifica o status da resposta
        if response.status_code == 200:
            logging.info(f"DAG run para '{DAG_ID}' triggered com sucesso!")
            logging.info("Resposta do Airflow:")
            logging.info(json.dumps(response.json(), indent=2))
        elif response.status_code == 401:
            logging.info("Erro de autenticação: Verifique seu usuário e senha.")
            logging.info(response.text)
        elif response.status_code == 404:
            logging.info(f"Erro: DAG '{DAG_ID}' não encontrada ou URL incorreta. Status: {response.status_code}")
            logging.info(response.text)
        elif response.status_code == 409:
            logging.info(f"Conflito ao triggar DAG '{DAG_ID}'. Tentando rodar um clear DAG...")
            clear_dag_run(AIRFLOW_BASE_URL, DAG_ID, headers, current_utc_time)  # Chama a função para limpar a DAG
        else:
            logging.info(f"Erro ao triggar DAG run. Status: {response.status_code}")
            logging.info("Detalhes do Erro:")
            logging.info(response.text)

    except requests.exceptions.ConnectionError:
        logging.info(f"Erro de conexão: Verifique se o Airflow Webserver está rodando em '{AIRFLOW_BASE_URL}'.")
    except Exception as e:
        logging.info(f"Ocorreu um erro inesperado: {e}")

# Configuração do logging
logging.basicConfig(
    level=logging.INFO,  # Define o nível mínimo de mensagens que serão exibidas
    format="%(asctime)s - %(levelname)s - %(message)s",  # Formato das mensagens
    handlers=[
        logging.StreamHandler()  # Direciona as mensagens para o console
    ]
)
logging.info("Iniciando o script para triggar DAG runs no Airflow...")
# --- Configurações ---
AIRFLOW_BASE_URL = "https://airflow.de.in.devneon.com.br"  # Altere para a URL do seu Airflow
DAG_ID = input("Qual a DAG_ID?")                # Substitua pelo ID da sua DAG
USERNAME = input("Qual seu usuário do Airflow?")            # Seu usuário do Airflow
PASSWORD = input("Qual sua senha do Airflow?")        # Sua senha do Airflow
data_inicio = input("Qual a data inicio (YYYY-MM-DD)?") 
data_fim = input("Qual a data fim (YYYY-MM-DD)?") 

# --- Autenticação (Basic Auth) ---
# Se você estiver usando um token de API, a autenticação pode ser diferente.
# Consulte a documentação do Airflow para detalhes de autenticação.
auth_string = f"{USERNAME}:{PASSWORD}"
headers = {
    "Content-Type": "application/json",
    "Authorization": "Basic " + base64.b64encode(auth_string.encode()).decode("utf-8")
}

start_date = datetime.strptime(data_inicio, "%Y-%m-%d")
end_date = datetime.strptime(data_fim, "%Y-%m-%d")

# Loop para iterar sobre o intervalo de datas
current_date = start_date
while current_date <= end_date:
    logging.info(f"Triggering DAG run for date: {current_date.strftime('%Y-%m-%d')}")
    
    # Configuração do payload para o DAG run
    conf = {
        "params": {
            "start_date": f"{start_date}"
        }
    }
    
    trigger_dag_run(AIRFLOW_BASE_URL, DAG_ID, headers, current_date, conf)
    current_date += timedelta(days=1)  # Incrementa um dia