import asyncio
from collections import defaultdict

from fastapi import WebSocket, WebSocketDisconnect


class ConnectionManager:
    """Manages WebSocket connections per user."""

    def __init__(self):
        self.active_connections: dict[int, set[WebSocket]] = defaultdict(set)
        self._lock = asyncio.Lock()

    async def connect(self, user_id: int, websocket: WebSocket):
        await websocket.accept()
        async with self._lock:
            self.active_connections[user_id].add(websocket)

    async def disconnect(self, user_id: int, websocket: WebSocket):
        async with self._lock:
            self.active_connections[user_id].discard(websocket)
            if not self.active_connections[user_id]:
                del self.active_connections[user_id]

    async def send_to_user(self, user_id: int, message: str):
        dead: set[WebSocket] = set()
        for ws in self.active_connections.get(user_id, set()):
            try:
                await ws.send_text(message)
            except (WebSocketDisconnect, RuntimeError):
                dead.add(ws)
        for ws in dead:
            await self.disconnect(user_id, ws)

    async def broadcast(self, message: str):
        for user_id in list(self.active_connections.keys()):
            await self.send_to_user(user_id, message)

    async def close_all(self):
        async with self._lock:
            for connections in self.active_connections.values():
                for ws in connections:
                    try:
                        await ws.close()
                    except RuntimeError:
                        pass
            self.active_connections.clear()
