// 鉴权中间件：基于 HMAC 签名的简易 token（零额外依赖）
// 生产环境建议改用 jsonwebtoken；此处用 Node 内置 crypto 实现等价的签名校验
const crypto = require('crypto')
const SECRET = process.env.JWT_SECRET || 'healthhub-dev-secret-2026'

function sign(payload, maxAge = 2 * 3600) {
  const body = Buffer.from(JSON.stringify({ ...payload, exp: Date.now() + maxAge * 1000 })).toString('base64url')
  const sig = crypto.createHmac('sha256', SECRET).update(body).digest('base64url')
  return `${body}.${sig}`
}
function verify(token) {
  if (!token || !token.includes('.')) return null
  const [body, sig] = token.split('.')
  const expect = crypto.createHmac('sha256', SECRET).update(body).digest('base64url')
  if (sig !== expect) return null
  try {
    const payload = JSON.parse(Buffer.from(body, 'base64url').toString())
    if (payload.exp < Date.now()) return null
    return payload
  } catch { return null }
}

// 中间件：要求 Bearer token
function requireAuth(req, res, next) {
  const header = req.headers.authorization || ''
  const token = header.startsWith('Bearer ') ? header.slice(7) : ''
  const payload = verify(token)
  if (!payload) {
    return res.status(401).json({ code: 401, message: '未登录或 token 已失效', data: null, total: 0 })
  }
  req.admin = payload
  next()
}

module.exports = { sign, verify, requireAuth }
