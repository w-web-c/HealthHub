<template>
  <view class="page">
    <!-- 顶部 -->
    <view class="header">
      <view class="logo">✚ 健康科普</view>
      <view class="sub">AIGC 驱动的跨平台健康知识平台</view>
    </view>
    <!-- 搜索 -->
    <view class="search-bar">
      <input v-model="keyword" placeholder="搜索健康科普文章" @confirm="doSearch" />
      <button @tap="doSearch">搜索</button>
    </view>
    <!-- 分类横滑 -->
    <scroll-view scroll-x class="cats">
      <view :class="['cat', activeCat===0?'on':'']" @tap="setCat(0)">全部</view>
      <view v-for="c in categories" :key="c.id" :class="['cat', activeCat===c.id?'on':'']" @tap="setCat(c.id)">{{c.name}}</view>
    </scroll-view>
    <!-- 文章列表 -->
    <view class="list">
      <view class="card" v-for="a in articles" :key="a.id" @tap="goDetail(a.id)">
        <image class="cover" :src="a.cover" mode="aspectFill" lazy-load></image>
        <view class="info">
          <view class="title">{{a.title}}</view>
          <view class="summary">{{a.summary}}</view>
          <view class="meta">
            <text v-if="a.audio_url" class="badge">🔊 AI配音</text>
            <text class="views">阅读 {{a.views}}</text>
          </view>
        </view>
      </view>
      <view v-if="!loading && articles.length===0" class="empty">暂无文章</view>
      <view class="loadmore" @tap="loadMore">{{ hasMore ? '加载更多' : (articles.length ? '— 已加载全部 —' : '') }}</view>
    </view>
  </view>
</template>
<script setup>
import { ref } from 'vue'
import { onLoad, onPullDownRefresh, onReachBottom } from '@dcloudio/uni-app'
import api from '../../utils/request'
const articles = ref([]), categories = ref([]), keyword = ref(''), activeCat = ref(0)
const page = ref(1), hasMore = ref(true), loading = ref(false)
async function load(reset = false) {
  if (loading.value) return
  loading.value = true
  if (reset) { page.value = 1; hasMore.value = true; articles.value = [] }
  try {
    const params = { page: page.value, size: 8 }
    if (keyword.value) params.keyword = keyword.value
    if (activeCat.value) params.category = activeCat.value
    const res = await api.get('/articles', params)
    articles.value = page.value === 1 ? res.data : articles.value.concat(res.data)
    hasMore.value = articles.value.length < res.total
  } finally { loading.value = false; uni.stopPullDownRefresh() }
}
function setCat(id) { activeCat.value = id; load(true) }
function doSearch() { load(true) }
function goDetail(id) { uni.navigateTo({ url: `/pages/article/detail?id=${id}` }) }
function loadMore() { if (hasMore.value) { page.value++; load() } }
onLoad((opts) => {
  if (opts && opts.category) activeCat.value = Number(opts.category)
  api.get('/categories').then(r => categories.value = r.data).catch(()=>{})
  load(true)
})
onPullDownRefresh(() => load(true))
onReachBottom(() => loadMore())
</script>
<style scoped>
.page { min-height: 100vh; }
.header { background: linear-gradient(135deg,#2e7d5b,#1f5f45); padding: 40rpx 30rpx 30rpx; color: #fff; }
.logo { font-size: 44rpx; font-weight: 700; }
.sub { font-size: 24rpx; opacity: .8; margin-top: 8rpx; }
.search-bar { display: flex; padding: 20rpx 30rpx 10rpx; }
.search-bar input { flex: 1; background: #fff; border-radius: 36rpx; padding: 14rpx 28rpx; font-size: 26rpx; box-shadow: 0 2rpx 10rpx rgba(0,0,0,.05); }
.search-bar button { margin-left: 16rpx; background: #2e7d5b; color: #fff; font-size: 26rpx; border-radius: 36rpx; padding: 0 28rpx; }
.cats { white-space: nowrap; padding: 16rpx 30rpx; }
.cat { display: inline-block; padding: 12rpx 30rpx; margin-right: 16rpx; background: #fff; border-radius: 32rpx; font-size: 26rpx; color: #555; }
.cat.on { background: #2e7d5b; color: #fff; }
.list { padding: 10rpx 30rpx 40rpx; }
.card { display: flex; background: #fff; border-radius: 16rpx; margin-bottom: 20rpx; padding: 18rpx; box-shadow: 0 2rpx 12rpx rgba(0,0,0,.04); }
.cover { width: 200rpx; height: 150rpx; border-radius: 10rpx; flex-shrink: 0; }
.info { flex: 1; margin-left: 20rpx; min-width: 0; }
.title { font-size: 30rpx; font-weight: 600; color: #1f2937; }
.summary { font-size: 24rpx; color: #888; margin-top: 10rpx; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.meta { margin-top: 16rpx; display: flex; align-items: center; gap: 16rpx; }
.badge { font-size: 20rpx; color: #b45309; background: #fff3cd; padding: 4rpx 12rpx; border-radius: 8rpx; }
.views { font-size: 22rpx; color: #aaa; }
.empty, .loadmore { text-align: center; color: #999; font-size: 24rpx; padding: 30rpx; }
</style>
