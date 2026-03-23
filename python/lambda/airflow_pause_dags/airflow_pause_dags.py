from secrets_manager import SecretsManager
import pymysql


def lambda_handler(event, context):
    # Getting svc_pause_dags secret
    secrets = SecretsManager('prd/engenhariadedados/airflow/svc_pause_dags', 'sa-east-1').get_secret()

    # Establish a connection to the PostgreSQL database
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
    query = """SELECT count(*) FROM airflow_processes.tmp_pause_dags"""
    cur.execute(query)

    # Fetch the result
    result = cur.fetchall()
    result_count = result[0][0]

    # Check if the result is not empty
    if result_count > 0:
        validate_query = """WITH ranked_dags AS (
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
                                    airflow_processes.tmp_pause_dags tpd
                                WHERE
                                    tpd.dag_id IN (SELECT dag_id FROM failed_dags)
                                    AND tpd.dag_id IN (SELECT dag_id FROM airflow.dag d WHERE d.is_active = 1 AND d.is_paused = 0)"""

        # Fetch the dag_ids from the validate_query result
        cur.execute(validate_query)
        dag_ids_to_pause = cur.fetchall()

        if dag_ids_to_pause:
            # Update the dag_ids in the dag table
            update_query = """UPDATE airflow.dag
                              SET is_paused = true
                              WHERE dag_id IN %s"""
            cur.execute(update_query, (tuple(dag_id[0] for dag_id in dag_ids_to_pause),))
        
        # Delete the rows into the temporary table
        delete_query = "DELETE FROM airflow_processes.tmp_pause_dags"
        cur.execute(delete_query)
        
        print(f"Um total de {len(dag_ids_to_pause)} DAGs foram pausadas após a validação.")
    else:
        print("Não há DAGs a serem pausadas.")

    # Commit the changes
    conn.commit()

    # Close the cursor and connection
    cur.close()
    conn.close()