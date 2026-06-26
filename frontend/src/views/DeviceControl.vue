<template>
  <div class="device-control">
    <div class="page-header">
      <el-button text @click="$router.back()">
        <el-icon><ArrowLeft /></el-icon>返回
      </el-button>
      <h2 v-if="device">{{ device.name }}</h2>
    </div>

    <el-card v-if="device" class="control-card">
      <div class="device-info">
        <el-tag :type="device.status === 'online' ? 'success' : 'info'">
          {{ device.status === 'online' ? '在线' : '离线' }}
        </el-tag>
        <el-tag :type="device.power === 'on' ? 'success' : ''" style="margin-left: 8px">
          {{ device.power === 'on' ? '已开启' : '已关闭' }}
        </el-tag>
      </div>

      <!-- Power Controls -->
      <div class="power-controls" style="margin: 24px 0">
        <el-button type="success" size="large" :disabled="device.power === 'on'" @click="handleControl('turn_on')">
          开启
        </el-button>
        <el-button type="danger" size="large" :disabled="device.power === 'off'" @click="handleControl('turn_off')" style="margin-left: 12px">
          关闭
        </el-button>
      </div>

      <!-- Light Control -->
      <div v-if="device.type === 'light'" class="light-control">
        <p>亮度: {{ device.attributes?.brightness || 0 }}%</p>
        <el-slider v-model="brightness" :min="0" :max="100" show-input @change="handleControl('set_brightness', { value: brightness })" />
      </div>

      <!-- Thermostat Control -->
      <div v-if="device.type === 'thermostat'" class="thermo-control">
        <p>温度: {{ device.attributes?.temperature || 26 }}°C</p>
        <el-slider v-model="temperature" :min="16" :max="32" show-input @change="handleControl('set_temperature', { value: temperature })" />
        <p style="margin-top: 16px">模式</p>
        <el-radio-group v-model="mode" @change="handleControl('set_mode', { value: mode })">
          <el-radio-button value="cool">制冷</el-radio-button>
          <el-radio-button value="heat">制热</el-radio-button>
          <el-radio-button value="fan">送风</el-radio-button>
        </el-radio-group>
      </div>

      <!-- Curtain Control -->
      <div v-if="device.type === 'curtain'" class="curtain-control">
        <p>位置: {{ device.attributes?.position || 0 }}%</p>
        <el-slider v-model="position" :min="0" :max="100" show-input @change="handleControl('set_position', { value: position })" />
      </div>

      <!-- Sensor Display -->
      <div v-if="device.type === 'sensor' && device.attributes" class="sensor-display">
        <el-descriptions :column="2" border>
          <el-descriptions-item v-if="device.attributes.temperature !== undefined" label="温度">
            {{ device.attributes.temperature }}°C
          </el-descriptions-item>
          <el-descriptions-item v-if="device.attributes.humidity !== undefined" label="湿度">
            {{ device.attributes.humidity }}%
          </el-descriptions-item>
          <el-descriptions-item v-if="device.attributes.motion !== undefined" label="人体感应">
            {{ device.attributes.motion ? '检测到' : '未检测到' }}
          </el-descriptions-item>
        </el-descriptions>
      </div>

      <!-- Camera -->
      <div v-if="device.type === 'camera'" class="camera-placeholder">
        <el-empty description="摄像头预览 - 请接入视频流" />
      </div>

      <!-- Switch -->
      <div v-if="device.type === 'switch'" class="switch-info">
        <el-descriptions :column="1" border>
          <el-descriptions-item label="开关状态">
            {{ device.power === 'on' ? '已开启' : '已关闭' }}
          </el-descriptions-item>
        </el-descriptions>
      </div>
    </el-card>

    <el-card v-else-if="!loading">
      <el-empty description="设备未找到" />
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from "vue";
import { useRoute } from "vue-router";
import { ElMessage } from "element-plus";
import { deviceApi } from "@/api/devices";
import type { Device } from "@/api/devices";

const route = useRoute();
const device = ref<Device | null>(null);
const loading = ref(true);

const brightness = ref(80);
const temperature = ref(26);
const mode = ref("cool");
const position = ref(0);

async function handleControl(action: string, params?: Record<string, unknown>) {
  if (!device.value) return;
  try {
    const res = await deviceApi.control(device.value.id, action, params || {});
    device.value = res.data.data;
    ElMessage.success("控制成功");
  } catch (e: unknown) {
    const err = e as { response?: { data?: { detail?: string } } };
    ElMessage.error(err?.response?.data?.detail || "控制失败");
  }
}

onMounted(async () => {
  try {
    const id = Number(route.params.id);
    const res = await deviceApi.get(id);
    device.value = res.data.data;
    if (device.value?.attributes) {
      brightness.value = (device.value.attributes as Record<string, number>).brightness || 80;
      temperature.value = (device.value.attributes as Record<string, number>).temperature || 26;
      mode.value = (device.value.attributes as Record<string, string>).mode || "cool";
      position.value = (device.value.attributes as Record<string, number>).position || 0;
    }
  } catch {
    // device not found
  } finally {
    loading.value = false;
  }
});
</script>

<style scoped lang="scss">
.page-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 20px;
  h2 { font-size: 20px; }
}
.control-card {
  max-width: 600px;
}
.device-info { margin-bottom: 16px; }
.light-control, .thermo-control, .curtain-control {
  max-width: 400px;
  margin-top: 16px;
  p { margin-bottom: 8px; }
}
.sensor-display, .switch-info, .camera-placeholder {
  margin-top: 16px;
}
</style>
