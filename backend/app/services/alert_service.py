from sqlalchemy.orm import Session

from app.models.alert_record import AlertRecord
from app.models.device import Device
from app.models.room import Room


class AlertService:
    def __init__(self, db: Session, ws_manager=None):
        self.db = db
        self.ws_manager = ws_manager

    def list_alerts(self, user_id: int, is_read: bool | None = None, level: str | None = None):
        query = (
            self.db.query(AlertRecord)
            .join(Device)
            .join(Room)
            .filter(Room.user_id == user_id)
        )
        if is_read is not None:
            query = query.filter(AlertRecord.is_read == is_read)
        if level:
            query = query.filter(AlertRecord.level == level)
        return query.order_by(AlertRecord.created_at.desc()).limit(200).all()

    def get_unread_count(self, user_id: int) -> int:
        return (
            self.db.query(AlertRecord)
            .join(Device)
            .join(Room)
            .filter(Room.user_id == user_id, AlertRecord.is_read == False)
            .count()
        )

    def mark_read(self, alert_id: int, user_id: int) -> bool:
        alert = (
            self.db.query(AlertRecord)
            .join(Device)
            .join(Room)
            .filter(AlertRecord.id == alert_id, Room.user_id == user_id)
            .first()
        )
        if not alert:
            return False
        alert.is_read = True
        self.db.commit()
        return True

    def mark_all_read(self, user_id: int) -> int:
        alerts = (
            self.db.query(AlertRecord)
            .join(Device)
            .join(Room)
            .filter(Room.user_id == user_id, AlertRecord.is_read == False)
            .all()
        )
        count = len(alerts)
        for alert in alerts:
            alert.is_read = True
        self.db.commit()
        return count

    async def create_alert(self, device_id: int, alert_type: str, message: str, level: str = "info", user_id: int | None = None):
        alert = AlertRecord(
            device_id=device_id,
            type=alert_type,
            message=message,
            level=level,
        )
        self.db.add(alert)
        self.db.commit()
        self.db.refresh(alert)

        # Broadcast via WebSocket
        if self.ws_manager and user_id:
            import json
            event = {
                "type": "alert_new",
                "id": alert.id,
                "device_id": alert.device_id,
                "alert_type": alert.type,
                "message": alert.message,
                "level": alert.level,
                "created_at": alert.created_at.isoformat() if alert.created_at else "",
            }
            await self.ws_manager.send_to_user(user_id, json.dumps(event))

        return alert
