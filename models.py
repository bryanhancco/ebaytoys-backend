from sqlalchemy import Column, Integer, String, DECIMAL, DateTime, Enum as SQLEnum, ForeignKey, Text
from sqlalchemy.sql import func
from database import Base
import enum

class ModalidadPagoEnum(enum.Enum):
    EFECTIVO = "Efectivo"
    YAPE = "Yape"
    OTRO = "Otro"

class Sucursal(Base):
    __tablename__ = "sucursal"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre = Column(String(255), nullable=False)
    direccion = Column(String(255), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Vendedor(Base):
    __tablename__ = "vendedor"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre = Column(String(255), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Venta(Base):
    __tablename__ = "venta"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    vendedor_id = Column(Integer, ForeignKey("vendedor.id"), nullable=False)
    sucursal_id = Column(Integer, ForeignKey("sucursal.id"), nullable=False)
    producto = Column(String(255), nullable=False)
    precio_unitario = Column(DECIMAL(10, 2), nullable=False)
    cantidad = Column(Integer, nullable=False)
    modalidad_pago = Column(SQLEnum(ModalidadPagoEnum), nullable=False)  # Enum para PostgreSQL
    fecha = Column(DateTime(timezone=True), default=func.now(), server_default=func.now(), nullable=False)
    total = Column(DECIMAL(10, 2), nullable=False)
