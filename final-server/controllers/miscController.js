// 统计与素材清单控制器
const { db } = require('../db')
const { ok, safeError } = require('../utils/response')

function stats(req, res) {
  try {
    const articles = db.prepare('SELECT COUNT(*) AS c FROM articles').get().c
    const questions = db.prepare('SELECT COUNT(*) AS c FROM questions').get().c
    const categories = db.prepare('SELECT COUNT(*) AS c FROM categories').get().c
    const pending = db.prepare('SELECT COUNT(*) AS c FROM questions WHERE status = 0').get().c
    const totalViews = db.prepare('SELECT COALESCE(SUM(views),0) AS c FROM articles').get().c
    return res.json(ok({ articles, questions, categories, pending, totalViews }))
  } catch (err) { return safeError(res, err) }
}

// AI 配音素材清单（前端据此展示，含合规标识字段）
function assetsAudio(req, res) {
  const list = [
    { id: 1, name: '每天八杯水的科学真相', url: '/assets/audio/narration_water_v1_tts.mp3', article_id: 1, ai_generated: true },
    { id: 2, name: '科学睡眠讲解', url: '/assets/audio/narration_sleep_v1_tts.mp3', article_id: 5, ai_generated: true }
  ]
  return res.json(ok(list, list.length))
}
module.exports = { stats, assetsAudio }
