# app/controllers/event_controller.py
from flask import Blueprint, request, jsonify
from app.repos.event_repo import EventRepository

event_bp = Blueprint('events', __name__, url_prefix='/events')
repo = EventRepository()

# Obtener todos los eventos
@event_bp.route('/', methods=['GET'])
def get_events():
    events = repo.get_all()
    events_list = [e.__dict__ for e in events]
    for e in events_list:
        e.pop('_sa_instance_state', None)  # Quitar metadata de SQLAlchemy
    return jsonify(events_list), 200

# Obtener un evento por ID
@event_bp.route('/<int:event_id>', methods=['GET'])
def get_event(event_id):
    event = repo.get_by_id(event_id)
    if not event:
        return jsonify({"error": "Evento no encontrado"}), 404
    data = event.__dict__
    data.pop('_sa_instance_state', None)
    return jsonify(data), 200

# Crear un nuevo evento
@event_bp.route('/', methods=['POST'])
def create_event():
    data = request.get_json()
    try:
        event = repo.create(data)
        result = event.__dict__
        result.pop('_sa_instance_state', None)
        return jsonify(result), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

# Actualizar un evento
@event_bp.route('/<int:event_id>', methods=['PUT'])
def update_event(event_id):
    data = request.get_json()
    try:
        event = repo.update(event_id, data)
        if not event:
            return jsonify({"error": "Evento no encontrado"}), 404
        result = event.__dict__
        result.pop('_sa_instance_state', None)
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400

# Eliminar un evento
@event_bp.route('/<int:event_id>', methods=['DELETE'])
def delete_event(event_id):
    try:
        success = repo.delete(event_id)
        if not success:
            return jsonify({"error": "Evento no encontrado"}), 404
        return jsonify({"message": "Evento eliminado correctamente"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400
