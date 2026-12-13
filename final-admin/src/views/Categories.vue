<template>
  <div class="page-card">
    <div class="page-title">分类管理</div>
    <el-button type="success" style="margin-bottom:14px" @click="openDialog()">+ 新增分类</el-button>
    <el-table :data="rows" border stripe>
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="name" label="分类名" min-width="160" />
      <el-table-column prop="sort" label="排序" width="100" />
      <el-table-column prop="article_count" label="文章数" width="100" />
      <el-table-column label="操作" width="160">
        <template #default="{row}">
          <el-button size="small" @click="openDialog(row)">编辑</el-button>
          <el-button size="small" type="danger" @click="remove(row)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>
    <el-dialog v-model="dialog" :title="form.id?'编辑分类':'新增分类'" width="420px">
      <el-form :model="form" label-width="80px">
        <el-form-item label="分类名"><el-input v-model="form.name" /></el-form-item>
        <el-form-item label="排序"><el-input-number v-model="form.sort" :min="0" /></el-form-item>
      </el-form>
      <template #footer><el-button @click="dialog=false">取消</el-button><el-button type="primary" @click="save">保存</el-button></template>
    </el-dialog>
  </div>
</template>
<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import request from '../utils/request'
const rows = ref([]), dialog = ref(false), form = ref({})
async function load() { rows.value = (await request.get('/categories')).data }
function openDialog(row) { form.value = row ? { ...row } : { name: '', sort: 0 }; dialog.value = true }
async function save() {
  if (form.value.id) await request.put(`/categories/${form.value.id}`, form.value)
  else await request.post('/categories', form.value)
  ElMessage.success('保存成功'); dialog.value = false; load()
}
async function remove(row) {
  await ElMessageBox.confirm(`确定删除「${row.name}」？`, '提示', { type: 'warning' })
  try { await request.delete(`/categories/${row.id}`); ElMessage.success('已删除'); load() } catch (e) { /* 后端会提示有关联文章 */ }
}
onMounted(load)
</script>
