from app.models.room import Room


class RoomService:
    def __init__(self, db):
        self.db = db

    def list_rooms(self, user_id: int):
        return self.db.query(Room).filter(Room.user_id == user_id).order_by(Room.sort_order).all()

    def create_room(self, user_id: int, data) -> Room:
        room = Room(name=data.name, icon=data.icon, user_id=user_id, sort_order=data.sort_order or 0)
        self.db.add(room)
        self.db.commit()
        self.db.refresh(room)
        return room

    def get_room(self, room_id: int, user_id: int) -> Room | None:
        return self.db.query(Room).filter(Room.id == room_id, Room.user_id == user_id).first()

    def update_room(self, room_id: int, user_id: int, data) -> Room | None:
        room = self.get_room(room_id, user_id)
        if not room:
            return None
        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(room, key, value)
        self.db.commit()
        self.db.refresh(room)
        return room

    def delete_room(self, room_id: int, user_id: int) -> bool:
        room = self.get_room(room_id, user_id)
        if not room:
            return False
        self.db.delete(room)
        self.db.commit()
        return True
