
# Instalamos librerias de pyspark
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum, count, desc 

# Iniciamos la sesion Spark 

print(" Iniciando el Apache Spark... ")
spark = SparkSession.builder.appName("DetectorFraudeBanco").getOrCreate()

# Rutas de archivos
archivo_entrada = "dags/transacciones_airflow.csv"
archivo_salida = "reporte_fraude_spark"

# Cargar los datos
print(f" Leyendo archivos {archivo_entrada}")
df = spark.read.csv(archivo_entrada, header=True, inferSchema=True)

# Transformar los datos
print(" Procesadon datos masivos...")

# Filtrar solo las RECHAZADAS
df_fraude = df.filter(col("estado") == "RECHAZADA")

# Agrupar por razon y contar 
reporte = df_fraude.groupBy("razon_rechazo")\
    .agg(count("*").alias("Total_Casos"), sum("monto").alias("Dinero_Intentado"))\
    .orderBy(col("Total_Casos").desc())

# Mostrar resultado en consola
print("n\ --- REPORTE DE SEGURIDA SPARK --- ")
reporte.show()

# Guarda resultados. (Spark guarda en carpeta no en archivos)
df_reporte_final = reporte.toPandas()

# Guardamos un archivo CSV
df_reporte_final.to_csv("Resul_fraude_final.csv", index=False)

print("Proceso Spark Terminado.")
print(f" Archivo creado: resultado_final_fraude.csv")

# Apagar motor Spark
spark.stop