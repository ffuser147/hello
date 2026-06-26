<template>
  <div class="alert-center">
    <div class="page-header">
      <h2>告警中心</h2>
    </div>
    <el-card>
      <el-empty description="暂无告警记录" />
    </el-card>
  </div>
</template>

<script setup lang="ts">
</script>

<style scoped lang="scss">
.page-header {
  margin-bottom: 20px;
  h2 { font-size: 20px; }
}
</style>
