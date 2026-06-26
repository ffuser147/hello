<template>
  <div class="room-list">
    <div class="page-header">
      <h2>房间管理</h2>
      <el-button type="primary" @click="showCreateDialog = true">
        <el-icon><Plus /></el-icon>添加房间
      </el-button>
    </div>

    <el-row :gutter="20">
      <el-col v-for="room in roomStore.rooms" :key="room.id" :span="6">
        <el-card shadow="hover" class="room-card" @click="$router.push(`/rooms/${room.id}`)">
          <div class="room-icon">
            <el-icon :size="36"><HomeFilled /></el-icon>
          </div>
          <div class="room-name">{{ room.name }}</div>
          <div class="room-actions" @click.stop>
            <el-button size="small" text @click="editRoom(room)">编辑</el-button>
            <el-popconfirm title="确定删除该房间？" @confirm="handleDelete(room.id)">
              <template #reference>
                <el-button size="small" text type="danger">删除</el-button>
              </template>
            </el-popconfirm>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <!-- Create/Edit Dialog -->
    <el-dialog v-model="showCreateDialog" :title="editingRoom ? '编辑房间' : '添加房间'" width="420px">
      <el-form :model="form" label-width="80px" @submit.prevent="handleSave">
        <el-form-item label="房间名称">
          <el-input v-model="form.name" placeholder="请输入房间名称" />
        </el-form-item>
        <el-form-item label="排序">
          <el-input-number v-model="form.sort_order" :min="0" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showCreateDialog = false">取消</el-button>
        <el-button type="primary" @click="handleSave">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from "vue";
import { ElMessage } from "element-plus";
import { useRoomStore } from "@/stores/room";
import type { Room } from "@/api/rooms";

const roomStore = useRoomStore();
const showCreateDialog = ref(false);
const editingRoom = ref<Room | null>(null);

const form = reactive({
  name: "",
  sort_order: 0,
});

onMounted(() => {
  roomStore.fetchRooms();
});

function editRoom(room: Room) {
  editingRoom.value = room;
  form.name = room.name;
  form.sort_order = room.sort_order;
  showCreateDialog.value = true;
}

async function handleSave() {
  try {
    if (editingRoom.value) {
      await roomStore.updateRoom(editingRoom.value.id, { name: form.name, sort_order: form.sort_order });
      ElMessage.success("房间已更新");
    } else {
      await roomStore.createRoom({ name: form.name, sort_order: form.sort_order });
      ElMessage.success("房间已创建");
    }
    showCreateDialog.value = false;
    editingRoom.value = null;
    form.name = "";
    form.sort_order = 0;
  } catch (e: unknown) {
    const err = e as { response?: { data?: { detail?: string } } };
    ElMessage.error(err?.response?.data?.detail || "操作失败");
  }
}

async function handleDelete(id: number) {
  try {
    await roomStore.deleteRoom(id);
    ElMessage.success("房间已删除");
  } catch (e: unknown) {
    const err = e as { response?: { data?: { detail?: string } } };
    ElMessage.error(err?.response?.data?.detail || "删除失败");
  }
}
</script>

<style scoped lang="scss">
.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  h2 { font-size: 20px; }
}
.room-card {
  cursor: pointer;
  text-align: center;
  margin-bottom: 20px;
  transition: transform 0.2s;
  &:hover { transform: translateY(-4px); }
  .room-icon { padding: 16px 0 8px; color: #409EFF; }
  .room-name { font-size: 16px; font-weight: 500; margin-bottom: 12px; }
  .room-actions { border-top: 1px solid #ebeef5; padding-top: 8px; }
}
</style>
