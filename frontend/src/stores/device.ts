import { defineStore } from "pinia";
import { ref } from "vue";
import { deviceApi } from "@/api/devices";
import type { Device, DeviceStatusEvent } from "@/api/devices";

export const useDeviceStore = defineStore("device", () => {
  const devices = ref<Device[]>([]);
  const loading = ref(false);

  async function fetchDevices(roomId?: number) {
    loading.value = true;
    try {
      const params = roomId ? { room_id: roomId } : undefined;
      const res = await deviceApi.list(params);
      devices.value = res.data.data;
    } finally {
      loading.value = false;
    }
  }

  async function controlDevice(id: number, action: string, params?: Record<string, unknown>) {
    await deviceApi.control(id, action, params || {});
    // Optimistic update
    const device = devices.value.find((d) => d.id === id);
    if (device) {
      if (action === "turn_on") device.power = "on";
      if (action === "turn_off") device.power = "off";
      if (action === "set_brightness" && params) {
        if (!device.attributes) device.attributes = {};
        device.attributes.brightness = params.value as number;
      }
    }
  }

  function updateDeviceStatus(event: DeviceStatusEvent) {
    const idx = devices.value.findIndex((d) => d.id === event.device_id);
    if (idx >= 0) {
      devices.value[idx] = { ...devices.value[idx], ...event };
    }
  }

  return { devices, loading, fetchDevices, controlDevice, updateDeviceStatus };
});
