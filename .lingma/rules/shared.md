# HealthHub 前后端统一开发规范（PC 管理端与移动端共用）

## 命名
- 接口路径：小写复数名词，如 `/articles`、`/categories`；参数用 camelCase。
- 数据库字段：下划线 snake_case，如 `category_id`、`created_at`。
- 前端组件：Vue 单文件组件大驼峰文件名（如 `ArticleList.vue`）；方法/变量 camelCase。
- 提交信息：`feat: 新增文章列表接口` / `fix: 修复分页越界` / `docs: 补充接口文档`。

## 样式
- 主色 `#2e7d5b`（健康绿）；PC 端用 Element Plus 默认主题微调，移动端用 `uni.scss` 变量。
- 间距以 4px（PC）/ 10rpx（移动）为基数；卡片圆角 PC 10px、移动 16rpx。

## 错误处理口径
- 后端统一返回 `{ code, message, data, total }`，code=0 成功；前端拦截非 0 的 code 并 toast `message`。
- 401 统一跳登录页（PC）/ 提示重新登录（移动），并清除本地 token。
- 网络错误统一提示"网络错误"，不暴露堆栈。

## 接口调用
- 两端共用同一 Base URL：H5 走 `/api` 代理；小程序/App 用 `https://api.example.com/api`。
- 分页参数统一 `page`（从 1 起）与 `size`（1–30，后端有上限）。
- 新增/修改后前端主动刷新列表，不依赖后端推送。

## 合规
- AIGC 素材必须带可见"AI 生成"标识；正文用 `{{ }}` 插值渲染，禁止 `v-html` 输出用户内容。
- 科普内容固定展示"仅供参考，不构成医疗建议"声明。
