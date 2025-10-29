print("🔍 Iniciando prueba...")

try:
    from app.repos.event_repo import EventRepository
    print("✅ Import correcto")

    repo = EventRepository()
    print("✅ Repositorio cargado")

    nuevo = repo.create({
        "title": "Festival de Teatro",
        "description": "Evento cultural en Medellín",
        "venue_name": "Teatro Pablo Tobón",
        "address": "Cra. 40 #51-24",
        "latitude": 6.2442,
        "longitude": -75.5812,
        "tags": "teatro,cultura",
        "source_url": "https://ejemplo.com"
    })
    print("✅ Evento creado:", nuevo.title)

    eventos = repo.get_all()
    print(f"✅ Total eventos: {len(eventos)}")

except Exception as e:
    print("❌ Error:", e)
