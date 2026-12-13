import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
const proxy = {
  '/api': { target: 'http://localhost:3000', changeOrigin: true },
  // 封面与配音等静态资源由后端 /assets 提供，dev 与 preview 都需转发，
  // 否则 Vite 的 SPA fallback 会返回 index.html，导致 el-image/audio 加载失败。
  '/assets': { target: 'http://localhost:3000', changeOrigin: true }
}
export default defineConfig({
  plugins: [vue()],
  server: { port: 5173, proxy },
  preview: { proxy }
})
