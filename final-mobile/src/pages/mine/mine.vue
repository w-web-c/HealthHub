<template>
  <view class="page">
    <view class="hero">
      <view class="avatar">👤</view>
      <view class="hello">健康科普平台用户</view>
      <view class="tip">科学健康知识，从阅读开始</view>
    </view>
    <view class="card">
      <view class="row"><text>🔊 AI 配音讲解</text><text class="val">已集成</text></view>
      <view class="row"><text>📚 科普文章</text><text class="val">持续更新</text></view>
      <view class="row"><text>💬 健康问答</text><text class="val">管理员审核</text></view>
    </view>
    <view class="notice">
      <view class="ntitle">合规与声明</view>
      <view class="ntext">本平台素材由 AIGC 工具生成，已添加可见"AI 生成"标识。科普内容仅供参考，不构成医疗建议。详情见《素材来源与授权清单》与《AI 使用声明》。</view>
    </view>
  </view>
</template>
<script setup></script>
<style scoped>
.hero { background: linear-gradient(135deg,#2e7d5b,#1f5f45); padding: 60rpx 30rpx 50rpx; color: #fff; text-align: center; }
.avatar { font-size: 90rpx; }
.hello { font-size: 32rpx; font-weight: 700; margin-top: 12rpx; }
.tip { font-size: 24rpx; opacity: .8; margin-top: 8rpx; }
.card, .notice { background: #fff; border-radius: 16rpx; margin: 24rpx; padding: 24rpx; }
.row { display: flex; justify-content: space-between; padding: 20rpx 0; border-bottom: 1rpx solid #f0f0f0; font-size: 28rpx; }
.val { color: #2e7d5b; font-size: 26rpx; }
.ntitle { font-size: 28rpx; font-weight: 700; margin-bottom: 12rpx; }
.ntext { font-size: 24rpx; color: #888; line-height: 1.8; }
</style>
