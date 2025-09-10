from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
from datetime import date

import models
import schemas
import crud
from database import SessionLocal, engine, get_db

# Crear las tablas en la base de datos
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="EbayToys API",
    description="API backend para el manejo de sucursales, vendedores y ventas",
    version="1.0.0"
)

# Configurar CORS para permitir requests desde el cliente Android
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especifica los dominios permitidos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rutas para Sucursales
@app.get("/sucursales/", response_model=List[schemas.SucursalResponse])
def read_sucursales(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Obtener todas las sucursales"""
    sucursales = crud.get_sucursales(db, skip=skip, limit=limit)
    return sucursales

@app.get("/sucursales/{sucursal_id}", response_model=schemas.SucursalResponse)
def read_sucursal(sucursal_id: int, db: Session = Depends(get_db)):
    """Obtener una sucursal por ID"""
    db_sucursal = crud.get_sucursal(db, sucursal_id=sucursal_id)
    if db_sucursal is None:
        raise HTTPException(status_code=404, detail="Sucursal no encontrada")
    return db_sucursal

@app.post("/sucursales/", response_model=schemas.SucursalResponse)
def create_sucursal(sucursal: schemas.SucursalCreate, db: Session = Depends(get_db)):
    """Crear una nueva sucursal"""
    return crud.create_sucursal(db=db, sucursal=sucursal)

@app.put("/sucursales/{sucursal_id}", response_model=schemas.SucursalResponse)
def update_sucursal(sucursal_id: int, sucursal: schemas.SucursalUpdate, db: Session = Depends(get_db)):
    """Actualizar una sucursal"""
    db_sucursal = crud.update_sucursal(db, sucursal_id=sucursal_id, sucursal=sucursal)
    if db_sucursal is None:
        raise HTTPException(status_code=404, detail="Sucursal no encontrada")
    return db_sucursal

@app.delete("/sucursales/{sucursal_id}")
def delete_sucursal(sucursal_id: int, db: Session = Depends(get_db)):
    """Eliminar una sucursal"""
    success = crud.delete_sucursal(db, sucursal_id=sucursal_id)
    if not success:
        raise HTTPException(status_code=404, detail="Sucursal no encontrada")
    return {"message": "Sucursal eliminada exitosamente"}

# Rutas para Vendedores
@app.get("/vendedores/", response_model=List[schemas.VendedorResponse])
def read_vendedores(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Obtener todos los vendedores"""
    vendedores = crud.get_vendedores(db, skip=skip, limit=limit)
    return vendedores

@app.get("/vendedores/{vendedor_id}", response_model=schemas.VendedorResponse)
def read_vendedor(vendedor_id: int, db: Session = Depends(get_db)):
    """Obtener un vendedor por ID"""
    db_vendedor = crud.get_vendedor(db, vendedor_id=vendedor_id)
    if db_vendedor is None:
        raise HTTPException(status_code=404, detail="Vendedor no encontrado")
    return db_vendedor

@app.post("/vendedores/", response_model=schemas.VendedorResponse)
def create_vendedor(vendedor: schemas.VendedorCreate, db: Session = Depends(get_db)):
    """Crear un nuevo vendedor"""
    return crud.create_vendedor(db=db, vendedor=vendedor)

@app.put("/vendedores/{vendedor_id}", response_model=schemas.VendedorResponse)
def update_vendedor(vendedor_id: int, vendedor: schemas.VendedorUpdate, db: Session = Depends(get_db)):
    """Actualizar un vendedor"""
    db_vendedor = crud.update_vendedor(db, vendedor_id=vendedor_id, vendedor=vendedor)
    if db_vendedor is None:
        raise HTTPException(status_code=404, detail="Vendedor no encontrado")
    return db_vendedor

@app.delete("/vendedores/{vendedor_id}")
def delete_vendedor(vendedor_id: int, db: Session = Depends(get_db)):
    """Eliminar un vendedor"""
    success = crud.delete_vendedor(db, vendedor_id=vendedor_id)
    if not success:
        raise HTTPException(status_code=404, detail="Vendedor no encontrado")
    return {"message": "Vendedor eliminado exitosamente"}

# Rutas para Ventas
@app.get("/ventas/", response_model=List[schemas.VentaResponse])
def read_ventas(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Obtener todas las ventas"""
    ventas = crud.get_ventas(db, skip=skip, limit=limit)
    return ventas

@app.get("/ventas/{venta_id}", response_model=schemas.VentaResponse)
def read_venta(venta_id: int, db: Session = Depends(get_db)):
    """Obtener una venta por ID"""
    db_venta = crud.get_venta(db, venta_id=venta_id)
    if db_venta is None:
        raise HTTPException(status_code=404, detail="Venta no encontrada")
    return db_venta

@app.get("/ventas/fecha/{fecha}", response_model=List[schemas.VentaResponse])
def read_ventas_by_fecha(fecha: date, db: Session = Depends(get_db)):
    """Obtener ventas por fecha específica"""
    ventas = crud.get_ventas_by_fecha(db, fecha=fecha)
    return ventas

@app.get("/ventas/vendedor/{vendedor_id}", response_model=List[schemas.VentaResponse])
def read_ventas_by_vendedor(vendedor_id: int, db: Session = Depends(get_db)):
    """Obtener ventas por vendedor"""
    ventas = crud.get_ventas_by_vendedor(db, vendedor_id=vendedor_id)
    return ventas

@app.get("/ventas/sucursal/{sucursal_id}", response_model=List[schemas.VentaResponse])
def read_ventas_by_sucursal(sucursal_id: int, db: Session = Depends(get_db)):
    """Obtener ventas por sucursal"""
    ventas = crud.get_ventas_by_sucursal(db, sucursal_id=sucursal_id)
    return ventas

@app.get("/ventas/hoy/", response_model=List[schemas.VentaResponse])
def read_ventas_hoy(db: Session = Depends(get_db)):
    """Obtener ventas de hoy"""
    ventas = crud.get_ventas_hoy(db)
    return ventas

@app.post("/ventas/", response_model=schemas.VentaResponse)
def create_venta(venta: schemas.VentaCreate, db: Session = Depends(get_db)):
    """Crear una nueva venta"""
    return crud.create_venta(db=db, venta=venta)

@app.put("/ventas/{venta_id}", response_model=schemas.VentaResponse)
def update_venta(venta_id: int, venta: schemas.VentaUpdate, db: Session = Depends(get_db)):
    """Actualizar una venta"""
    db_venta = crud.update_venta(db, venta_id=venta_id, venta=venta)
    if db_venta is None:
        raise HTTPException(status_code=404, detail="Venta no encontrada")
    return db_venta

@app.delete("/ventas/{venta_id}")
def delete_venta(venta_id: int, db: Session = Depends(get_db)):
    """Eliminar una venta"""
    success = crud.delete_venta(db, venta_id=venta_id)
    if not success:
        raise HTTPException(status_code=404, detail="Venta no encontrada")
    return {"message": "Venta eliminada exitosamente"}

@app.get("/")
def read_root():
    """Endpoint de bienvenida"""
    return {"message": "EbayToys API está funcionando correctamente"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
