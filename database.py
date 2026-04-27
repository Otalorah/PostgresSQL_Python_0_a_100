import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import declarative_base

Base = declarative_base()

load_dotenv()

USER_POSTGRES = os.getenv("USER_POSTGRES")
PASSWORD_POSTGRES = os.getenv("PASSWORD_POSTGRES")
DATABASE = os.getenv("DATABASE")

DATABASE_URL = f"postgresql://{USER_POSTGRES}:{PASSWORD_POSTGRES}@localhost:5432/{DATABASE}"

engine = create_engine(
   DATABASE_URL,
   echo=True,  # Cambia a False en producción
   pool_size=5,              # Número de conexiones permanentes
   max_overflow=5,           # Conexiones adicionales bajo demanda
   pool_recycle=3600,        # Reciclar conexiones cada hora
   pool_pre_ping=True,       # Verificar que la conexión esté viva antes de usarla
   pool_timeout=30           # Timeout para obtener una conexión del pool
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def create_tables():
   Base.metadata.create_all(bind=engine)


def get_db():
   db = SessionLocal()
   try:
      yield db
   finally:
      db.close()
