<template>
  <div class="page-card">
    <div class="page-title">问答管理（审核）</div>
    <el-table :data="rows" border stripe>
      <el-table-column prop="id" label="ID" width="70" />
      <el-table-column prop="nickname" label="昵称" width="120" />
      <el-table-column prop="question" label="问题" min-width="220" />
      <el-table-column prop="answer" label="回答" min-width="220" />
      <el-table-column prop="status" label="状态" width="100">
        <template #default="{row}"><el-tag :type="row.status===1?'success':'warning'">{{ row.status===1?'已发布':'待审核' }}</el-tag></template>
      </el-table-column>
      <el-table-column label="操作" width="140">
        <template #default="{row}"><el-button size="small" type="primary" @click="openDialog(row)">回复</el-button></template>
      </el-table-column>
    </el-table>
    <el-dialog v-model="dialog" title="回答并发布问答" width="500px">
      <p style="color:#666;margin-bottom:10px">{{ form.question }}</p>
      <el-input v-model="form.answer" type="textarea" :rows="4" placeholder="输入回答内容" />
      <template #footer><el-button @click="dialog=false">取消</el-button><el-button type="primary" @click="save">发布回答</el-button></template>
    </el-dialog>
  </div>
</template>
<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import request from '../utils/request'
const rows = ref([]), dialog = ref(false), form = ref({})
async function load() { rows.value = (await request.get('/admin/questions')).data }
function openDialog(row) { form.value = { ...row }; dialog.value = true }
async function save() {
  await request.put(`/questions/${form.value.id}`, { answer: form.value.answer, status: 1 })
  ElMessage.success('已发布'); dialog.value = false; load()
}
onMounted(load)
</script>
