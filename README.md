# SCM · SSL 证书管理控制台

面向 Nginx 的轻量 SSL 证书管理平台：通过 SSH 纳管主机、只读识别站点、集中保管证书、到期巡检提醒，并把证书更换变成**一键即可完成、失败自动回滚、全程可审计**的动作。

> 设计理念：先保证不出事，再谈效率。扫描只读、原址替换、五段校验、失败自动回滚。

## 核心特性

- **只读识别**：自动探测生效中的 Nginx，只读解析主配置与 `include` 子配置，识别结果先进入「待确认」；兼容 1.8.1 等不支持 `nginx -T` 的低版本。
- **一键更换、原址替换**：只替换证书与私钥文件，保持原路径、原文件名，不改 Nginx 配置；写入前备份并校验 sha256，写入后 `nginx -t`、`reload`，再以 HTTPS 探针核验新指纹。
- **失败自动回滚**：任一阶段失败自动按备份恢复并重新加载；更换当天也可手动回滚到旧证书。
- **安全护栏前置**：证书到期前 30 天内开放更换（窗口外只读）；域名未覆盖默认拦截；同主机同时只允许一个变更任务；主机密钥固定校验。
- **集中证书库**：上传与保存证书链，支持配对、有效期、域名覆盖预检并直接下发到站点。
- **到期巡检与通知**：定时或手动巡检，按剩余天数分档去重，支持企业微信机器人卡片消息；更换结果同样以卡片推送。
- **角色与授权**：管理员 / 普通用户，普通用户按站点授权访问与操作。
- **批量导入与易用性**：添加主机支持从 Excel 粘贴（4 列或 5 列自动解析项目名）；任务记录提供「查看命令」与完整审计。
- **部署友好**：支持根路径与 `/scm` 二级目录反代；默认只监听 `127.0.0.1`。

## 快速开始（本地体验）

要求 Python 3.9+（推荐 3.11）。

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

打开 <http://127.0.0.1:8088>，首次访问按页面引导初始化管理员账号。本地默认使用 SQLite，数据保存在 `data/`；该目录已被 `.gitignore` 忽略，请勿提交到版本库，并注意备份。

## 生产部署

生产环境使用 MySQL + systemd + Nginx 反向代理（Rocky Linux 9）：

- 配置模板：`deploy/scm.env.example`、`deploy/scm.service`、`deploy/nginx-scm.conf.example`
- 完整步骤、二级目录代理与常见问题：`docs/DEPLOY_ROCKY9.md`

## 目录结构

```text
.
├── app/                 # FastAPI 后端：认证、SSH、扫描、更换事务、通知、调度、持久化
├── templates/index.html # 单页控制台前端（每次请求读取，改前端无需重启）
├── deploy/              # systemd、Nginx 反代、环境变量模板
├── docs/                # 部署手册、设计说明、安全自查
├── tests/               # 单元测试（临时 SQLite，不接触真实数据）
├── run.py               # 入口
└── requirements.txt
```

## 运行测试

```bash
python -m unittest discover -s tests -v
```

测试全部使用临时 SQLite 与假远端，不连接真实数据库，也不会对任何主机执行变更。

## 技术栈

Python · FastAPI · Uvicorn · Paramiko · PyMySQL · cryptography · 原生 HTML/CSS/JS（无前端构建步骤）

## 许可

本项目未附带 LICENSE 文件，请按你的分发需要自行添加（如 MIT / Apache-2.0）。
