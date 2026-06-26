import { defineStore } from "pinia";
import { ref } from "vue";
import { roomApi } from "@/api/rooms";
import type { Room } from "@/api/rooms";

export const useRoomStore = defineStore("room", () => {
  const rooms = ref<Room[]>([]);
  const loading = ref(false);
  const currentRoom = ref<Room | null>(null);

  async function fetchRooms() {
    loading.value = true;
    try {
      const res = await roomApi.list();
      rooms.value = res.data.data;
    } finally {
      loading.value = false;
    }
  }

  async function createRoom(data: { name: string; icon?: string; sort_order?: number }) {
    await roomApi.create(data);
    await fetchRooms();
  }

  async function updateRoom(id: number, data: { name?: string; icon?: string; sort_order?: number }) {
    await roomApi.update(id, data);
    await fetchRooms();
  }

  async function deleteRoom(id: number) {
    await roomApi.remove(id);
    await fetchRooms();
  }

  return { rooms, loading, currentRoom, fetchRooms, createRoom, updateRoom, deleteRoom };
});
