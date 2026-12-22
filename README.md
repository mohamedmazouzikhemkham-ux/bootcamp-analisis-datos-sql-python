# 📊 Bootcamp de Análisis de Datos con SQL y Python
### Repositorio Oficial del Libro — *Manual práctico desde cero hasta tu primer empleo como Data Analyst con proyectos reales de negocio*

Bienvenido al repositorio oficial de recursos prácticos del libro **Bootcamp de Análisis de Datos con SQL y Python**. Aquí encontrarás el script generador de los conjuntos de datos (`CSV` y base de datos relacional `SQLite`), la guía de instalación del entorno y la estructura recomendada para realizar todos los talleres y el **Proyecto Final Integrador (Capítulo 15)**.

---

## 📁 Estructura del Repositorio

```text
bootcamp-analisis-datos-sql-python/
│
├── generar_datos.py               # Script maestro para crear los CSV y la BD SQLite
├── requirements.txt               # Dependencias exactas del entorno Python
├── README.md                      # Esta guía de inicio rápido
│
├── datos_bootcamp/                # Carpeta generada automáticamente al ejecutar el script
│   ├── ecommerce_iberica.db       # Base de datos SQLite lista para consultas SQL
│   ├── clientes.csv               # Tabla maestra de clientes (200 registros)
│   ├── productos.csv              # Catálogo de productos y stock (10 registros)
│   ├── pedidos.csv                # Cabecera de pedidos trimestrales (1.000 registros)
│   └── ventas_detalle.csv         # Líneas de detalle de venta (1.500 registros)
│
└── notebooks/                     # Carpeta recomendada para tus cuadernos Jupyter (.ipynb)
    └── 15_proyecto_final.ipynb    # Proyecto End-to-End del Capítulo 15
```

---

## 🚀 Guía de Inicio Rápido (5 minutos)

### 1. Clonar o descargar este repositorio
Puedes descargar el repositorio pulsando en el botón verde **`Code` > `Download ZIP`** o clonarlo desde tu terminal:

```bash
git clone https://github.com/tu-usuario/bootcamp-analisis-datos-sql-python.git
cd bootcamp-analisis-datos-sql-python
```

### 2. Crear y activar tu entorno virtual (Capítulo 6)
Aísla las librerías del proyecto ejecutando en tu terminal:

```bash
# Crear entorno virtual
python -m venv venv

# Activar en Windows (PowerShell):
venv\Scripts\Activate.ps1

# Activar en Mac / Linux:
source venv/bin/activate
```

### 3. Instalar las dependencias necesarias
```bash
pip install -r requirements.txt
```

### 4. Generar los datasets CSV y la base de datos SQLite
Ejecuta el script incluido en la raíz del proyecto:

```bash
python generar_datos.py
```
Al finalizar verás el mensaje: `Repositorio generado con éxito en la carpeta 'datos_bootcamp/'`.

---

## 🗄️ Esquema de la Base de Datos (`ecommerce_iberica.db`)

Para resolver los ejercicios de los **Módulos 1 y 4**, trabajarás sobre un modelo relacional de cuatro tablas conectadas mediante claves primarias (`PK`) y foráneas (`FK`):

* **`clientes`**: `id_cliente` (PK), `nombre`, `ciudad`, `segmento` (*VIP* / *Estándar*), `fecha_registro`.
* **`productos`**: `id_producto` (PK), `nombre_producto`, `categoria`, `precio_unitario`, `stock_actual`.
* **`pedidos`**: `id_pedido` (PK), `id_cliente` (FK), `fecha_pedido`, `estado` (*Completado* / *Cancelado* / *Devuelto*).
* **`ventas_detalle`**: `id_venta` (PK), `id_pedido` (FK), `id_producto` (FK), `unidades`, `precio_unitario`.

---

## 🎯 Proyecto Final de Portafolio (Capítulo 15)

Te animamos a subir tu propia solución del **Proyecto Final Integrador (E-Commerce Ibérica)** a tu perfil personal de GitHub incluyendo:
1. El cuaderno `.ipynb` limpio y comentado paso a paso.
2. Las visualizaciones exportadas en alta resolución (`dashboard_ejecutivo_final.png`).
3. Un resumen ejecutivo con tus 3 recomendaciones principales de negocio.

---

## 📖 Consigue el Libro
¿Aún no tienes tu ejemplar en formato Kindle o Tapa Blanda? Encuéntralo en **Amazon** buscando:
> ***Bootcamp de Análisis de Datos con SQL y Python: Manual práctico desde cero hasta tu primer empleo como Data Analyst con proyectos reales de negocio***

---
*Copyright © 2026. Material educativo de libre uso para los lectores del libro.*
