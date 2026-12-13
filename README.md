# 健康科普平台 HealthHub · 综合大作业

姓名：王仕雄　学号：2420505348　选题：医药健康科普平台

## 项目结构

```
final-project-redo/
├── final-server/      Express 4 后端（分层：routes/controllers/middleware/utils/db）
├── final-admin/       Vue 3 + Element Plus PC 管理端
├── final-mobile/      uni-app 移动端（H5/小程序）
├── assets/            AIGC 素材（图片 WebP / 音频 96kbps MP3 / 视频 H.264）
├── docs/              全部报告与证据
│   ├── 需求与设计说明书.md / 接口自测报告.md / 测试报告.md
│   ├── 素材来源与授权清单.md / AI使用声明.md / 答辩讲解脚本.md
│   ├── prompts.md / 提示词记录/（复用实验九真实记录）
│   ├── 接口文档/API.md + selfcheck.log
│   ├── 截图证据/ / 演示视频/
│   └── 审查清单与证据.md
├── .lingma/rules/     两端共用开发规范
└── scripts/           素材处理与演示视频生成脚本
```

## 一键运行

1. **后端**：`cd final-server && npm install && node app.js` → http://127.0.0.1:3000
2. **PC 管理端**：`cd final-admin && npm install && npm run dev` → http://127.0.0.1:5173（演示账号 admin/admin123）
3. **移动端 H5**：`cd final-mobile && npm run build:h5 && node preview-server.js` → http://127.0.0.1:8081

> 说明：开发环境用 SQLite（零配置），生产 MySQL 建表 SQL 见《需求与设计说明书》第四章。

## 自查评分

| 评分项 | 分值 | 达成 |
| --- | --- | --- |
| 需求与设计 | 15 | 说明书含优先级、表结构、接口清单、原型、风险、分工 ✅ |
| 后端实现 | 20 | 分层合理、接口可用、自测六项齐全（10/10 PASS）✅ |
| 前端实现 | 30 | PC + 移动端均可用、共用规范、编译运行无报错 ✅ |
| 素材与合规 | 15 | 素材齐全、AI 标识、授权清单、提示词可追溯 ✅ |
| 测试与部署 | 10 | 28 用例全过、build 成功、演示视频 ✅ |
| 答辩 | 10 | 讲解脚本 + 常见追问准备 ✅ |

## Git 仓库地址

- **线上仓库地址（提交所用）**：**https://github.com/w-web-c/HealthHub**（Public，可直接访问）
- **克隆命令**：`git clone https://github.com/w-web-c/HealthHub.git`
- **默认分支**：`master`　**受控文件**：169 个
- 本地备份裸仓库：`C:\Users\Administrator\Desktop\vsc\HealthHub.git`
- 详细说明见 [`docs/Git仓库说明.md`](docs/Git仓库说明.md)。
