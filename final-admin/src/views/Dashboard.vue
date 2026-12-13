<template>
  <div>
    <div class="page-title">数据看板</div>
    <el-row :gutter="16">
      <el-col :span="6" v-for="s in stats" :key="s.label">
        <div class="stat-card"><div class="stat-num">{{ s.value }}</div><div class="stat-label">{{ s.label }}</div></div>
      </el-col>
    </el-row>
    <div class="page-card" style="margin-top:18px">
      <div class="page-title">平台说明</div>
      <p style="color:#555;line-height:1.9">健康科普平台（HealthHub）通过 AIGC 工具生成图文与音视频素材，经 PC 管理端统一维护后分发至移动端。所有 AI 生成素材均带可见"AI 生成"标识，科普内容仅供参考，不构成医疗建议。</p>
      <el-alert type="info" :closable="false" style="margin-top:12px" title="技术栈：Vue 3 + Element Plus · Express 4 · SQLite（生产可切 MySQL）" />
    </div>
  </div>
</template>
<script setup>
import { ref, onMounted } from 'vue'
import request from '../utils/request'
const stats = ref([])
onMounted(async () => {
  const res = await request.get('/stats')
  stats.value = [
    { label: '文章总数', value: res.data.articles },
    { label: '问答总数', value: res.data.questions },
    { label: '分类数', value: res.data.categories },
    { label: '待审核问答', value: res.data.pending },
    { label: '累计阅读', value: res.data.totalViews }
  ]
})
</script>
