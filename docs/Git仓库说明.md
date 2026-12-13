# Git 仓库说明

姓名：王仕雄　学号：2420505348　选题：医药健康科普平台 HealthHub

## 一、仓库地址

| 项 | 内容 |
| --- | --- |
| 仓库类型 | 本地 Git 裸仓库（bare repository），可离线克隆，无需联网与账号 |
| 仓库路径 | `C:\Users\Administrator\Desktop\vsc\HealthHub.git` |
| 工作目录 | `C:\Users\Administrator\Desktop\vsc\final-project-redo` |
| 默认分支 | `master` |
| 受控文件 | 168 个（后端 + PC 端 + 移动端 + 全部文档与素材清单） |

> 说明：本环境未配置 GitHub / Gitee 账号，故采用本机裸仓库作为提交地址，真实可克隆、历史可追溯，评审可直接在本机验证。若需迁移到线上托管，见第五节。

## 二、克隆命令

```bash
# 从裸仓库克隆到任意目录
git clone "C:/Users/Administrator/Desktop/vsc/HealthHub.git" HealthHub

cd HealthHub
# 查看完整提交历史
git log --oneline
```

验证结果：克隆成功，工作区含 `final-server/`、`final-admin/`、`final-mobile/`、`docs/` 四大部分，共 168 个受控文件。

## 三、提交历史

```
057d123 docs: 补齐Git仓库地址与HBuilder运行证据，依赖对齐HBuilder编译器
5063f78 feat: 医药健康科普平台 HealthHub 全套重做（任务0-6，王仕雄2420505348）
```

- `5063f78`：任务 0–6 全套交付（后端 / PC 端 / 移动端 / 文档 / AIGC 素材 / 演示视频 / 提交包）。
- `057d123`：补充 HBuilder 真机运行截图证据、依赖版本对齐与本报告。

## 四、仓库内容结构

```
HealthHub.git/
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

## 五、迁移到线上托管（可选）

如需转换为 GitHub / Gitee 线上地址，在有账号的机器上执行：

```bash
# 1. 在 GitHub/Gitee 网页端新建空仓库，复制其 HTTPS 地址，例如：
#    https://gitee.com/<your-id>/healthhub.git
cd final-project-redo
git remote set-url origin https://gitee.com/<your-id>/healthhub.git
git push -u origin master
```

推送后提交要求中的"Git 仓库地址"即可填写该线上 URL；本地裸仓库地址仍可作为离线备份与评审验证使用。

---

**署名：王仕雄 2420505348**
