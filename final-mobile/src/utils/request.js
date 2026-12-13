// 统一请求封装：条件编译适配三端 baseURL
// #ifdef H5
const BASE_URL = '/api'  // H5 走 devServer 代理
// #endif
// #ifdef MP-WEIXIN || APP-PLUS
const BASE_URL = 'https://api.example.com/api'  // 生产环境域名（演示占位）
// #endif

function request({ url, method = 'GET', data = {} }) {
  return new Promise((resolve, reject) => {
    uni.request({
      url: BASE_URL + url,
      method,
      data,
      header: { 'Content-Type': 'application/json' },
      success: (res) => {
        const body = res.data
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
