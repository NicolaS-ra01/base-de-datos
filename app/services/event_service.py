from app.repos.event_repo import EventsRepository

class EventsService:

    @staticmethod
    def list_events():
        return EventsRepository.get_all()

    @staticmethod
    def get_event(event_id: int):
        return EventsRepository.get_by_id(event_id)

    @staticmethod
    def create_event(data: dict):
        return EventsRepository.create(data)

    @staticmethod
    def update_event(event_id: int, data: dict):
        return EventsRepository.update(event_id, data)

    @staticmethod
    def delete_event(event_id: int):
        return EventsRepository.delete(event_id)
