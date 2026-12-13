// 数据层：SQLite 初始化（建表 + 种子数据）
// 说明：开发环境用 SQLite 零配置运行；生产可切 MySQL，建表 SQL 见 docs/需求与设计说明书.md
const Database = require('better-sqlite3')
const path = require('path')
const fs = require('fs')
const crypto = require('crypto')

const dataDir = path.join(__dirname, 'data')
if (!fs.existsSync(dataDir)) fs.mkdirSync(dataDir, { recursive: true })
const db = new Database(path.join(dataDir, 'health.db'))

// 密码哈希（scrypt，加盐）——不存储明文密码
function hashPassword(plain) {
  const salt = crypto.randomBytes(16).toString('hex')
  const hash = crypto.scryptSync(plain, salt, 64).toString('hex')
  return `${salt}:${hash}`
}
function verifyPassword(plain, stored) {
  if (!stored || !stored.includes(':')) return false
  const [salt, hash] = stored.split(':')
  const calc = crypto.scryptSync(plain, salt, 64).toString('hex')
  return calc === hash
}

db.exec(`
  CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'admin',
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
  );
  CREATE TABLE IF NOT EXISTS categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    sort INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
  );
  CREATE TABLE IF NOT EXISTS articles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    summary TEXT DEFAULT '',
    content TEXT,
    cover TEXT DEFAULT '',
    category_id INTEGER NOT NULL,
    audio_url TEXT DEFAULT '',
    views INTEGER NOT NULL DEFAULT 0,
    status INTEGER NOT NULL DEFAULT 1,
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
  );
  CREATE TABLE IF NOT EXISTS questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nickname TEXT DEFAULT '匿名用户',
    question TEXT NOT NULL,
    answer TEXT,
    status INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
  );
  CREATE INDEX IF NOT EXISTS idx_articles_category ON articles(category_id);
  CREATE INDEX IF NOT EXISTS idx_articles_status ON articles(status);
`)

// 种子数据（幂等：仅在空表时写入）
const catCount = db.prepare('SELECT COUNT(*) AS c FROM categories').get().c
if (catCount === 0) {
  const insertCat = db.prepare('INSERT INTO categories (name, sort) VALUES (?, ?)')
  ;['健康饮食', '科学运动', '睡眠健康', '用药安全', '心理健康'].forEach((name, i) => insertCat.run(name, i + 1))
}
const userCount = db.prepare('SELECT COUNT(*) AS c FROM users').get().c
if (userCount === 0) {
  db.prepare('INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)')
    .run('admin', hashPassword('admin123'), 'admin')
}
const artCount = db.prepare('SELECT COUNT(*) AS c FROM articles').get().c
if (artCount === 0) {
  const insertArt = db.prepare(`INSERT INTO articles
    (title, summary, content, cover, category_id, audio_url, views, status)
    VALUES (?, ?, ?, ?, ?, ?, ?, 1)`)
  const seed = [
    ['每天八杯水的科学真相', '喝水这件小事，其实大有学问。', '人体约 60% 由水构成……本文用博士 levels 的视角解释饮水与代谢的关系。', '/assets/images/cover_01.webp', 1, '/assets/audio/narration_water_v1_tts.mp3', 128],
    ['外卖怎么点才健康', '点外卖也能吃得均衡，关键在于搭配。', '选择蒸煮而非油炸，主食粗细搭配，多加一份蔬菜。', '/assets/images/cover_04.webp', 1, '/assets/audio/narration_takeout_v1_tts.mp3', 96],
    ['熬夜之后身体发生了什么', '熬夜不是"晚睡"那么简单。', '熬夜会打乱昼夜节律，影响激素分泌与免疫……', '/assets/images/cover_02.webp', 3, '/assets/audio/narration_sleep_v1_tts.mp3', 210],
    ['久坐一小时身体在悄悄改变', '久坐是新型吸烟？', '每坐 30–45 分钟起身活动 3–5 分钟，有助于改善循环。', '/assets/images/cover_03.webp', 2, '/assets/audio/narration_sedentary_v1_tts.mp3', 75],
    ['科学睡眠：睡够 8 小时还不够', '睡眠质量比时长更重要。', '深睡眠比例、入睡潜伏期、睡眠连续性都是关键指标。', '/assets/images/cover_05_sleep.webp', 3, '/assets/audio/narration_sleep_v1_tts.mp3', 143]
  ]
  seed.forEach(row => insertArt.run(...row))
}
const qCount = db.prepare('SELECT COUNT(*) AS c FROM questions').get().c
if (qCount === 0) {
  const insertQ = db.prepare('INSERT INTO questions (nickname, question, answer, status) VALUES (?, ?, ?, ?)')
  insertQ.run('小明', '每天喝八杯水一定科学吗？', '个体差异较大，以尿液颜色清淡为宜，不必强求固定杯数。', 1)
  insertQ.run('匿名用户', '熬夜后补觉能恢复吗？', '补觉可部分恢复，但无法完全抵消代谢影响，建议规律作息。', 1)
  insertQ.run('阿华', '运动前需要空腹吗？', '一般不需空腹，少量碳水有助于维持运动表现。', 0)
}

module.exports = { db, hashPassword, verifyPassword }
