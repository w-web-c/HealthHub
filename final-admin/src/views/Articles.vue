<template>
  <div class="page-card">
    <div class="page-title">文章管理</div>
    <el-form :inline="true" :model="query">
      <el-form-item><el-input v-model="query.keyword" placeholder="搜索标题/摘要" clearable style="width:220px" /></el-form-item>
      <el-form-item><el-select v-model="query.category" placeholder="全部分类" clearable style="width:160px">
        <el-option v-for="c in categories" :key="c.id" :label="c.name" :value="c.id" /></el-select></el-form-item>
      <el-form-item><el-button type="primary" @click="load">查询</el-button></el-form-item>
      <el-form-item><el-button type="success" @click="openDialog()">+ 新增文章</el-button></el-form-item>
    </el-form>
    <el-table :data="rows" v-loading="loading" border stripe>
      <el-table-column prop="id" label="ID" width="70" />
      <el-table-column prop="title" label="标题" min-width="200" />
      <el-table-column prop="cover" label="封面" width="90">
        <template #default="{row}"><el-image v-if="row.cover" :src="row.cover" style="width:50px;height:34px" fit="cover" /></template>
      </el-table-column>
      <el-table-column label="AI配音" width="90">
        <template #default="{row}"><el-tag v-if="row.audio_url" size="small" type="warning">AI 生成</el-tag><span v-else>—</span></template>
      </el-table-column>
      <el-table-column prop="views" label="阅读" width="80" />
      <el-table-column label="操作" width="160">
        <template #default="{row}">
          <el-button size="small" @click="openDialog(row)">编辑</el-button>
          <el-button size="small" type="danger" @click="remove(row)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>
    <el-pagination style="margin-top:16px;justify-content:flex-end" layout="total,prev,pager,next" :total="total" v-model:current-page="query.page" :page-size="query.size" @current-change="load" />

    <el-dialog v-model="dialog" :title="form.id?'编辑文章':'新增文章'" width="560px">
      <el-form :model="form" label-width="90px">
        <el-form-item label="标题"><el-input v-model="form.title" /></el-form-item>
        <el-form-item label="摘要"><el-input v-model="form.summary" /></el-form-item>
        <el-form-item label="分类"><el-select v-model="form.category_id" style="width:100%"><el-option v-for="c in categories" :key="c.id" :label="c.name" :value="c.id" /></el-select></el-form-item>
        <el-form-item label="封面路径"><el-input v-model="form.cover" placeholder="/assets/images/cover_01.webp" /></el-form-item>
        <el-form-item label="配音路径"><el-input v-model="form.audio_url" placeholder="/assets/audio/xxx.mp3（可空）" /></el-form-item>
        <el-form-item label="正文"><el-input v-model="form.content" type="textarea" :rows="5" /></el-form-item>
      </el-form>
      <template #footer><el-button @click="dialog=false">取消</el-button><el-button type="primary" @click="save">保存</el-button></template>
    </el-dialog>
  </div>
</template>
<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import request from '../utils/request'
const rows = ref([]), categories = ref([]), total = ref(0), loading = ref(false)
const query = ref({ keyword: '', category: '', page: 1, size: 10 })
const dialog = ref(false)
const form = ref({})
async function load() {
  loading.value = true
  try {
    const res = await request.get('/articles', { params: query.value })
    rows.value = res.data; total.value = res.total
  } finally { loading.value = false }
}
async function loadCats() { categories.value = (await request.get('/categories')).data }
function openDialog(row) { form.value = row ? { ...row } : { title: '', summary: '', content: '', cover: '', audio_url: '', category_id: categories.value[0]?.id || 1 }; dialog.value = true }
async function save() {
  if (form.value.id) await request.put(`/articles/${form.value.id}`, form.value)
  else await request.post('/articles', form.value)
  ElMessage.success('保存成功'); dialog.value = false; load()
}
async function remove(row) {
  await ElMessageBox.confirm(`确定删除「${row.title}」？`, '提示', { type: 'warning' })
  await request.delete(`/articles/${row.id}`); ElMessage.success('已删除'); load()
}
onMounted(() => { load(); loadCats() })
</script>
