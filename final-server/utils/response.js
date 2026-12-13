// 统一响应与错误处理，防止错误信息外泄
const ok = (data, total = 0, message = 'ok') => ({ code: 0, message, data, total })
const fail = (code, message) => ({ code, message, data: null, total: 0 })

// 脱敏：手机号中间四位打码（如接口需返回联系方式时统一走这里）
function maskPhone(phone) {
  if (!phone || typeof phone !== 'string') return phone
  return phone.replace(/^(\d{3})\d{4}(\d{4})$/, '$1****$2')
}

// 安全错误响应：生产环境不返回 err.message（避免数据库结构外泄），仅记录到控制台
function safeError(res, err, code = 500) {
  console.error('[ERROR]', err && err.message)
  return res.status(code).json(fail(code, code === 500 ? '服务器内部错误' : (err && err.message) || '请求失败'))
}

// 分页参数归一化：page>=1，size 1..30（有上限）
function pagination(query) {
  const page = Math.max(1, parseInt(query.page, 10) || 1)
  const size = Math.min(30, Math.max(1, parseInt(query.size, 10) || 10))
  return { page, size, offset: (page - 1) * size }
}

module.exports = { ok, fail, maskPhone, safeError, pagination }
