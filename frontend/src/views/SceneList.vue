<template>
  <div class="scene-list">
    <div class="page-header">
      <h2>场景管理</h2>
      <el-button type="primary" @click="$router.push('/scenes/new')">
        <el-icon><Plus /></el-icon>创建场景
      </el-button>
    </div>
    <el-empty description="暂无场景，点击上方按钮创建" />
  </div>
</template>

<script setup lang="ts">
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
