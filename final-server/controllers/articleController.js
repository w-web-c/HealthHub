// 文章控制器：列表/详情（公开）+ 增删改（鉴权）
const { db } = require('../db')
const { ok, fail, safeError, pagination } = require('../utils/response')

// GET /api/articles —— 分页、关键词、分类筛选（全参数化查询）
function list(req, res) {
  try {
    const { keyword = '', category = '' } = req.query
    const where = ['status = 1']
    const params = []
    if (keyword) {
      where.push('(title LIKE ? OR summary LIKE ?)')
      params.push(`%${keyword}%`, `%${keyword}%`)
    }
    if (category) { where.push('category_id = ?'); params.push(category) }
    const sql = 'WHERE ' + where.join(' AND ')
    const { page, size, offset } = pagination(req.query)
    const total = db.prepare(`SELECT COUNT(*) AS c FROM articles ${sql}`).get(...params).c
    const rows = db.prepare(`SELECT id, title, summary, cover, category_id, audio_url, views, created_at
      FROM articles ${sql} ORDER BY id DESC LIMIT ? OFFSET ?`).all(...params, size, offset)
    return res.json(ok(rows, total))
  } catch (err) { return safeError(res, err) }
}

// GET /api/articles/:id —— 详情，阅读量 +1
function detail(req, res) {
  try {
    const row = db.prepare('SELECT * FROM articles WHERE id = ? AND status = 1').get(req.params.id)
    if (!row) return res.status(404).json(fail(404, '文章不存在'))
    db.prepare('UPDATE articles SET views = views + 1 WHERE id = ?').run(req.params.id)
    return res.json(ok(row))
  } catch (err) { return safeError(res, err) }
}

// POST /api/articles
function create(req, res) {
  try {
    const { title, summary = '', content = '', cover = '', category_id, audio_url = '' } = req.body || {}
    if (!title || !category_id) return res.status(400).json(fail(400, '标题和分类必填'))
    const info = db.prepare(`INSERT INTO articles (title, summary, content, cover, category_id, audio_url)
      VALUES (?, ?, ?, ?, ?, ?)`).run(title, summary, content, cover, category_id, audio_url)
    return res.json(ok({ id: info.lastInsertRowid }, 1, '创建成功'))
  } catch (err) { return safeError(res, err) }
}

// PUT /api/articles/:id —— 动态拼字段，值仍走参数化
function update(req, res) {
  try {
    const allowed = ['title', 'summary', 'content', 'cover', 'category_id', 'audio_url', 'status']
    const sets = []
    const params = []
    for (const k of allowed) {
      if (Object.prototype.hasOwnProperty.call(req.body || {}, k)) { sets.push(`${k} = ?`); params.push(req.body[k]) }
    }
    if (!sets.length) return res.status(400).json(fail(400, '没有可更新的字段'))
    params.push(req.params.id)
    const info = db.prepare(`UPDATE articles SET ${sets.join(', ')} WHERE id = ?`).run(...params)
    if (!info.changes) return res.status(404).json(fail(404, '文章不存在'))
    return res.json(ok({ id: Number(req.params.id) }, 1, '更新成功'))
  } catch (err) { return safeError(res, err) }
}

// DELETE /api/articles/:id
function remove(req, res) {
  try {
    const info = db.prepare('DELETE FROM articles WHERE id = ?').run(req.params.id)
    if (!info.changes) return res.status(404).json(fail(404, '文章不存在'))
    return res.json(ok(null, 1, '删除成功'))
  } catch (err) { return safeError(res, err) }
}

module.exports = { list, detail, create, update, remove }
