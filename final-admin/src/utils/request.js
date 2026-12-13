// axios 封装：统一 baseURL、token 注入、错误提示
import axios from 'axios'
import { ElMessage } from 'element-plus'

const request = axios.create({ baseURL: '/api', timeout: 10000 })

request.interceptors.request.use(cfg => {
  const token = localStorage.getItem('hh_token')
  if (token) cfg.headers.Authorization = `Bearer ${token}`
  return cfg
})

request.interceptors.response.use(
  res => {
    const data = res.data
    if (data && data.code === 0) return data
    ElMessage.error(data?.message || '请求失败')
    return Promise.reject(data)
  },
  err => {
    if (err.response?.status === 401) {
      localStorage.removeItem('hh_token')
      ElMessage.error('登录已过期，请重新登录')
    } else {
      ElMessage.error(err.response?.data?.message || '网络错误')
    }
    return Promise.reject(err)
  }
)

export default request
