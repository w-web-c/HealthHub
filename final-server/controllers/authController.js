// 认证控制器
const { db, verifyPassword } = require('../db')
const { sign } = require('../middleware/auth')
const { ok, fail } = require('../utils/response')

function login(req, res) {
  const { username, password } = req.body || {}
  if (!username || !password) return res.status(400).json(fail(400, '用户名和密码不能为空'))
  // 参数化查询
  const user = db.prepare('SELECT * FROM users WHERE username = ?').get(username)
  if (!user || !verifyPassword(password, user.password_hash)) {
    return res.status(401).json(fail(401, '用户名或密码错误'))
  }
  // 不返回 password_hash
  const token = sign({ id: user.id, username: user.username, role: user.role })
  return res.json(ok({ token, username: user.username, role: user.role }))
}

function me(req, res) {
  return res.json(ok({ id: req.admin.id, username: req.admin.username, role: req.admin.role }))
}

module.exports = { login, me }
