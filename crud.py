from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import List, Optional
from datetime import date, datetime
import models
import schemas

# CRUD para Sucursal
def get_sucursal(db: Session, sucursal_id: int) -> Optional[models.Sucursal]:
    return db.query(models.Sucursal).filter(models.Sucursal.id == sucursal_id).first()

def get_sucursales(db: Session, skip: int = 0, limit: int = 100) -> List[models.Sucursal]:
    return db.query(models.Sucursal).order_by(models.Sucursal.created_at.desc()).offset(skip).limit(limit).all()

def create_sucursal(db: Session, sucursal: schemas.SucursalCreate) -> models.Sucursal:
    db_sucursal = models.Sucursal(**sucursal.model_dump())
    db.add(db_sucursal)
    db.commit()
    db.refresh(db_sucursal)
    return db_sucursal

def update_sucursal(db: Session, sucursal_id: int, sucursal: schemas.SucursalUpdate) -> Optional[models.Sucursal]:
    db_sucursal = db.query(models.Sucursal).filter(models.Sucursal.id == sucursal_id).first()
    if db_sucursal:
        for key, value in sucursal.model_dump(exclude_unset=True).items():
            setattr(db_sucursal, key, value)
        db.commit()
        db.refresh(db_sucursal)
    return db_sucursal

def delete_sucursal(db: Session, sucursal_id: int) -> bool:
    db_sucursal = db.query(models.Sucursal).filter(models.Sucursal.id == sucursal_id).first()
    if db_sucursal:
        db.delete(db_sucursal)
        db.commit()
        return True
    return False

# CRUD para Vendedor
def get_vendedor(db: Session, vendedor_id: int) -> Optional[models.Vendedor]:
    return db.query(models.Vendedor).filter(models.Vendedor.id == vendedor_id).first()

def get_vendedores(db: Session, skip: int = 0, limit: int = 100) -> List[models.Vendedor]:
    return db.query(models.Vendedor).order_by(models.Vendedor.created_at.desc()).offset(skip).limit(limit).all()

def create_vendedor(db: Session, vendedor: schemas.VendedorCreate) -> models.Vendedor:
    db_vendedor = models.Vendedor(**vendedor.model_dump())
    db.add(db_vendedor)
    db.commit()
    db.refresh(db_vendedor)
    return db_vendedor

def update_vendedor(db: Session, vendedor_id: int, vendedor: schemas.VendedorUpdate) -> Optional[models.Vendedor]:
    db_vendedor = db.query(models.Vendedor).filter(models.Vendedor.id == vendedor_id).first()
    if db_vendedor:
        for key, value in vendedor.model_dump(exclude_unset=True).items():
            setattr(db_vendedor, key, value)
        db.commit()
        db.refresh(db_vendedor)
    return db_vendedor

def delete_vendedor(db: Session, vendedor_id: int) -> bool:
    db_vendedor = db.query(models.Vendedor).filter(models.Vendedor.id == vendedor_id).first()
    if db_vendedor:
        db.delete(db_vendedor)
        db.commit()
        return True
    return False

# CRUD para Venta
def get_venta(db: Session, venta_id: int) -> Optional[models.Venta]:
    return db.query(models.Venta).filter(models.Venta.id == venta_id).first()

def get_ventas(db: Session, skip: int = 0, limit: int = 100) -> List[models.Venta]:
    return db.query(models.Venta).order_by(models.Venta.fecha.desc()).offset(skip).limit(limit).all()

def get_ventas_by_fecha(db: Session, fecha: date) -> List[models.Venta]:
    return db.query(models.Venta).filter(
        text("DATE(fecha) = :fecha")
    ).params(fecha=fecha).order_by(models.Venta.fecha.desc()).all()

def get_ventas_by_vendedor(db: Session, vendedor_id: int) -> List[models.Venta]:
    return db.query(models.Venta).filter(
        models.Venta.vendedor_id == vendedor_id
    ).order_by(models.Venta.fecha.desc()).all()

def get_ventas_by_sucursal(db: Session, sucursal_id: int) -> List[models.Venta]:
    return db.query(models.Venta).filter(
        models.Venta.sucursal_id == sucursal_id
    ).order_by(models.Venta.fecha.desc()).all()

def get_ventas_hoy(db: Session) -> List[models.Venta]:
    return db.query(models.Venta).filter(
        text("DATE(fecha) = CURRENT_DATE")
    ).order_by(models.Venta.fecha.desc()).all()

def create_venta(db: Session, venta: schemas.VentaCreate) -> models.Venta:
    # Crear el diccionario de datos y agregar la fecha actual si no existe
    venta_data = venta.model_dump()
    if 'fecha' not in venta_data or venta_data['fecha'] is None:
        from datetime import datetime
        venta_data['fecha'] = datetime.now()
    
    db_venta = models.Venta(**venta_data)
    db.add(db_venta)
    db.commit()
    db.refresh(db_venta)
    return db_venta

def update_venta(db: Session, venta_id: int, venta: schemas.VentaUpdate) -> Optional[models.Venta]:
    db_venta = db.query(models.Venta).filter(models.Venta.id == venta_id).first()
    if db_venta:
        for key, value in venta.model_dump(exclude_unset=True).items():
            setattr(db_venta, key, value)
        db.commit()
        db.refresh(db_venta)
    return db_venta

def delete_venta(db: Session, venta_id: int) -> bool:
    db_venta = db.query(models.Venta).filter(models.Venta.id == venta_id).first()
    if db_venta:
        db.delete(db_venta)
        db.commit()
        return True
    return False
