# HealthHub 接口文档

姓名：王仕雄　学号：2420505348　Base URL：`http://127.0.0.1:3000/api`

统一响应：`{ "code": 0, "message": "ok", "data": ..., "total": 0 }`。错误码：400 参数错误 / 401 未登录 / 403 越权 / 404 不存在 / 429 限流 / 500 服务端错误。

## 1. 登录 `POST /auth/login`

请求：
```json
{ "username": "admin", "password": "admin123" }
```
响应：
```json
{ "code":0, "message":"ok", "total":0,
  "data": { "token": "eyJpZCI6MSwidXNlcm5hbWUiOiJhZG1pbiIs...", "username":"admin", "role":"admin" } }
```
需鉴权的接口在请求头带 `Authorization: Bearer <token>`。

## 2. 分类列表 `GET /categories`

响应：
```json
{ "code":0, "message":"ok", "total":5,
  "data": [
    {"id":1,"name":"健康饮食","sort":1,"article_count":2},
    {"id":2,"name":"科学运动","sort":2,"article_count":1}
  ] }
```

## 3. 文章列表 `GET /articles?keyword=&category=&page=1&size=10`

响应：
```json
{ "code":0, "message":"ok", "total":5,
  "data": [
    {"id":5,"title":"科学睡眠：睡够 8 小时还不够","summary":"睡眠质量比时长更重要。",
     "cover":"/assets/images/poster_health_week.webp","category_id":3,
     "audio_url":"/assets/audio/narration_sleep_v1_tts.mp3","views":143,"created_at":"2026-12-10 06:46:26"}
  ] }
```

## 4. 文章详情 `GET /articles/:id`

响应 `data` 含全部字段（含 content 正文），同时该文章 views +1。不存在返回 404。

## 5. 新增文章 `POST /articles`（鉴权）

请求：
```json
{ "title":"测试文章","summary":"摘要","content":"正文","cover":"/assets/images/cover_01.webp","category_id":1,"audio_url":"" }
```
响应：`{ "code":0, "data":{"id":6}, "total":1, "message":"创建成功" }`

## 6. 修改/删除文章 `PUT|DELETE /articles/:id`（鉴权）

PUT 只更新请求体中出现的白名单字段；DELETE 返回 `{code:0,message:"删除成功"}`。

## 7. 分类增删改 `POST /categories`、`PUT /categories/:id`、`DELETE /categories/:id`（鉴权）

DELETE 时若分类下仍有文章，返回 400「该分类下仍有文章，不能删除」。

## 8. 问答列表 `GET /questions?page=1&size=10`

仅返回 status=1 已审核问答，昵称脱敏：
```json
{ "code":0, "total":2, "data": [
  {"id":1,"nickname":"小*","question":"每天喝八杯水一定科学吗？","answer":"个体差异较大……","created_at":"..."}
] }
```

## 9. 提交问答 `POST /questions`

请求 `{ "nickname":"小明", "question":"问题内容" }`；响应 `message:"提交成功，待管理员审核"`，状态默认 0。

## 10. 问答审核 `PUT /questions/:id`（鉴权）

请求 `{ "answer":"回答内容", "status":1 }`；发布后移动端可见。

## 11. 统计数据 `GET /stats`（鉴权）

响应：`{ "code":0, "data":{"articles":5,"questions":3,"categories":5,"pending":1,"totalViews":652} }`

## 12. AI 配音素材 `GET /assets/audio`

响应：`{ "code":0, "total":2, "data":[{"id":1,"name":"每天八杯水的科学真相","url":"/assets/audio/narration_water_v1_tts.mp3","ai_generated":true}] }`

## 13. 管理端问答全量 `GET /admin/questions`（鉴权）

返回含未审核问答的全部记录。
