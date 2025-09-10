from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

load_dotenv()

# Configuración para Neon PostgreSQL
PGHOST = os.getenv("PGHOST", "ep-wispy-feather-adorspd9-pooler.c-2.us-east-1.aws.neon.tech")
PGDATABASE = os.getenv("PGDATABASE", "neondb")
PGUSER = os.getenv("PGUSER", "neondb_owner")
PGPASSWORD = os.getenv("PGPASSWORD", "npg_wgpWin3G7xPd")
PGSSLMODE = os.getenv("PGSSLMODE", "require")

# Construir URL de conexión para PostgreSQL
DATABASE_URL = f"postgresql://{PGUSER}:{PGPASSWORD}@{PGHOST}/{PGDATABASE}?sslmode={PGSSLMODE}"

# También puede usar DATABASE_URL directamente desde el .env si está configurado
DATABASE_URL = os.getenv("DATABASE_URL", DATABASE_URL)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,  # Para verificar conexiones antes de usarlas
    pool_recycle=300,    # Reciclar conexiones cada 5 minutos
    echo=False           # Cambiar a True para ver logs SQL
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
