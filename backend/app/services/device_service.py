from fastapi import HTTPException, status

from app.models.device import Device
from app.models.room import Room


class DeviceService:
    def __init__(self, db, ws_manager=None):
        self.db = db
        self.ws_manager = ws_manager

    def list_devices(self, user_id: int, room_id: int | None = None, device_type: str | None = None):
        query = self.db.query(Device).join(Room).filter(Room.user_id == user_id)
        if room_id:
            query = query.filter(Device.room_id == room_id)
        if device_type:
            query = query.filter(Device.type == device_type)
        return query.all()

    def create_device(self, user_id: int, data) -> Device:
        # Verify room belongs to user
        if data.room_id:
            room = self.db.query(Room).filter(Room.id == data.room_id, Room.user_id == user_id).first()
            if not room:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Room not found")

        device = Device(
            name=data.name,
            type=data.type,
            room_id=data.room_id,
            icon=data.icon,
            attributes=data.attributes or {},
        )
        self.db.add(device)
        self.db.commit()
        self.db.refresh(device)
        return device

    def get_device(self, device_id: int, user_id: int) -> Device | None:
        return (
            self.db.query(Device)
            .join(Room)
            .filter(Device.id == device_id, Room.user_id == user_id)
            .first()
        )

    def update_device(self, device_id: int, user_id: int, data) -> Device:
        device = self.get_device(device_id, user_id)
        if not device:
            return None
        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(device, key, value)
        self.db.commit()
        self.db.refresh(device)
        return device

    def delete_device(self, device_id: int, user_id: int) -> bool:
        device = self.get_device(device_id, user_id)
        if not device:
            return False
        self.db.delete(device)
        self.db.commit()
        return True

    async def control_device(self, device_id: int, user_id: int, action: str, params: dict) -> Device:
        device = self.get_device(device_id, user_id)
        if not device:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Device not found")

        # Apply action
        if action == "turn_on":
            device.power = "on"
        elif action == "turn_off":
            device.power = "off"
        elif action == "set_brightness" and device.type == "light":
            attrs = device.attributes or {}
            attrs["brightness"] = params.get("value", 50)
            device.attributes = attrs
        elif action == "set_temperature" and device.type == "thermostat":
            attrs = device.attributes or {}
            attrs["temperature"] = params.get("value", 26)
            device.attributes = attrs
        elif action == "set_mode" and device.type == "thermostat":
            attrs = device.attributes or {}
            attrs["mode"] = params.get("value", "cool")
            device.attributes = attrs
        elif action == "set_position" and device.type == "curtain":
            attrs = device.attributes or {}
            attrs["position"] = params.get("value", 0)
            device.attributes = attrs
        else:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Unknown action: {action}")

        self.db.commit()
        self.db.refresh(device)

        # Broadcast via WebSocket
        if self.ws_manager:
            import json
            from datetime import datetime

            event = {
                "type": "device_status",
                "device_id": device.id,
                "status": device.status,
                "power": device.power,
                "attributes": device.attributes or {},
                "device_type": device.type,
                "updated_at": device.updated_at.isoformat() if device.updated_at else datetime.now().isoformat(),
            }
            await self.ws_manager.send_to_user(user_id, json.dumps(event))

        return device
