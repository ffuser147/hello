<template>
  <div class="scene-editor">
    <div class="page-header">
      <el-button text @click="$router.back()"><el-icon><ArrowLeft /></el-icon>返回</el-button>
      <h2>{{ isEdit ? '编辑场景' : '创建场景' }}</h2>
      <el-button type="primary" @click="handleSave">保存</el-button>
    </div>
    <el-card>
      <el-form :model="form" label-width="100px">
        <el-form-item label="场景名称">
          <el-input v-model="form.name" placeholder="请输入场景名称" />
        </el-form-item>
        <el-form-item label="自动执行">
          <el-switch v-model="form.is_auto" />
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, computed } from "vue";
import { useRoute } from "vue-router";
import { ElMessage } from "element-plus";

const route = useRoute();
const isEdit = computed(() => !!route.params.id);

const form = reactive({
  name: "",
  is_auto: false,
});

function handleSave() {
  ElMessage.success(isEdit.value ? "场景已更新" : "场景已创建");
}
</script>

<style scoped lang="scss">
.page-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 20px;
  h2 { font-size: 20px; flex: 1; }
}
</style>
