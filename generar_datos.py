import os
import sqlite3
import pandas as pd
import numpy as np

# Crear estructura de carpetas del repositorio
os.makedirs("datos_bootcamp", exist_ok=True)
os.makedirs("notebooks", exist_ok=True)
np.random.seed(42)

# 1. Generar tabla CLIENTES
ciudades = ["Madrid", "Barcelona", "Valencia", "Sevilla", "Bilbao", "Málaga"]
clientes = pd.DataFrame({
    "id_cliente": range(1001, 1201),
    "nombre": [f"Cliente_{i}" for i in range(1, 201)],
    "ciudad": np.random.choice(ciudades, size=200, p=[0.30, 0.25, 0.15, 0.12, 0.10, 0.08]),
    "segmento": np.random.choice(["VIP", "Estándar"], size=200, p=[0.25, 0.75]),
    "fecha_registro": pd.date_range("2025-01-01", periods=200, freq="D").astype(str)
})

# 2. Generar tabla PRODUCTOS
productos = pd.DataFrame({
    "id_producto": range(1, 11),
    "nombre_producto": [
        "Portátil Pro 15", "Monitor 27 4K", "Teclado Mecánico", "Ratón Ergonómico",
        "Silla Oficina Pro", "Escritorio Elevable", "Lámpara LED",
        "Auriculares ANC", "Webcam FullHD", "Mochila Tech"
    ],
    "categoria": [
        "Informática", "Informática", "Accesorios", "Accesorios",
        "Mobiliario", "Mobiliario", "Hogar",
        "Audio", "Accesorios", "Accesorios"
    ],
    "precio_unitario": [1150.0, 340.0, 89.0, 45.0, 260.0, 420.0, 35.0, 180.0, 65.0, 55.0],
    "stock_actual": [15, 22, 50, 80, 12, 8, 40, 30, 25, 60]
})

# 3. Generar tabla PEDIDOS
fechas_pedidos = pd.date_range("2026-01-01", "2026-03-31", freq="h")
pedidos = pd.DataFrame({
    "id_pedido": range(5001, 6001),
    "id_cliente": np.random.choice(clientes["id_cliente"], size=1000),
    "fecha_pedido": np.random.choice(fechas_pedidos, size=1000).astype(str),
    "estado": np.random.choice(["Completado", "Cancelado", "Devuelto"], size=1000, p=[0.85, 0.08, 0.07])
})

# 4. Generar tabla VENTAS_DETALLE
prod_sample = productos.sample(n=1500, replace=True, random_state=42).reset_index(drop=True)
ventas_detalle = pd.DataFrame({
    "id_venta": range(1, 1501),
    "id_pedido": np.random.choice(pedidos["id_pedido"], size=1500),
    "id_producto": prod_sample["id_producto"],
    "unidades": np.random.randint(1, 5, size=1500),
    "precio_unitario": prod_sample["precio_unitario"]
})

# Guardar archivos CSV
clientes.to_csv("datos_bootcamp/clientes.csv", index=False)
productos.to_csv("datos_bootcamp/productos.csv", index=False)
pedidos.to_csv("datos_bootcamp/pedidos.csv", index=False)
ventas_detalle.to_csv("datos_bootcamp/ventas_detalle.csv", index=False)

# Crear y poblar base de datos SQLite
conn = sqlite3.connect("datos_bootcamp/ecommerce_iberica.db")
clientes.to_sql("clientes", conn, if_exists="replace", index=False)
productos.to_sql("productos", conn, if_exists="replace", index=False)
pedidos.to_sql("pedidos", conn, if_exists="replace", index=False)
ventas_detalle.to_sql("ventas_detalle", conn, if_exists="replace", index=False)
conn.close()

print("Repositorio generado con éxito en la carpeta 'datos_bootcamp/'.")
