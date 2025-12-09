import requests
import pandas as pd
import time

# Configuracion

API_URL = "http://127.0.0.1:8000/generar_movimientos/20000" # Pedimo 20000 datos
ARCHIVO_SALIDA = "transacciones_bancarias.csv"

def extrar_datos():
    print("Conectando al Core Bancario...")
    
    # Hacemos la peticion a la API (Como si entraras con el navegador)
    try:
        respuesta = requests.get(API_URL)
        
        # Verificamos si la petiicion fue exitosa (Codigo 200)
        if respuesta.status_code == 200:
            datos = respuesta.json() # Convertimos el texto a lista Python
            print(f" Exito Se descargaron {len(datos)} transacciones.")
            
            # Transformamos a tabla (DataFrame)
            df = pd.DataFrame(datos)
            
            # Guardamos en CSV 
            df.to_csv(ARCHIVO_SALIDA, index=False)
            print(f" Datos guardados en: {ARCHIVO_SALIDA}")
            
            # Mostramos una muestra
            print("\n --- Muestra de datos ---")
            print(df.head())
        else:
            print(f" Error en la API. Codigo: {respuesta.status_code}")
    except Exception as e:
        print(f" Ocurrrio un error grave: {e}")
        print(" ¿Seguro que Uvicorn esta corriendo en la otra terminal?")
if __name__ == "__main__":
    extrar_datos()