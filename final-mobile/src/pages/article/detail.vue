<template>
  <view class="page">
    <image class="cover" :src="article.cover" mode="aspectFill"></image>
    <view class="body">
      <view class="title">{{article.title}}</view>
      <view class="meta">分类：{{catName}}　阅读：{{article.views}}　{{article.created_at}}</view>
      <!-- AI 配音播放器 -->
      <view v-if="article.audio_url" class="audio-box">
        <view class="audio-label">🔊 AI 生成配音讲解 <text class="badge">AI 生成</text></view>
        <audio :src="article.audio_url" controls></audio>
      </view>
      <view class="content">{{article.content}}</view>
      <view class="compliance">
        <view>⚠️ 本文内容由 AIGC 辅助生成，仅供健康科普参考，不构成医疗建议。</view>
        <view>素材来源：本平台 AIGC 生成（详见《素材来源与授权清单》）。</view>
      </view>
    </view>
  </view>
</template>
<script setup>
import { ref } from 'vue'
import { onLoad } from '@dcloudio/uni-app'
import api from '../../utils/request'
const article = ref({}), catName = ref('')
onLoad(async (opts) => {
  try {
    const res = await api.get('/articles/' + opts.id)
    article.value = res.data
    const cats = await api.get('/categories')
    const c = cats.data.find(x => x.id === res.data.category_id)
    catName.value = c ? c.name : '未分类'
  } catch (e) { uni.showToast({ icon:'none', title:'加载失败' }) }
})
</script>
<style scoped>
.cover { width: 100%; height: 380rpx; }
.body { padding: 30rpx; }
.title { font-size: 40rpx; font-weight: 700; color: #1f2937; line-height: 1.4; }
.meta { font-size: 22rpx; color: #999; margin: 16rpx 0 30rpx; }
.audio-box { background: #f0f7f3; border-radius: 14rpx; padding: 20rpx; margin-bottom: 24rpx; }
.audio-label { font-size: 26rpx; color: #2e7d5b; margin-bottom: 12rpx; }
audio { width: 100%; }
.badge { font-size: 20rpx; color: #b45309; background: #fff3cd; padding: 2rpx 10rpx; border-radius: 8rpx; }
.content { font-size: 30rpx; line-height: 1.9; color: #374151; }
.compliance { margin-top: 40rpx; padding: 20rpx; background: #fffbeb; border-radius: 12rpx; font-size: 22rpx; color: #92400e; line-height: 1.8; }
</style>
