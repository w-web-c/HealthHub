// 移动端 H5 预览服务：把编译后的 H5 产物 + 后端 API 一起提供，端口 8081
// 用法：node preview-server.js  （需先启动后端 node final-server/app.js）
const http = require('http')
const fs = require('fs')
const path = require('path')

const PORT = 8081
const ROOT = __dirname
const MIME = { '.html':'text/html; charset=utf-8', '.js':'application/javascript', '.css':'text/css',
  '.json':'application/json', '.png':'image/png', '.jpg':'image/jpeg', '.webp':'image/webp',
  '.mp3':'audio/mpeg', '.mp4':'video/mp4', '.svg':'image/svg+xml' }

const server = http.createServer((req, res) => {
  const urlPath = decodeURIComponent(req.url.split('?')[0])
  // API 代理到本地后端 3000
  if (urlPath.startsWith('/api/')) {
    const proxy = http.request({ hostname: '127.0.0.1', port: 3000, path: req.url, method: req.method,
      headers: req.headers }, pr => {
      res.writeHead(pr.statusCode, { ...pr.headers, 'Access-Control-Allow-Origin': '*' })
      pr.pipe(res)
    })
    proxy.on('error', () => { res.writeHead(502); res.end('backend error') })
    req.pipe(proxy)
    return
  }
  // 静态文件：优先 dist，其次根目录/../assets
  let file = path.join(ROOT, 'dist', 'build', 'h5', urlPath === '/' ? 'index.html' : urlPath)
  if (!fs.existsSync(file)) file = path.join(ROOT, '..', 'assets', urlPath.replace(/^\//, ''))
  if (!fs.existsSync(file) || !fs.statSync(file).isFile()) { res.writeHead(404); res.end('Not found'); return }
  const ext = path.extname(file).toLowerCase()
  res.writeHead(200, { 'Content-Type': MIME[ext] || 'application/octet-stream' })
  fs.createReadStream(file).pipe(res)
})

server.listen(PORT, () => {
  console.log('='.repeat(56))
  console.log('  健康科普平台 · 移动端 H5 预览已启动')
  console.log('  >>> 请在浏览器打开：http://127.0.0.1:8081/ <<<')
  console.log('  （后端需先启动：node final-server/app.js）')
  console.log('  按 Ctrl+C 停止')
  console.log('='.repeat(56))
})
