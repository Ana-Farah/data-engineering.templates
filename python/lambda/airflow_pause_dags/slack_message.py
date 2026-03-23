import os
from datetime import datetime, timedelta
from secrets_manager import SecretsManager
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError


class SlackMessage():

    def __init__(self, message):
        self.message = message
    
    def get_secret(self):
        secrets = SecretsManager('prod/engenhariadedados/slack/dag_manager', 'sa-east-1').get_secret()
        bot_token = secrets['bot_user_token']

        return bot_token
    
    def message_client(self, text=None, thread_ts=None):
        self.text = text
        self.thread_ts = thread_ts

        slack_token = self.get_secret()
        client = WebClient(token=slack_token)
        channel = "ask-data-engineering"

        return client.chat_postMessage(
                channel=channel,
                text=self.text,
                thread_ts=self.thread_ts
        )
    
    def send_message(self):
        
        try:
            message = self.message
            # Calculate the date one week later
            next_week = datetime.now() + timedelta(weeks=1)
            next_week_date = next_week.strftime("%d/%m")
            
            text_ptBR = f""":airflow: *Pausa de DAGs com erro* :airflow:\n\n
:alerta: Bom dia! :alerta:
No próximo dia {next_week_date}, as DAGs que apresentaram falhas nas cinco últimas execuções serão pausadas.
Essa medida visa reduzir os custos associados ao processamento de tarefas que estão recorrendo a erros na plataforma de dados.
A lista completa das DAGs que serão pausadas pode ser encontrada na thread.\n\n
:dados: _*Plataforma de Dados*_ :dados:
:us: en-us version in comments :us:"""
            
            text_enUS = f""":airflow: *Pause of DAGs with error* :airflow:\n\n
:alerta: Good morning! :alerta:
On {next_week_date}, DAGs that have failed in the last five runs will be paused.
This measure aims to reduce the costs associated with processing tasks that are resorting to errors in the data platform.
The full list of DAGs that will be paused can be found in the thread.\n\n
:dados: _*Data Platform*_ :dados:"""

            # Send a message to a channel
            response = self.message_client(text=text_ptBR)

            # Get the timestamp of the message just sent
            ts = response['ts']
            
            # Reply to the message in english
            self.message_client(text=text_enUS,thread_ts=ts)

            # Reply to the message with the list of DAGs
            self.message_client(text=message,thread_ts=ts)

        except SlackApiError as e:
            print(f"Error posting message: {e}")