// 统一请求封装：条件编译适配三端 baseURL
// #ifdef H5
const BASE_URL = '/api'  // H5 走 devServer 代理
const ASSET_BASE = ''    // H5 相对路径即可
// #endif
// #ifdef MP-WEIXIN || APP-PLUS
// 本地演示：指向本机后端（微信开发者工具需勾选"不校验合法域名"，项目已设 urlCheck:false）
// 真机调试时把 10.207.127.131 换成电脑在局域网内的 IP，手机与电脑需同网段
const BASE_URL = 'http://10.207.127.131:3000/api'
const ASSET_BASE = 'http://10.207.127.131:3000'
// #endif

// 把接口返回的 /assets/... 相对路径补成可访问的完整地址（小程序端必需）
function fixAssets(obj) {
  if (!obj || typeof obj !== 'object') return obj
  if (Array.isArray(obj)) return obj.map(fixAssets)
  const out = {}
  for (const key of Object.keys(obj)) {
    const v = obj[key]
    if ((key === 'cover' || key === 'audio_url') && typeof v === 'string' && v.startsWith('/assets/')) {
      out[key] = ASSET_BASE + v
    } else if (v && typeof v === 'object') {
      out[key] = fixAssets(v)
    } else {
      out[key] = v
    }
  }
  return out
}

function request({ url, method = 'GET', data = {} }) {
  return new Promise((resolve, reject) => {
    uni.request({
      url: BASE_URL + url,
      method,
      data,
      header: { 'Content-Type': 'application/json' },
      success: (res) => {
        const body = fixAssets(res.data)
        if (body && body.code === 0) resolve(body)
        else {
          uni.showToast({ icon: 'none', title: (body && body.message) || '请求失败' })
          reject(body)
        }
      },
      fail: (err) => { uni.showToast({ icon: 'none', title: '网络错误' }); reject(err) }
    })
  })
}

export default {
  get(url, data) { return request({ url, method: 'GET', data }) },
  post(url, data) { return request({ url, method: 'POST', data }) },
  put(url, data) { return request({ url, method: 'PUT', data }) },
  delete(url, data) { return request({ url, method: 'DELETE', data }) }
}
