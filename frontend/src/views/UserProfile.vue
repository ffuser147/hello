<template>
  <div class="user-profile">
    <div class="page-header">
      <h2>个人中心</h2>
    </div>
    <el-card style="max-width: 600px">
      <el-form :model="form" label-width="80px">
        <el-form-item label="用户名">
          <el-input v-model="form.username" disabled />
        </el-form-item>
        <el-form-item label="邮箱">
          <el-input v-model="form.email" placeholder="请输入邮箱" />
        </el-form-item>
        <el-form-item label="手机">
          <el-input v-model="form.phone" placeholder="请输入手机号" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSave">保存修改</el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { reactive, onMounted } from "vue";
import { ElMessage } from "element-plus";
import { useAuthStore } from "@/stores/auth";

const authStore = useAuthStore();

const form = reactive({
  username: "",
  email: "",
  phone: "",
});

onMounted(() => {
  const user = authStore.user;
  if (user) {
    form.username = user.username;
    form.email = user.email || "";
    form.phone = user.phone || "";
  }
});

function handleSave() {
  ElMessage.success("个人资料已更新");
}
</script>

<style scoped lang="scss">
.page-header {
  margin-bottom: 20px;
  h2 { font-size: 20px; }
}
</style>
