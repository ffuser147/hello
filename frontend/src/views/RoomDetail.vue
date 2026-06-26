<template>
  <div class="room-detail">
    <div class="page-header">
      <el-button text @click="$router.push('/rooms')">
        <el-icon><ArrowLeft /></el-icon>返回
      </el-button>
      <h2>{{ roomName }}</h2>
      <el-button type="primary" @click="showAddDevice = true">
        <el-icon><Plus /></el-icon>添加设备
      </el-button>
    </div>

    <el-row :gutter="20">
      <el-col v-for="device in devices" :key="device.id" :span="8">
        <el-card shadow="hover" class="device-card" @click="$router.push(`/devices/${device.id}`)">
          <div class="device-header">
            <span class="device-name">{{ device.name }}</span>
            <el-tag :type="device.status === 'online' ? 'success' : 'info'" size="small">
              {{ device.status === 'online' ? '在线' : '离线' }}
            </el-tag>
          </div>
          <div class="device-type">{{ deviceTypeLabel(device.type) }}</div>
          <div class="device-power">
            电源: <el-tag :type="device.power === 'on' ? 'success' : ''" size="small">
              {{ device.power === 'on' ? '已开启' : '已关闭' }}
            </el-tag>
          </div>
        </el-card>
      </el-col>
      <el-col v-if="devices.length === 0 && !loading" :span="24">
        <el-empty description="暂无设备" />
      </el-col>
    </el-row>

    <!-- Add Device Dialog -->
    <el-dialog v-model="showAddDevice" title="添加设备" width="420px">
      <el-form :model="deviceForm" label-width="80px">
        <el-form-item label="设备名称">
          <el-input v-model="deviceForm.name" placeholder="请输入设备名称" />
        </el-form-item>
        <el-form-item label="设备类型">
          <el-select v-model="deviceForm.type" placeholder="请选择类型">
            <el-option label="灯" value="light" />
            <el-option label="开关" value="switch" />
            <el-option label="温控器" value="thermostat" />
            <el-option label="传感器" value="sensor" />
            <el-option label="摄像头" value="camera" />
            <el-option label="窗帘" value="curtain" />
          </el-select>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAddDevice = false">取消</el-button>
        <el-button type="primary" @click="handleAddDevice" :loading="addingDevice">添加</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, watch } from "vue";
import { useRoute } from "vue-router";
import { ElMessage } from "element-plus";
import { useDeviceStore } from "@/stores/device";
import { useRoomStore } from "@/stores/room";
import { deviceApi } from "@/api/devices";
import type { Device } from "@/api/devices";

const route = useRoute();
const deviceStore = useDeviceStore();
const roomStore = useRoomStore();
const roomId = computed(() => Number(route.params.id));
const roomName = computed(() => {
  const room = roomStore.rooms.find((r) => r.id === roomId.value);
  return room?.name || "房间详情";
});

const loading = ref(false);
const showAddDevice = ref(false);
const addingDevice = ref(false);
const deviceForm = ref({ name: "", type: "light" });

const devices = ref<Device[]>([]);

async function fetchDevices() {
  loading.value = true;
  try {
    const res = await deviceApi.list({ room_id: roomId.value });
    devices.value = res.data.data;
  } finally {
    loading.value = false;
  }
}

async function handleAddDevice() {
  addingDevice.value = true;
  try {
    await deviceApi.create({
      ...deviceForm.value,
      room_id: roomId.value,
    });
    ElMessage.success("设备已添加");
    showAddDevice.value = false;
    deviceForm.value = { name: "", type: "light" };
    await fetchDevices();
  } catch (e: unknown) {
    const err = e as { response?: { data?: { detail?: string } } };
    ElMessage.error(err?.response?.data?.detail || "添加失败");
  } finally {
    addingDevice.value = false;
  }
}

function deviceTypeLabel(type: string): string {
  const labels: Record<string, string> = {
    light: "灯", switch: "开关", thermostat: "温控器",
    sensor: "传感器", camera: "摄像头", curtain: "窗帘",
  };
  return labels[type] || type;
}

onMounted(async () => {
  if (roomStore.rooms.length === 0) await roomStore.fetchRooms();
  await fetchDevices();
});
</script>

<style scoped lang="scss">
.page-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 20px;
  h2 { font-size: 20px; flex: 1; }
}
.device-card {
  margin-bottom: 20px;
  cursor: pointer;
  transition: transform 0.2s;
  &:hover { transform: translateY(-2px); }
  .device-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 8px;
    .device-name { font-size: 15px; font-weight: 500; }
  }
  .device-type, .device-power { font-size: 13px; color: #909399; margin-top: 4px; }
}
</style>
