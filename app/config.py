from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Datos de conexión
SERVER = "localhost\\SQLEXPRESS02"  # Tu servidor
DATABASE = "CulturAppDB"            # Tu base de datos
USERNAME = ""                       # Vacío si usas autenticación de Windows
PASSWORD = ""                       # Vacío si usas autenticación de Windows

# Cadena de conexión
DATABASE_URL = (
    f"mssql+pyodbc://@{SERVER}/{DATABASE}?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes"
)

# Configuración de SQLAlchemy
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
