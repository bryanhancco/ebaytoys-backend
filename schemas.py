from pydantic import BaseModel, Field
from datetime import datetime
from decimal import Decimal
from typing import Optional
from enum import Enum

class ModalidadPagoEnum(str, Enum):
    EFECTIVO = "Efectivo"
    YAPE = "Yape"
    OTRO = "Otro"

# Schemas para Sucursal
class SucursalBase(BaseModel):
    nombre: str = Field(..., max_length=255)
    direccion: Optional[str] = Field(None, max_length=255)

class SucursalCreate(SucursalBase):
    pass

class SucursalUpdate(SucursalBase):
    pass

class SucursalResponse(SucursalBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Schemas para Vendedor
class VendedorBase(BaseModel):
    nombre: str = Field(..., max_length=255)

class VendedorCreate(VendedorBase):
    pass

class VendedorUpdate(VendedorBase):
    pass

class VendedorResponse(VendedorBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Schemas para Venta
class VentaBase(BaseModel):
    vendedor_id: int
    sucursal_id: int
    producto: str = Field(..., max_length=255)
    precio_unitario: Decimal = Field(..., gt=0)
    cantidad: int = Field(..., gt=0)
    modalidad_pago: ModalidadPagoEnum
    total: Decimal = Field(..., gt=0)

class VentaCreate(VentaBase):
    fecha: Optional[datetime] = None

class VentaUpdate(VentaBase):
    pass

class VentaResponse(VentaBase):
    id: int
    fecha: datetime
    
    class Config:
        from_attributes = True

# Schema para respuestas de error
class ErrorResponse(BaseModel):
    detail: str
