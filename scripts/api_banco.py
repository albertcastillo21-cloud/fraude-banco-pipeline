from fastapi import FastAPI
from faker import Faker
import random

# 1. Encendemos la maquinaria
app = FastAPI()
fake = Faker()

# 2. Definimos las reglas del juego bancario
TIPO_TRANSACCION = ['COMPRA_TDC', 'TRANSFERENCIA', 'RETIRO_CAJERO', 'PAGO_SERVICIOS']
ESTADO = ['APROBADA', 'RECHAZADA', 'PENDIENTE']
COMERCIOS = ['Amazon', 'Netflix', 'Uber', 'Supermercado', 'Gasolinera', 'Restaurante']

@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido al Simulador del Core Bancario v1.0"}

# 3. El Endpoint (Botón) Mágico
@app.get("/generar_movimientos/{cantidad}")
def generar_movimientos(cantidad: int):
    """
    Genera transacciones bancarias falsas.
    """
    movimientos = []

    for _ in range(cantidad):
        # Aquí creamos una transacción falsa
        transaccion = {
            "id_transaccion": fake.uuid4(),           # ID único del movimiento
            "fecha": fake.date_time_this_year(),      # Fecha y hora exacta
            "cliente": fake.name(),                   # Nombre del cliente
            "numero_cuenta": fake.iban(),             # Número de cuenta internacional falso
            "tipo_operacion": random.choice(TIPO_TRANSACCION), # Qué hizo (Compra, Retiro...)
            "comercio": random.choice(COMERCIOS),     # Dónde gastó
            "monto": round(random.uniform(5.0, 5000.0), 2), # Monto entre $5 y $5000
            "moneda": "USD",
            "estado": random.choice(ESTADO)           # ¿Pasó la tarjeta o rebotó?
        }
        
        # Lógica extra: Si es RECHAZADA, añadimos una razón
        if transaccion["estado"] == "RECHAZADA":
            transaccion["razon_rechazo"] = random.choice(["FONDOS_INSUFICIENTES", "POSIBLE_FRAUDE", "CLAVE_ERRADA"])
        else:
            transaccion["razon_rechazo"] = None

        movimientos.append(transaccion)

    return movimientos