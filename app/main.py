from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import text
from pydantic import BaseModel, EmailStr
from app.config import SessionLocal
from typing import List
from datetime import date, time

app = FastAPI()

# --- Configuración de CORS ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # El origen de tu frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Modelos Pydantic ---

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    nombre: str
    email: EmailStr
    rol: str

class EventCreate(BaseModel):
    titulo: str
    descripcion: str
    fecha: date
    hora: time | None = None
    ubicacion: str
    latitud: float | None = None
    longitud: float | None = None
    creado_por: int

class UserAction(BaseModel):
    user_id: int

class EventUpdate(BaseModel):
    user_id: int
    titulo: str
    descripcion: str
    fecha: date
    hora: time | None = None
    ubicacion: str

class EventOut(BaseModel):
    id: int
    titulo: str
    descripcion_corta: str
    fecha: str
    hora: str
    ubicacion: str
    estado: str
    destacado: bool
    creador_nombre: str
    categoria_nombre: str | None
    latitud: float | None
    longitud: float | None

    class Config:
        orm_mode = True

# --- Dependencia de Base de Datos ---

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Endpoints de Autenticación ---

@app.post("/api/register")
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    try:
        id_rol = 2
        query = text("EXEC dbo.sp_Usuarios_Create @nombre=:nombre, @correo=:correo, @contrasena=:contrasena, @id_rol=:id_rol")
        result = db.execute(query, {"nombre": user.name, "correo": user.email, "contrasena": user.password, "id_rol": id_rol})
        db.commit()
        new_user_id = result.scalar_one_or_none()
        if new_user_id is None:
            raise HTTPException(status_code=500, detail="No se pudo crear el usuario.")
        return {"message": "Usuario registrado con éxito ✅", "userId": new_user_id}
    except Exception as e:
        db.rollback()
        if "UNIQUE KEY constraint" in str(e):
            raise HTTPException(status_code=409, detail="Ese correo ya está registrado")
        raise HTTPException(status_code=500, detail=f"Error interno del servidor: {str(e)}")

@app.post("/api/login", response_model=UserOut)
def login_user(user: UserLogin, db: Session = Depends(get_db)):
    query = text("SELECT u.id, u.nombre, u.correo, r.nombre AS rol FROM dbo.Usuarios u JOIN dbo.Roles r ON u.id_rol = r.id WHERE u.correo = :correo AND u.contrasena = HASHBYTES('SHA2_256', :contrasena) AND u.estado = 'ACTIVO'")
    result = db.execute(query, {"correo": user.email, "contrasena": user.password}).mappings().first()
    if not result:
        raise HTTPException(status_code=401, detail="Correo o contraseña incorrectos.")
    return dict(result)

# --- Endpoints de Eventos ---

@app.get("/api/events", response_model=List[EventOut])
def get_all_events(db: Session = Depends(get_db)):
    try:
        query = text("SELECT id, titulo, descripcion_corta, fecha, hora, ubicacion, estado, destacado, creador_nombre, categoria_nombre, latitud, longitud FROM dbo.vw_Eventos_Detalle WHERE estado = 'PUBLICADO' ORDER BY fecha, hora")
        results = db.execute(query).mappings().all()
        return [dict(row) for row in results]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener los eventos: {str(e)}")

@app.get("/api/users/{user_id}/events", response_model=List[EventOut])
def get_user_events(user_id: int, db: Session = Depends(get_db)):
    try:
        query = text("SELECT * FROM dbo.vw_Eventos_Detalle WHERE creado_por = :user_id ORDER BY fecha DESC, hora DESC")
        results = db.execute(query, {"user_id": user_id}).mappings().all()
        return [dict(row) for row in results]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener los eventos del usuario: {str(e)}")

@app.post("/api/events/", response_model=EventOut)
def create_event(event: EventCreate, db: Session = Depends(get_db)):
    try:
        query = text("EXEC dbo.sp_Eventos_Create @titulo=:titulo, @descripcion=:descripcion, @fecha=:fecha, @hora=:hora, @ubicacion=:ubicacion, @latitud=:latitud, @longitud=:longitud, @creado_por=:creado_por")
        result = db.execute(query, event.dict())
        new_event_id = result.scalar_one_or_none()
        db.commit()
        if new_event_id is None:
            raise HTTPException(status_code=500, detail="No se pudo crear el evento.")
        get_new_event_query = text("SELECT * FROM dbo.vw_Eventos_Detalle WHERE id = :id")
        new_event_details = db.execute(get_new_event_query, {"id": new_event_id}).mappings().one()
        return new_event_details
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error al crear el evento: {str(e)}")

@app.put("/api/events/{event_id}", response_model=EventOut)
def update_event(event_id: int, event_data: EventUpdate, db: Session = Depends(get_db)):
    try:
        owner_check = db.execute(text("SELECT creado_por FROM dbo.Eventos WHERE id = :id"), {"id": event_id}).scalar_one_or_none()
        if owner_check is None:
            raise HTTPException(status_code=404, detail="El evento no existe.")
        if owner_check != event_data.user_id:
            raise HTTPException(status_code=403, detail="No tienes permiso para editar este evento.")
        
        query = text("EXEC dbo.sp_Eventos_Update @id=:id, @titulo=:titulo, @descripcion=:descripcion, @fecha=:fecha, @hora=:hora, @ubicacion=:ubicacion, @mod_usuario=:user_id")
        db.execute(query, {"id": event_id, **event_data.dict()})
        db.commit()
        
        updated_event = db.execute(text("SELECT * FROM dbo.vw_Eventos_Detalle WHERE id = :id"), {"id": event_id}).mappings().one()
        return updated_event
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error al actualizar el evento: {str(e)}")

@app.delete("/api/events/{event_id}", status_code=204)
def delete_event(event_id: int, user_action: UserAction, db: Session = Depends(get_db)):
    try:
        owner_check = db.execute(text("SELECT creado_por FROM dbo.Eventos WHERE id = :id"), {"id": event_id}).scalar_one_or_none()
        if owner_check is None:
            raise HTTPException(status_code=404, detail="El evento no existe.")
        if owner_check != user_action.user_id:
            raise HTTPException(status_code=403, detail="No tienes permiso para eliminar este evento.")

        query = text("EXEC dbo.sp_Eventos_Delete @id=:event_id, @usuario=:user_id")
        result = db.execute(query, {"event_id": event_id, "user_id": user_action.user_id})
        db.commit()

        if result.rowcount == 0:
            raise HTTPException(status_code=404, detail="El evento no fue encontrado o ya estaba inactivo.")
        
        return
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error al eliminar el evento: {str(e)}")
