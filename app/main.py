from flask import Flask, jsonify
from flask_cors import CORS
from app.controllers.event_controller import event_bp
from app.config import Base, engine

app = Flask(__name__)
CORS(app)

# Crear tablas automáticamente
Base.metadata.create_all(bind=engine)

# Registrar blueprints
app.register_blueprint(event_bp)

@app.route('/')
def home():
    return "✅ API de CulturApp funcionando"

# Manejo de errores
@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Recurso no encontrado"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Error interno del servidor"}), 500

if __name__ == '__main__':
    app.run(debug=True)

