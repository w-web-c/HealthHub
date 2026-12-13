// 固定窗口限流：同一 IP 每分钟最多 60 次
const hits = new Map()
const MAX = 60
function rateLimit(req, res, next) {
  const ip = req.ip || req.socket.remoteAddress || 'unknown'
  const minute = Math.floor(Date.now() / 60000)
  let rec = hits.get(ip)
  if (!rec || rec.minute !== minute) { rec = { minute, count: 0 }; hits.set(ip, rec) }
  rec.count++
  if (hits.size > 1000) {
    for (const [k, v] of hits) if (v.minute < minute - 1) hits.delete(k)
  }
  if (rec.count > MAX) {
    return res.status(429).json({ code: 429, message: `请求过于频繁，每 IP 每分钟最多 ${MAX} 次`, data: null, total: 0 })
  }
  next()
}
module.exports = rateLimit
