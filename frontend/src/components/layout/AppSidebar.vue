<template>
  <div class="app-sidebar">
    <div class="sidebar-logo">
      <el-icon :size="28"><HomeFilled /></el-icon>
      <span v-if="!collapsed" class="logo-text">智能家居</span>
    </div>
    <el-menu
      :default-active="activeMenu"
      router
      :collapse="collapsed"
      background-color="#304156"
      text-color="#bfcbd9"
      active-text-color="#409EFF"
    >
      <el-menu-item index="/dashboard">
        <el-icon><Odometer /></el-icon>
        <span>仪表盘</span>
      </el-menu-item>
      <el-menu-item index="/rooms">
        <el-icon><Grid /></el-icon>
        <span>房间管理</span>
      </el-menu-item>
      <el-menu-item index="/scenes">
        <el-icon><MagicStick /></el-icon>
        <span>场景管理</span>
      </el-menu-item>
      <el-menu-item index="/energy">
        <el-icon><DataLine /></el-icon>
        <span>能耗监控</span>
      </el-menu-item>
      <el-menu-item index="/alerts">
        <el-icon><Bell /></el-icon>
        <span>告警中心</span>
      </el-menu-item>
      <el-menu-item v-if="authStore.user?.role === 'admin'" index="/users">
        <el-icon><UserFilled /></el-icon>
        <span>用户管理</span>
      </el-menu-item>
    </el-menu>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from "vue";
import { useRoute } from "vue-router";
import { useAuthStore } from "@/stores/auth";

const route = useRoute();
const authStore = useAuthStore();
const collapsed = ref(false);
const activeMenu = computed(() => {
  const path = route.path;
  if (path.startsWith("/rooms")) return "/rooms";
  if (path.startsWith("/scenes")) return "/scenes";
  if (path.startsWith("/devices")) return "/devices";
  if (path.startsWith("/energy")) return "/energy";
  if (path.startsWith("/alerts")) return "/alerts";
  if (path.startsWith("/users")) return "/users";
  return path;
});
</script>

<style scoped lang="scss">
.app-sidebar {
  width: 220px;
  background-color: #304156;
  display: flex;
  flex-direction: column;
}
.sidebar-logo {
  height: 64px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
  gap: 8px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}
.logo-text {
  font-size: 18px;
  font-weight: 600;
}
.el-menu {
  border-right: none;
  flex: 1;
}
</style>
