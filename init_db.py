"""
Script para inicializar la base de datos con las tablas y tipos necesarios.
Ejecutar este script antes de iniciar el servidor por primera vez.
"""

from sqlalchemy import text
from database import engine, Base
import models

def create_enum_type():
    """Crear el tipo enum en PostgreSQL si no existe"""
    with engine.connect() as conn:
        # Verificar si el enum ya existe
        result = conn.execute(text("""
            SELECT EXISTS (
                SELECT 1 FROM pg_type 
                WHERE typname = 'modalidadpagoenum'
            );
        """))
        
        enum_exists = result.scalar()
        
        if not enum_exists:
            # Crear el enum type
            conn.execute(text("""
                CREATE TYPE modalidadpagoenum AS ENUM ('Efectivo', 'Yape', 'Otro');
            """))
            conn.commit()
            print("✅ Enum 'modalidadpagoenum' creado exitosamente")
        else:
            print("ℹ️  Enum 'modalidadpagoenum' ya existe")

def create_tables():
    """Crear todas las tablas definidas en los modelos"""
    Base.metadata.create_all(bind=engine)
    print("✅ Tablas creadas exitosamente")

def insert_sample_data():
    """Insertar datos de ejemplo"""
    from sqlalchemy.orm import sessionmaker
    from models import ModalidadPagoEnum
    import datetime
    from decimal import Decimal
    
    SessionLocal = sessionmaker(bind=engine)
    db = SessionLocal()
    
    try:
        # Verificar si ya hay datos
        existing_sucursales = db.query(models.Sucursal).count()
        if existing_sucursales > 0:
            print("ℹ️  La base de datos ya contiene datos")
            return
        
        # Insertar sucursales de ejemplo
        sucursal1 = models.Sucursal(
            nombre="Sucursal Centro",
            direccion="Av. Principal 123"
        )
        sucursal2 = models.Sucursal(
            nombre="Sucursal Norte",
            direccion="Calle Norte 456"
        )
        
        db.add(sucursal1)
        db.add(sucursal2)
        db.flush()  # Para obtener los IDs
        
        # Insertar vendedores de ejemplo
        vendedor1 = models.Vendedor(nombre="Juan Pérez")
        vendedor2 = models.Vendedor(nombre="María García")
        
        db.add(vendedor1)
        db.add(vendedor2)
        db.flush()
        
        # Insertar ventas de ejemplo
        venta1 = models.Venta(
            vendedor_id=vendedor1.id,
            sucursal_id=sucursal1.id,
            producto="Juguete Robot",
            precio_unitario=Decimal("25.99"),
            cantidad=2,
            modalidad_pago=ModalidadPagoEnum.EFECTIVO,
            total=Decimal("51.98")
        )
        
        venta2 = models.Venta(
            vendedor_id=vendedor2.id,
            sucursal_id=sucursal2.id,
            producto="Muñeca Barbie",
            precio_unitario=Decimal("35.50"),
            cantidad=1,
            modalidad_pago=ModalidadPagoEnum.YAPE,
            total=Decimal("35.50")
        )
        
        db.add(venta1)
        db.add(venta2)
        
        db.commit()
        print("✅ Datos de ejemplo insertados exitosamente")
        
    except Exception as e:
        db.rollback()
        print(f"❌ Error al insertar datos de ejemplo: {e}")
    finally:
        db.close()

def main():
    """Función principal para inicializar la base de datos"""
    print("🚀 Inicializando base de datos...")
    
    try:
        # 1. Crear enum type
        create_enum_type()
        
        # 2. Crear tablas
        create_tables()
        
        # 3. Insertar datos de ejemplo
        insert_sample_data()
        
        print("✅ Base de datos inicializada correctamente!")
        
    except Exception as e:
        print(f"❌ Error al inicializar la base de datos: {e}")
        raise

if __name__ == "__main__":
    main()
