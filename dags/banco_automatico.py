
# Importamos libreras y herramientas para trabajar 
from airflow import DAG
from airflow.operators.python  import PythonOperator
from datetime import datetime
import json
import requests
import pandas as pd
import os 

# Confifuracion usadon 'host.docker.internal'

API_URL = 'http://host.docker.internal:8000/generar_movimientos/50000'
RUTA_GUARDADO = "/opt/airflow/dags/transacciones_airflow.csv"

# Creamos una funcion para extraer los datos.

def extraer_datos_banco():
    print(f" Iniciamos extraccion desde: {API_URL}")
    
    try:
        # Hacemos peticion a la API
        respuesta = requests.get(API_URL, timeout=300)
        
        if respuesta.status_code == 200:
            datos = respuesta.json()
            print(f" Se descargaron {len(datos)}: transacciones")
            
            # Convertir datos a DataFrame
            df = pd.DataFrame(datos)
            
            # Guarda en csv
            df.to_csv(RUTA_GUARDADO, index=False)
            print(f" Archivo guardado exitosamente {RUTA_GUARDADO}")
            
        else:
            print(F" Error API: {respuesta.status_code}")
    except Exception as e:
        print(f" Error critico {e}")
        raise e
with DAG(
    dag_id = 'etl_banco_diario',      # Nombre del robot 
    start_date=datetime(2023, 1, 1),  # Fecha creacion de robot 
    schedule_interval = None,         # No automático por ahora (Manual)
    catchup=False                     # No intentes recuperar días perdidos
) as dag: 
    tarea_extraccion = PythonOperator(
         task_id = 'extraer_transacciones',
        python_callable=extraer_datos_banco
    )
       
    
    
    tarea_extraccion