#  Detección de Fraude Bancario: Pipeline de Datos End-to-End

Este proyecto simula la arquitectura de datos de una entidad bancaria para la detección de fraudes financieros. Implementa un flujo completo de Ingeniería de Datos (ETL), desde la generación de transacciones sintéticas hasta el procesamiento distribuido con Apache Spark.

##  Arquitectura del Proyecto

El sistema consta de 3 componentes principales:

1.  **Fuente de Datos (API Transaccional):**
    * Desarrollada con **FastAPI** y **Python**.
    * Simula un Core Bancario generando transacciones en tiempo real (compras, transferencias, retiros).
    * Genera escenarios de fraude aleatorios (fondos insuficientes, claves erradas, etc.).

2.  **Orquestación (Apache Airflow en Docker):**
    * Despliegue de Airflow utilizando **Docker Containers**.
    * **DAG `etl_banco_diario`:** Automatiza la extracción diaria de datos desde la API.
    * Conexión híbrida entre contenedores Docker y el host local (Windows) para la persistencia de datos.

3.  **Procesamiento Big Data (Apache Spark):**
    * Script ETL utilizando **PySpark**.
    * Ingesta de grandes volúmenes de datos (50,000+ registros).
    * Transformación y agregación para identificar patrones de rechazo y calcular montos en riesgo.

## 🛠️ Tecnologías Utilizadas

* **Lenguaje:** Python 3.9
* **Orquestación:** Apache Airflow 2.7
* **Infraestructura:** Docker & Docker Compose
* **Procesamiento:** Apache Spark (PySpark)
* **API Framework:** FastAPI & Uvicorn
* **Análisis Exploratorio:** Pandas

## 🚀 Cómo ejecutar este proyecto

### Prerrequisitos
* Docker Desktop instalado.
* Python 3.x
* Java 11 o 17 (para Spark).

### Paso 1: Levantar la Infraestructura
```bash
docker-compose up -d

Paso 2: Iniciar el Core Bancario (API)
Desde la carpeta raíz del proyecto, ejecuta:
```bash
uvicorn scripts.api_banco:app --reload
La API estará disponible en http://127.0.0.1:8000.

La API estará disponible en http://127.0.0.1:8000.

Paso 3: Ejecutar el Pipeline de Datos
Acceder a Airflow: Abre tu navegador en http://localhost:8080 (Usuario: admin / Contraseña: admin).

Activar el DAG: Busca etl_banco_diario, activa el interruptor (ON) y haz clic en el botón Trigger DAG (Play).

Verificar Extracción: Espera a que la tarea termine (círculo verde oscuro). Esto generará el archivo transacciones_airflow.csv en la carpeta dags/.

Paso 4: Procesamiento con Spark
Una vez extraídos los datos, ejecuta el script de procesamiento distribuido para generar el reporte de fraudes:

python scripts/procesamiento_spark.py