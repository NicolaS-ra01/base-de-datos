from app.models.event import Event
from app.config import SessionLocal

class EventRepository:
    """Repositorio para manejar operaciones CRUD sobre la entidad Event."""

    # Obtener todos los eventos
    def get_all(self):
        with SessionLocal() as db:
            return db.query(Event).all()

    # Buscar un evento por ID
    def get_by_id(self, event_id: int):
        with SessionLocal() as db:
            return db.query(Event).filter(Event.id == event_id).first()

    # Buscar eventos por nombre (opcional, útil para búsquedas)
    def get_by_name(self, name: str):
        with SessionLocal() as db:
            return db.query(Event).filter(Event.name.ilike(f"%{name}%")).all()

    # Crear un nuevo evento
    def create(self, data: dict):
        with SessionLocal() as db:
            try:
                event = Event(**data)
                db.add(event)
                db.commit()
                db.refresh(event)
                return event
            except Exception as e:
                db.rollback()
                raise e

    # Actualizar un evento existente
    def update(self, event_id: int, data: dict):
        with SessionLocal() as db:
            event = db.query(Event).filter(Event.id == event_id).first()
            if not event:
                return None
            try:
                for key, value in data.items():
                    setattr(event, key, value)
                db.commit()
                db.refresh(event)
                return event
            except Exception as e:
                db.rollback()
                raise e

    # Eliminar un evento
    def delete(self, event_id: int):
        with SessionLocal() as db:
            event = db.query(Event).filter(Event.id == event_id).first()
            if not event:
                return False
            try:
                db.delete(event)
                db.commit()
                return True
            except Exception as e:
                db.rollback()
                raise e
