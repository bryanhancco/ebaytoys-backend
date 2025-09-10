# EbayToys Backend API

Backend desarrollado con FastAPI para el manejo de sucursales, vendedores y ventas.

## Características

- **FastAPI**: Framework web moderno y rápido para construir APIs
- **SQLAlchemy**: ORM para el manejo de base de datos
- **PostgreSQL**: Base de datos principal
- **Pydantic**: Validación de datos y serialización
- **CORS**: Configurado para permitir requests desde el cliente Android

## Instalación

1. Instalar dependencias:
```bash
pip install -r requirements.txt
```

2. Configurar variables de entorno:
```bash
cp .env.example .env
# Editar .env con los valores de tu base de datos
```

3. Correr el servidor:
```bash
python run_server.py
```

El servidor estará disponible en `http://localhost:8000`

## API Endpoints

### Sucursales
- `GET /sucursales/` - Obtener todas las sucursales
- `GET /sucursales/{id}` - Obtener sucursal por ID
- `POST /sucursales/` - Crear nueva sucursal
- `PUT /sucursales/{id}` - Actualizar sucursal
- `DELETE /sucursales/{id}` - Eliminar sucursal

### Vendedores
- `GET /vendedores/` - Obtener todos los vendedores
- `GET /vendedores/{id}` - Obtener vendedor por ID
- `POST /vendedores/` - Crear nuevo vendedor
- `PUT /vendedores/{id}` - Actualizar vendedor
- `DELETE /vendedores/{id}` - Eliminar vendedor

### Ventas
- `GET /ventas/` - Obtener todas las ventas
- `GET /ventas/{id}` - Obtener venta por ID
- `GET /ventas/fecha/{fecha}` - Obtener ventas por fecha
- `GET /ventas/vendedor/{vendedor_id}` - Obtener ventas por vendedor
- `GET /ventas/sucursal/{sucursal_id}` - Obtener ventas por sucursal
- `GET /ventas/hoy/` - Obtener ventas de hoy
- `POST /ventas/` - Crear nueva venta
- `PUT /ventas/{id}` - Actualizar venta
- `DELETE /ventas/{id}` - Eliminar venta

## Documentación

Una vez que el servidor esté corriendo, puedes acceder a:
- Documentación interactiva: `http://localhost:8000/docs`
- Documentación alternativa: `http://localhost:8000/redoc`

## Estructura del Proyecto

```
backend/
├── main.py              # Aplicación principal FastAPI
├── models.py            # Modelos SQLAlchemy
├── schemas.py           # Schemas Pydantic
├── crud.py              # Operaciones CRUD
├── database.py          # Configuración de base de datos
├── requirements.txt     # Dependencias
├── run_server.py        # Script para correr el servidor
└── .env.example         # Ejemplo de variables de entorno
```
