<template>
  <div class="login-wrap">
    <el-card class="login-card" shadow="always">
      <h2 style="text-align:center;color:#2e7d5b;margin-bottom:8px">健康科普平台</h2>
      <p style="text-align:center;color:#888;margin-bottom:24px">管理后台登录</p>
      <el-form :model="form" @keyup.enter="onLogin">
        <el-form-item><el-input v-model="form.username" placeholder="用户名" prefix-icon="User" size="large" /></el-form-item>
        <el-form-item><el-input v-model="form.password" type="password" placeholder="密码" prefix-icon="Lock" size="large" show-password /></el-form-item>
        <el-button type="primary" size="large" style="width:100%" :loading="loading" @click="onLogin">登录</el-button>
      </el-form>
      <p style="text-align:center;color:#aaa;font-size:12px;margin-top:16px">演示账号：admin / admin123</p>
    </el-card>
  </div>
</template>
<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import request from '../utils/request'
const router = useRouter()
const form = ref({ username: 'admin', password: 'admin123' })
const loading = ref(false)
async function onLogin() {
  loading.value = true
  try {
    const res = await request.post('/auth/login', form.value)
    localStorage.setItem('hh_token', res.data.token)
    localStorage.setItem('hh_user', res.data.username)
    ElMessage.success('登录成功')
    router.push('/')
  } finally { loading.value = false }
}
</script>
