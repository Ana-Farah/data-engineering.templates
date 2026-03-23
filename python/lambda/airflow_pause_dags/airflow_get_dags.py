from secrets_manager import SecretsManager
from slack_message import SlackMessage
import pymysql


def lambda_handler(event, context):
    # Getting svc_pause_dags secret
    secrets = SecretsManager('prd/engenhariadedados/airflow/svc_pause_dags', 'sa-east-1').get_secret()

    # Establish a connection to the MySQL database
    conn = pymysql.connect(
        host=secrets['host'],
        port=int(secrets['port']),
        database=secrets['database'],
        user=secrets['username'],
        password=secrets['password']
    )

    # Create a cursor object to interact with the database
    cur = conn.cursor()

    # Execute a query
    query = """WITH ranked_dags AS (
                    SELECT
                        dag_id,
                        state,
                        execution_date,
                        ROW_NUMBER() OVER (PARTITION BY dag_id ORDER BY execution_date DESC) AS rn
                    FROM
                        airflow.dag_run
                ),
                failed_dags AS (
                    SELECT
                        dag_id
                    FROM
                        ranked_dags
                    WHERE
                        state = 'failed'
                        AND rn <= 5
                    GROUP BY
                        dag_id
                    HAVING
                        COUNT(*) = 5
                )
                SELECT
                    dag_id
                FROM
                    airflow.dag d
                WHERE
                    dag_id IN (SELECT dag_id FROM failed_dags)
                    AND is_active = 1
                    AND is_paused = 0"""
    cur.execute(query)

    # Fetch the result
    result = cur.fetchall()

    # Check if the result is not empty
    if len(result) > 0:
        # Insert the rows into the temporary table
        insert_query = "INSERT INTO airflow_processes.tmp_pause_dags (dag_id) VALUES (%s)"
        cur.executemany(insert_query, [(row[0],) for row in result])

        message = "Lista de DAGs. / List of DAGs.: \n"
        for dag_id in result:
            message += f"- <https://airflow.de.in.devneon.com.br/dags/{dag_id[0]}/grid|{dag_id[0]}>\n"
        SlackMessage(message=message).send_message()
    else:
        print("Nenhuma DAG falhando durante as últimas 5 execuções!")

    # Commit the changes
    conn.commit()

    # Close the cursor and connection
    cur.close()
    conn.close()