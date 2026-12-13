<template>
  <view class="page">
    <view class="card">
      <view class="title">提出健康问题</view>
      <input v-model="nickname" placeholder="昵称（可留空，默认匿名）" class="input" />
      <textarea v-model="question" placeholder="输入你的健康问题，管理员审核后回复" class="textarea" />
      <button class="btn" @tap="submit">提交问题</button>
    </view>
    <view class="title" style="margin-top:20px">最新问答</view>
    <view class="card qa" v-for="q in questions" :key="q.id">
      <view class="q">Q：{{q.question}}</view>
      <view class="a">A：{{q.answer}}</view>
      <view class="meta">{{q.nickname}} · {{q.created_at}}</view>
    </view>
  </view>
</template>
<script setup>
import { ref } from 'vue'
import { onLoad, onPullDownRefresh } from '@dcloudio/uni-app'
import api from '../../utils/request'
const nickname = ref(''), question = ref(''), questions = ref([])
async function load() {
  try { const r = await api.get('/questions'); questions.value = r.data } catch(e){} finally { uni.stopPullDownRefresh() }
}
async function submit() {
  if (!question.value.trim()) return uni.showToast({ icon:'none', title:'请输入问题' })
  try {
    await api.post('/questions', { nickname: nickname.value || '匿名用户', question: question.value })
    uni.showToast({ icon:'success', title:'提交成功，待审核' })
    question.value = ''; load()
  } catch(e) {}
}
onLoad(load); onPullDownRefresh(load)
</script>
<style scoped>
.page { padding: 24rpx; }
.card { background: #fff; border-radius: 16rpx; padding: 24rpx; margin-bottom: 20rpx; }
.title { font-size: 30rpx; font-weight: 700; margin-bottom: 16rpx; }
.input { background: #f5f7f9; padding: 16rpx; border-radius: 10rpx; font-size: 26rpx; margin-bottom: 16rpx; }
.textarea { background: #f5f7f9; padding: 16rpx; border-radius: 10rpx; font-size: 26rpx; width: 100%; height: 160rpx; }
.btn { background: #2e7d5b; color: #fff; margin-top: 16rpx; border-radius: 40rpx; font-size: 28rpx; }
.q { font-size: 28rpx; font-weight: 600; color: #1f2937; line-height: 1.6; }
.a { font-size: 26rpx; color: #2e7d5b; line-height: 1.7; margin-top: 12rpx; }
.meta { font-size: 20rpx; color: #aaa; margin-top: 12rpx; }
</style>
