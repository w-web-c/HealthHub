// 分类控制器
const { db } = require('../db')
const { ok, fail, safeError } = require('../utils/response')

function list(req, res) {
  try {
    const rows = db.prepare(`SELECT c.id, c.name, c.sort,
      (SELECT COUNT(*) FROM articles a WHERE a.category_id = c.id) AS article_count
      FROM categories c ORDER BY c.sort, c.id`).all()
    return res.json(ok(rows, rows.length))
  } catch (err) { return safeError(res, err) }
}
function create(req, res) {
  try {
    const { name, sort = 0 } = req.body || {}
    if (!name) return res.status(400).json(fail(400, '分类名必填'))
    const info = db.prepare('INSERT INTO categories (name, sort) VALUES (?, ?)').run(name, sort)
    return res.json(ok({ id: info.lastInsertRowid }, 1, '创建成功'))
  } catch (err) { return safeError(res, err) }
}
function update(req, res) {
  try {
    const { name, sort } = req.body || {}
    if (!name) return res.status(400).json(fail(400, '分类名必填'))
    const info = db.prepare('UPDATE categories SET name = ?, sort = ? WHERE id = ?').run(name, sort || 0, req.params.id)
    if (!info.changes) return res.status(404).json(fail(404, '分类不存在'))
    return res.json(ok({ id: Number(req.params.id) }, 1, '更新成功'))
  } catch (err) { return safeError(res, err) }
}
function remove(req, res) {
  try {
    const used = db.prepare('SELECT COUNT(*) AS c FROM articles WHERE category_id = ?').get(req.params.id).c
    if (used > 0) return res.status(400).json(fail(400, '该分类下仍有文章，不能删除'))
    const info = db.prepare('DELETE FROM categories WHERE id = ?').run(req.params.id)
    if (!info.changes) return res.status(404).json(fail(404, '分类不存在'))
    return res.json(ok(null, 1, '删除成功'))
  } catch (err) { return safeError(res, err) }
}
module.exports = { list, create, update, remove }
