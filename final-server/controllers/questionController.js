// 健康问答控制器：提交（公开）/列表（仅已审核）/审核回复、删除（鉴权）
const { db } = require('../db')
const { ok, fail, safeError, pagination } = require('../utils/response')

function list(req, res) {
  try {
    const { page, size, offset } = pagination(req.query)
    const total = db.prepare('SELECT COUNT(*) AS c FROM questions WHERE status = 1').get().c
    const rows = db.prepare(`SELECT id, nickname, question, answer, created_at
      FROM questions WHERE status = 1 ORDER BY id DESC LIMIT ? OFFSET ?`).all(size, offset)
    // 昵称脱敏：保留首尾，中间打码
    const data = rows.map(r => ({ ...r, nickname: maskNick(r.nickname) }))
    return res.json(ok(data, total))
  } catch (err) { return safeError(res, err) }
}
function maskNick(n) {
  if (!n || n.length <= 2) return n
  return n[0] + '*'.repeat(Math.max(1, n.length - 2)) + n[n.length - 1]
}
function submit(req, res) {
  try {
    const { nickname = '匿名用户', question } = req.body || {}
    if (!question || question.length > 500) return res.status(400).json(fail(400, '问题不能为空且不超过500字'))
    db.prepare('INSERT INTO questions (nickname, question) VALUES (?, ?)').run(nickname, question)
    return res.json(ok(null, 1, '提交成功，待管理员审核'))
  } catch (err) { return safeError(res, err) }
}
function answer(req, res) {
  try {
    const { answer, status = 1 } = req.body || {}
    if (!answer) return res.status(400).json(fail(400, '回答不能为空'))
    const info = db.prepare('UPDATE questions SET answer = ?, status = ? WHERE id = ?').run(answer, status, req.params.id)
    if (!info.changes) return res.status(404).json(fail(404, '问答不存在'))
    return res.json(ok({ id: Number(req.params.id) }, 1, '审核成功'))
  } catch (err) { return safeError(res, err) }
}
function remove(req, res) {
  try {
    const info = db.prepare('DELETE FROM questions WHERE id = ?').run(req.params.id)
    if (!info.changes) return res.status(404).json(fail(404, '问答不存在'))
    return res.json(ok(null, 1, '删除成功'))
  } catch (err) { return safeError(res, err) }
}
// 管理端：列出全部（含未审核）
function listAll(req, res) {
  try {
    const rows = db.prepare('SELECT * FROM questions ORDER BY id DESC').all()
    return res.json(ok(rows, rows.length))
  } catch (err) { return safeError(res, err) }
}
module.exports = { list, listAll, submit, answer, remove }
