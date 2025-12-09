from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

# 1. La función que saluda
def saludar():
    print("¡Hola! Soy tu primer robot funcionando 🤖")

# 2. La definición del DAG
with DAG(
    dag_id='mi_primer_dag',
    start_date=datetime(2023, 1, 1),
    schedule_interval=None,
    catchup=False
) as dag:

    # 3. La tarea
    tarea_saludo = PythonOperator(
        task_id='tarea_decir_hola',
        python_callable=saludar
    )
    
    # 4. Orden de ejecución
    tarea_saludo