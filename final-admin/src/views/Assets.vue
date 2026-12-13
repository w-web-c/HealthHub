<template>
  <div class="page-card">
    <div class="page-title">AIGC 素材管理 <span class="ai-badge">AI 生成</span></div>
    <el-alert type="warning" :closable="false" title="以下素材均由 AIGC 工具生成，已在页面端添加可见的“AI 生成”标识；来源与授权凭证见《素材来源与授权清单》。" style="margin-bottom:16px" />
    <h3 style="margin:12px 0">文章封面</h3>
    <el-row :gutter="12">
      <el-col :span="6" v-for="c in covers" :key="c">
        <el-card shadow="hover"><img :src="'/assets/images/'+c" style="width:100%;height:110px;object-fit:cover" /><div style="font-size:12px;margin-top:6px">{{ c }} <span class="ai-badge">AI</span></div></el-card>
      </el-col>
    </el-row>
    <h3 style="margin:20px 0 12px">AI 配音素材</h3>
    <el-table :data="audios" border stripe>
      <el-table-column prop="name" label="名称" min-width="200" />
      <el-table-column label="试听">
        <template #default="{row}"><audio :src="row.url" controls style="height:34px" /></template>
      </el-table-column>
      <el-table-column prop="ai_generated" label="AI生成" width="100">
        <template #default="{row}"><el-tag type="warning">{{ row.ai_generated?'是':'否' }}</el-tag></template>
      </el-table-column>
    </el-table>
  </div>
</template>
<script setup>
import { ref, onMounted } from 'vue'
import request from '../utils/request'
const covers = ['cover_01.webp','cover_02.webp','cover_03.webp','cover_04.webp']
const audios = ref([])
onMounted(async () => { audios.value = (await request.get('/assets/audio')).data })
</script>
