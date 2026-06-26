<template>
  <div class="app-header">
    <div class="header-left">
      <el-breadcrumb separator="/">
        <el-breadcrumb-item :to="{ path: '/dashboard' }">首页</el-breadcrumb-item>
        <el-breadcrumb-item v-if="currentPage">{{ currentPage }}</el-breadcrumb-item>
      </el-breadcrumb>
    </div>
    <div class="header-right">
      <el-dropdown trigger="click" @command="handleCommand">
        <span class="user-info">
          <el-avatar :size="32" icon="UserFilled" />
          <span class="username">{{ authStore.user?.username || '用户' }}</span>
          <el-icon><ArrowDown /></el-icon>
        </span>
        <template #dropdown>
          <el-dropdown-menu>
            <el-dropdown-item command="profile">
              <el-icon><User /></el-icon>个人中心
            </el-dropdown-item>
            <el-dropdown-item command="logout" divided>
              <el-icon><SwitchButton /></el-icon>退出登录
            </el-dropdown-item>
          </el-dropdown-menu>
        </template>
      </el-dropdown>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from "vue";
import { useRoute } from "vue-router";
import { useAuthStore } from "@/stores/auth";

const route = useRoute();
const authStore = useAuthStore();

const pageTitles: Record<string, string> = {
  dashboard: "仪表盘",
  rooms: "房间管理",
  RoomList: "房间管理",
  RoomDetail: "房间详情",
  DeviceControl: "设备控制",
  SceneList: "场景管理",
  SceneEditor: "场景编辑",
  EnergyMonitor: "能耗监控",
  AlertCenter: "告警中心",
  UserProfile: "个人中心",
  UserManagement: "用户管理",
};

const currentPage = computed(() => {
  return pageTitles[route.name as string] || "";
});

function handleCommand(command: string) {
  if (command === "logout") {
    authStore.logout();
  } else if (command === "profile") {
    window.location.hash = "#/profile";
  }
}
</script>

<style scoped lang="scss">
.app-header {
  height: 64px;
  background: #fff;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 24px;
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.08);
  z-index: 10;
}
.header-right {
  .user-info {
    display: flex;
    align-items: center;
    gap: 8px;
    cursor: pointer;
    .username {
      font-size: 14px;
      color: #303133;
    }
  }
}
</style>
