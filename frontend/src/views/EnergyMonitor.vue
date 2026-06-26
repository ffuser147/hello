<template>
  <div class="energy-monitor">
    <div class="page-header">
      <h2>能耗监控</h2>
    </div>
    <el-card>
      <div ref="chartRef" style="height: 400px"></div>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from "vue";
import * as echarts from "echarts";

const chartRef = ref<HTMLElement>();

onMounted(() => {
  if (chartRef.value) {
    const chart = echarts.init(chartRef.value);
    chart.setOption({
      title: { text: "能耗趋势" },
      tooltip: { trigger: "axis" },
      xAxis: { type: "category", data: ["00:00", "04:00", "08:00", "12:00", "16:00", "20:00"] },
      yAxis: { type: "value", name: "kWh" },
      series: [
        {
          type: "line",
          data: [0.5, 0.3, 0.8, 1.2, 0.9, 1.5],
          smooth: true,
          areaStyle: { opacity: 0.3 },
        },
      ],
    });
  }
});
</script>

<style scoped lang="scss">
.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  h2 { font-size: 20px; }
}
</style>
