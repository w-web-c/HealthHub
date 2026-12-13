# Git 仓库说明

姓名：王仕雄　学号：2420505348　选题：医药健康科普平台 HealthHub

## 一、仓库地址

| 项 | 内容 |
| --- | --- |
| **线上仓库地址（提交所用）** | **https://github.com/w-web-c/HealthHub** |
| HTTPS 克隆地址 | `https://github.com/w-web-c/HealthHub.git` |
| 仓库可见性 | Public（公开，评审可直接访问） |
| 本地备份裸仓库 | `C:\Users\Administrator\Desktop\vsc\HealthHub.git` |
| 工作目录 | `C:\Users\Administrator\Desktop\vsc\final-project-redo` |
| 默认分支 | `master` |
| 受控文件 | 169 个（后端 + PC 端 + 移动端 + 全部文档与素材清单） |

> 综合大作业提交要求中的"Git 仓库地址"填写：**https://github.com/w-web-c/HealthHub**

## 二、克隆命令

```bash
# 从 GitHub 线上克隆
git clone https://github.com/w-web-c/HealthHub.git

cd HealthHub
# 查看完整提交历史
git log --oneline
```

验证结果：线上仓库 169 个文件，工作区含 `final-server/`、`final-admin/`、`final-mobile/`、`docs/` 四大部分，三端源码与全部文档齐全。

## 三、提交历史

```
fe6f3a1 docs: 更新Git仓库地址为GitHub线上地址 https://github.com/w-web-c/HealthHub
38431f1 docs: 新增Git仓库说明并在README标注仓库地址
057d123 docs: 补齐Git仓库地址与HBuilder运行证据，依赖对齐HBuilder编译器
5063f78 feat: 医药健康科普平台 HealthHub 全套重做（任务0-6，王仕雄2420505348）
```

- `5063f78`：任务 0–6 全套交付（后端 / PC 端 / 移动端 / 文档 / AIGC 素材 / 演示视频 / 提交包）。
- `057d123`：补充 HBuilder 运行截图证据、依赖版本对齐。
- `38431f1`：新增仓库说明文档。
- `fe6f3a1`：仓库地址更新为 GitHub 线上地址 `w-web-c/HealthHub`。

> 提交历史可用 `git log --oneline` 实时查看，以仓库实际记录为准。

## 四、仓库内容结构

```
HealthHub/
├── final-server/     Express 4 后端（routes/controllers/middleware/utils/db）
├── final-admin/      Vue 3 + Element Plus PC 管理端
├── final-mobile/     uni-app 移动端（H5 / 微信小程序）
├── assets/           AIGC 素材（图片 / 音频 / 视频）
├── docs/             需求说明书、接口文档、自测/测试报告、合规清单、截图证据、演示视频
├── scripts/          素材处理与演示视频生成脚本
├── .lingma/rules/    两端共用开发规范
└── README.md         项目说明与一键运行步骤
```

`.gitignore` 已排除 `node_modules/`、各端 `dist/`、`*.db` 数据文件，保证仓库轻量、纯源码。

## 五、本地仓库与线上同步

工作目录配置了两个 remote：

```bash
git remote -v
# github  https://github.com/w-web-c/HealthHub.git   （线上，提交地址）
# origin  C:/Users/Administrator/Desktop/vsc/HealthHub.git  （本地裸仓库备份）
```

线上推送使用 Personal Access Token 认证（token 不写入任何文件或提交记录）；本地裸仓库作为离线备份与评审本机验证使用，二者提交历史一致。

---

**署名：王仕雄 2420505348**
