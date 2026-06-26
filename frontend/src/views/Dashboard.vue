<template>
  <div class="dashboard">
    <el-row :gutter="20" class="stats-row">
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-body">
            <el-icon :size="40" color="#409EFF"><Cpu /></el-icon>
            <div class="stat-info">
              <div class="stat-value">{{ stats.totalDevices }}</div>
              <div class="stat-label">设备总数</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-body">
            <el-icon :size="40" color="#67C23A"><CircleCheckFilled /></el-icon>
            <div class="stat-info">
              <div class="stat-value">{{ stats.onlineDevices }}</div>
              <div class="stat-label">在线设备</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-body">
            <el-icon :size="40" color="#E6A23C"><MagicStick /></el-icon>
            <div class="stat-info">
              <div class="stat-value">{{ stats.sceneCount }}</div>
              <div class="stat-label">场景数量</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-body">
            <el-icon :size="40" color="#F56C6C"><Bell /></el-icon>
            <div class="stat-info">
              <div class="stat-value">{{ stats.unreadAlerts }}</div>
              <div class="stat-label">未读告警</div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px">
      <el-col :span="14">
        <el-card>
          <template #header>设备状态分布</template>
          <div ref="pieChartRef" style="height: 300px"></div>
        </el-card>
      </el-col>
      <el-col :span="10">
        <el-card>
          <template #header>快捷操作</template>
          <div class="quick-actions">
            <el-button type="primary" @click="$router.push('/rooms')">
              <el-icon><Grid /></el-icon>管理房间
            </el-button>
            <el-button type="success" @click="$router.push('/scenes')">
              <el-icon><MagicStick /></el-icon>管理场景
            </el-button>
            <el-button type="warning" @click="$router.push('/energy')">
              <el-icon><DataLine /></el-icon>查看能耗
            </el-button>
          </div>
          <div class="device-list" style="margin-top: 16px">
            <p style="color: #909399; margin-bottom: 12px">最近告警</p>
            <div v-if="alerts.length === 0" style="text-align: center; color: #c0c4cc; padding: 20px">
              暂无告警
            </div>
            <div v-for="alert in alerts.slice(0, 5)" :key="alert.id" class="alert-item">
              <el-tag :type="alert.level === 'error' ? 'danger' : alert.level === 'warning' ? 'warning' : 'info'" size="small">
                {{ alert.level }}
              </el-tag>
              <span class="alert-msg">{{ alert.message }}</span>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted, watch } from "vue";
import * as echarts from "echarts";
import { useDeviceStore } from "@/stores/device";

const deviceStore = useDeviceStore();
const pieChartRef = ref<HTMLElement>();

const stats = reactive({
  totalDevices: 0,
  onlineDevices: 0,
  sceneCount: 0,
  unreadAlerts: 0,
});

const alerts = ref<Array<{ id: number; level: string; message: string }>>([]);

onMounted(async () => {
  await deviceStore.fetchDevices();
  stats.totalDevices = deviceStore.devices.length;
  stats.onlineDevices = deviceStore.devices.filter((d) => d.status === "online").length;

  if (pieChartRef.value) {
    const chart = echarts.init(pieChartRef.value);
    const onlineCount = stats.onlineDevices;
    const offlineCount = stats.totalDevices - onlineCount;
    chart.setOption({
      tooltip: { trigger: "item" },
      legend: { bottom: "0%" },
      series: [
        {
          type: "pie",
          radius: ["40%", "70%"],
          label: { show: true },
          data: [
            { value: onlineCount, name: "在线", itemStyle: { color: "#67C23A" } },
            { value: offlineCount, name: "离线", itemStyle: { color: "#F56C6C" } },
          ],
        },
      ],
    });
  }
});
</script>

<style scoped lang="scss">
.dashboard {
  max-width: 1400px;
}
.stat-card {
  .stat-body {
    display: flex;
    align-items: center;
    gap: 16px;
    padding: 8px 0;
  }
  .stat-value {
    font-size: 28px;
    font-weight: 700;
    color: #303133;
  }
  .stat-label {
    font-size: 14px;
    color: #909399;
    margin-top: 4px;
  }
}
.quick-actions {
  display: flex;
  flex-direction: column;
  gap: 12px;
  .el-button {
    justify-content: flex-start;
  }
}
.alert-item {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 8px 0;
  border-bottom: 1px solid #ebeef5;
  .alert-msg {
    font-size: 13px;
    color: #606266;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
  }
}
</style>
