<template>
  <view class="page">
    <view class="title">按分类浏览</view>
    <view class="grid">
      <view class="item" v-for="c in categories" :key="c.id" @tap="go(c.id)">
        <view class="icon">{{ icons[c.id % icons.length] }}</view>
        <view class="name">{{c.name}}</view>
        <view class="count">{{c.article_count}} 篇文章</view>
      </view>
    </view>
  </view>
</template>
<script setup>
import { ref } from 'vue'
import { onLoad } from '@dcloudio/uni-app'
import api from '../../utils/request'
const categories = ref([]), icons = ['🥗','🏃','😴','💊','🧠']
onLoad(() => api.get('/categories').then(r => categories.value = r.data).catch(()=>{}))
function go(id) { uni.navigateTo({ url: `/pages/index/index?category=${id}` }) }
</script>
<style scoped>
.page { padding: 30rpx; }
.title { font-size: 34rpx; font-weight: 700; margin-bottom: 24rpx; }
.grid { display: grid; grid-template-columns: repeat(2,1fr); gap: 20rpx; }
.item { background: #fff; border-radius: 16rpx; padding: 30rpx 20rpx; text-align: center; box-shadow: 0 2rpx 12rpx rgba(0,0,0,.04); }
.icon { font-size: 60rpx; }
.name { font-size: 30rpx; font-weight: 600; margin-top: 12rpx; }
.count { font-size: 22rpx; color: #999; margin-top: 8rpx; }
</style>
