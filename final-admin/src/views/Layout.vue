<template>
  <el-container class="layout-container">
    <el-aside width="210px" style="background:#1f2937">
      <div style="height:60px;display:flex;align-items:center;justify-content:center;color:#fff;font-size:17px;font-weight:700;border-bottom:1px solid #374151">
        <span style="color:#4ade80">✚</span> 健康科普平台
      </div>
      <el-menu :default-active="route.path" router background-color="#1f2937" text-color="#d1d5db" active-text-color="#4ade80" style="border:none">
        <el-menu-item index="/dashboard"><el-icon><DataBoard /></el-icon>数据看板</el-menu-item>
        <el-menu-item index="/articles"><el-icon><Document /></el-icon>文章管理</el-menu-item>
        <el-menu-item index="/categories"><el-icon><Files /></el-icon>分类管理</el-menu-item>
        <el-menu-item index="/questions"><el-icon><ChatDotRound /></el-icon>问答管理</el-menu-item>
        <el-menu-item index="/assets"><el-icon><Picture /></el-icon>素材管理</el-menu-item>
      </el-menu>
    </el-aside>
    <el-container>
      <el-header class="layout-header">
        <div class="layout-logo">{{ route.meta.title || '管理后台' }}</div>
        <div>
          <el-tag size="small" type="success">AI 辅助生成</el-tag>
          <span style="margin-left:12px;color:#666">管理员：{{ user }}</span>
          <el-button size="small" text @click="logout" style="margin-left:12px">退出</el-button>
        </div>
      </el-header>
      <el-main class="layout-main"><router-view /></el-main>
    </el-container>
  </el-container>
</template>
<script setup>
import { useRoute, useRouter } from 'vue-router'
import { DataBoard, Document, Files, ChatDotRound, Picture } from '@element-plus/icons-vue'
const route = useRoute(); const router = useRouter()
const user = localStorage.getItem('hh_user') || 'admin'
function logout() { localStorage.clear(); router.push('/login') }
</script>
