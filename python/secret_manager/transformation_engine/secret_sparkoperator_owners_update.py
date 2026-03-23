import boto3
import json

# se ocorrer erro mudar a região default da aws para us-west-2 (local onde a secret fica)
# no arquivo .aws/credencials

# Nome do seu segredo
SECRET_NAME = "prod/airflow/sparkoperator/owners"

# Crie um cliente para o AWS Secrets Manager
client = boto3.client("secretsmanager", region_name='us-west-2')

def inclui_time_secret(current_secret_value, nome_time: str):
    owner_s3_limited = current_secret_value.get("owner_s3_limited")
    print(current_secret_value)
    # Adiciona uma nova entrada ao JSON

    if (owner_s3_limited.get(nome_time) or owner_s3_limited.get(nome_time.upper()) or owner_s3_limited.get(nome_time.lower())):
        print("Key já consta na secret.")
        return
    serviceaccount = nome_time.replace(" ", "")
    irsa = nome_time.replace(" ", "_")
    nova_entrada = {f"{nome_time}": {"service_account": f"serviceaccount-{serviceaccount.lower()}", "irsa": f"ISRA_AIRFLOW_IAC_{irsa.upper()}-PROD"}}
    owner_s3_limited.update(nova_entrada)
    print("="*100)
    print(current_secret_value)
    print(f"\nSerá incluída a seguinte chave: {nova_entrada}")
    continuar = input("Devemos continuar? [s/n]\n")
    if (continuar == "s"):
        # Atualiza o valor do segredo com o JSON modificado
        client.put_secret_value(
            SecretId=SECRET_NAME,
            SecretString=json.dumps(current_secret_value)
        )
        print(f"Segredo {SECRET_NAME} atualizado com sucesso.")
    else:
        print("Finalizado SEM atualizar a secret.")


try:
    # Obtém o valor atual do segredo
    response = client.get_secret_value(SecretId=SECRET_NAME)
    current_secret_value = json.loads(response["SecretString"])
    nome_time = input("Qual o nome do time?\n")
    inclui_time_secret(current_secret_value, nome_time)
except Exception as e:
    print(f"Erro ao atualizar o segredo {SECRET_NAME}: {str(e)}")
