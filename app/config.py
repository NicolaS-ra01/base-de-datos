# app/config.py (Ejemplo de cómo podría ser)
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Reemplaza con tus credenciales y detalles del servidor
DB_SERVER = "localhost" # O el nombre de tu servidor SQL, ej: DESKTOP-ABC123\SQLEXPRESS
DB_DATABASE = "CulturAppDB"
DB_USERNAME = "SA" # El usuario que usas para SQL Server
DB_PASSWORD = "TuContraseñaSegura123!" # La contraseña de ese usuario
DB_DRIVER = "ODBC Driver 17 for SQL Server" # Asegúrate que coincida con el driver instalado

# Connection String para SQL Server con pyodbc
SQLALCHEMY_DATABASE_URL = f"mssql+pyodbc://{DB_USERNAME}:{DB_PASSWORD}@{DB_SERVER}/{DB_DATABASE}?driver={DB_DRIVER.replace(' ', '+')}"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
