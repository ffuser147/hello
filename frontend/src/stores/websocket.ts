import { defineStore } from "pinia";
import { ref } from "vue";
import { SmartHomeWebSocket } from "@/utils/websocket";
import { useDeviceStore } from "./device";

export const useWebSocketStore = defineStore("websocket", () => {
  const connected = ref(false);
  let ws: SmartHomeWebSocket | null = null;

  function connect(token: string) {
    if (ws) ws.close();
    const wsUrl = `${import.meta.env.VITE_WS_URL || "ws://localhost:8000"}/ws?token=${token}`;
    ws = new SmartHomeWebSocket(wsUrl);

    ws.on("connected", () => {
      connected.value = true;
    });

    ws.on("disconnected", () => {
      connected.value = false;
    });

    ws.on("device_status", (data) => {
      const deviceStore = useDeviceStore();
      deviceStore.updateDeviceStatus(data);
    });
  }

  function disconnect() {
    ws?.close();
    ws = null;
    connected.value = false;
  }

  return { connected, connect, disconnect };
});
