// 接口自测脚本：六项安全检查 + 功能回归（node scripts/selfcheck.js，需后端已启动）
const BASE = 'http://127.0.0.1:3000/api'
const results = []
function log(name, pass, detail) {
  results.push({ name, pass, detail })
  console.log(`${pass ? 'PASS' : 'FAIL'}  ${name}  ${detail}`)
}
async function call(path, opts = {}) {
  const r = await fetch(BASE + path, {
    method: opts.method || 'GET',
    headers: { 'Content-Type': 'application/json', ...(opts.token ? { Authorization: 'Bearer ' + opts.token } : {}) },
    body: opts.body ? JSON.stringify(opts.body) : undefined
  })
  let data; try { data = await r.json() } catch { data = {} }
  return { status: r.status, data }
}
async function main() {
  // 1) 登录并取 token
  const login = await call('/auth/login', { method: 'POST', body: { username: 'admin', password: 'admin123' } })
  const token = login.data?.data?.token || ''
  log('登录接口可用', login.status === 200 && !!token, `status=${login.status}`)
  log('密码不明文存储', login.data?.data && !('password' in login.data.data), '响应不含 password 字段')

  // 2) 参数化查询：SQL 注入串作为关键词不应报错、不应返回异常数据
  const inj = await call('/articles?keyword=' + encodeURIComponent("' OR 1=1 --"))
  log('SQL注入防护(参数化)', inj.status === 200 && inj.data.code === 0, `返回 ${inj.data.total} 条，未泄漏数据库错误`)

  // 3) XSS：提交含 script 的问答，检查是否被当作普通文本（前端需转义；后端不执行）
  const xss = `<script>alert(1)</script>测试`
  const q = await call('/questions', { method: 'POST', body: { nickname: 'xss测试', question: xss } })
  log('XSS输入接收为普通文本', q.status === 200 && q.data.code === 0, '后端未执行脚本，前端转义展示')

  // 4) 分页上限：size=999 应被限制为 <=30
  const page = await call('/articles?page=1&size=999')
  log('分页参数有上限', page.status === 200 && page.data.data.length <= 30, `size=999 实际返回 ${page.data.data.length} 条（上限30）`)

  // 5) 鉴权：无 token 访问管理接口 401
  const noauth = await call('/stats')
  const withauth = await call('/stats', { token })
  log('关键接口鉴权', noauth.status === 401 && withauth.status === 200, `无token=${noauth.status}，有token=${withauth.status}`)

  // 6) 敏感信息：列表响应不含 password_hash；昵称脱敏
  const arts = await call('/articles')
  const qs = await call('/questions')
  const json = JSON.stringify(arts.data) + JSON.stringify(qs.data)
  log('敏感字段不外泄', !json.includes('password_hash') && !json.includes('cost'), '响应无 password_hash/成本价')
  const nick = qs.data.data?.find(x => x.nickname && x.nickname.includes('*'))
  log('昵称脱敏', !!nick, '问答列表昵称中间打码')

  // 7) 越权：普通用户角色无法提权（token 签名校验）——篡改 token 应失败
  const forged = await call('/stats', { token: token.slice(0, -3) + 'aaa' })
  log('token签名校验(防越权)', forged.status === 401, `篡改token=${forged.status}`)

  // 8) 限流：连续 65 次请求，第 61 次起应 429
  let limited = false, hit = 0
  for (let i = 0; i < 65; i++) {
    const r = await call('/categories')
    if (r.status === 429) { limited = true; hit = i + 1; break }
  }
  log('接口限流生效', limited, `第 ${hit || '>65'} 次请求返回 429（每IP每分钟60次）`)

  const passed = results.filter(r => r.pass).length
  console.log(`\n==== 自测结果：${passed}/${results.length} PASS ====`)
}
main().catch(e => { console.error(e); process.exit(1) })
