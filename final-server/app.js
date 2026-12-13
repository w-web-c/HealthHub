// 健康科普平台后端入口：Express 4 分层（routes/controllers/db/middleware/utils）
const express = require('express')
const cors = require('cors')
const path = require('path')
const api = require('./routes/api')

const app = express()
// CORS 白名单：PC 管理端 5173/8080、移动端 H5 8081
app.use(cors({
  origin: ['http://localhost:5173', 'http://localhost:8080', 'http://localhost:8081',
           'http://127.0.0.1:5173', 'http://127.0.0.1:8080', 'http://127.0.0.1:8081'],
  credentials: true
}))
app.use(express.json({ limit: '1mb' }))

// 静态素材（图片/音频/视频），供两端访问
app.use('/assets', express.static(path.join(__dirname, '..', 'assets')))

app.get('/', (req, res) => res.json({ code: 0, message: 'HealthHub server is running' }))
app.use('/api', api)

// 404 兜底（不暴露堆栈）
app.use((req, res) => res.status(404).json({ code: 404, message: '接口不存在', data: null, total: 0 }))

const PORT = process.env.PORT || 3000
app.listen(PORT, () => console.log(`HealthHub 后端启动：http://127.0.0.1:${PORT}`))
