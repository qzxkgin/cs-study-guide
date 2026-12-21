# 计算机学习指导-CSStudyGuide

大学计算机专业学习指导建议系统。输入个人档案（年级、方向、已修课程、学分上限），输出学期课程推荐、先修缺口提示与先修关系图，并预留大模型对话接口。

当前数据来自西北农林科技大学信息工程学院《信息学院本科培养方案》计算机科学与技术专业（080901）教学计划表，共 71 门课程、51 条先修关系。

## 技术栈

- 后端：FastAPI + SQLModel + SQLite，Python 3.11+
- 前端：React + Vite + TypeScript + Ant Design + ECharts
- 大模型：OpenAI 兼容协议（换厂商只改 `LLM_BASE_URL` 与 `LLM_MODEL`）

## 目录结构

```
backend/
  app/
    main.py          FastAPI 入口
    models.py        SQLModel 表定义
    schemas.py       请求/响应模型
    db.py            数据库连接
    routers/         courses / plan / graph / chat
    services/
      recommender.py 规则推荐引擎（纯函数，可单测）
      repo.py        数据库读取
      llm.py         大模型适配层
    data/
      curriculum.py  培养方案课程数据（改这里即可换培养方案）
      seed.py        建库时写入课程与先修关系
  tests/             规则引擎单元测试
  pyproject.toml
frontend/            React 前端
docs/                培养方案原文、字段说明与导入模板
.env.example         大模型配置样例
```

## 启动后端

```powershell
cd backend
.venv\Scripts\python -m uvicorn app.main:app --reload --port 8000
```

首次搭建时安装依赖（本机已验证的写法）：

```powershell
cd backend
python -m venv .venv
.venv\Scripts\python -m pip install "fastapi>=0.115" "uvicorn[standard]>=0.30" "sqlmodel>=0.0.22" "httpx>=0.27" "pytest>=8.0"
```

> 本机注意：DSH 沙箱下 `pip install -e .` 的 editable 构建会在临时目录建 egg-info 被拒，故改为直接安装依赖包；运行时依赖 `pyproject.toml` 里的 `pythonpath = ["."]` 直接从 backend 目录运行。

打开 http://127.0.0.1:8000/docs 查看接口文档。

## 启动前端

```powershell
cd frontend
pnpm install
pnpm dev
```

访问 http://localhost:5173 ，`/api` 由 Vite 代理到 8000 端口。

> 本机注意：esbuild 的 postinstall 与 vite 构建要 spawn 子进程管道，DSH workspace-write 沙箱会报 `spawn EPERM`，需用完整权限运行安装与构建；构建命令为 `node .\node_modules\typescript\bin\tsc -b` 加 `node .\node_modules\vite\bin\vite.js build`（绕开 pnpm 的依赖检查）。

## 接口

| 方法 | 路径 | 说明 |
|---|---|---|
| GET | `/api/health` | 健康检查 |
| GET | `/api/courses` | 课程列表（含标签与先修） |
| POST | `/api/plan` | 按档案生成学期推荐 |
| GET | `/api/graph` | 先修关系图数据 |
| POST | `/api/chat` | 大模型对话（未配置时返回提示） |

## 规则推荐逻辑

1. 排除已修课程
2. 先修未满足的课直接排除并计入警告
3. 评分：培养方案学期匹配（本学期 +3、更早 +2）、方向标签匹配（每个 +1.5）、专业核心 +1、难度惩罚（每级 −0.4）
4. 实验课只有同名理论课同时可修时才单独推荐，否则合并到理论课提示
5. 按上限做学分装箱，输出理由与警告

## 换培养方案

编辑 `backend/app/data/curriculum.py`：每条记录字段为 `code / name / credits / term / category / difficulty / tags / prereqs`，其中 `term` 用 1–8 表示学年学期（1-1=1、4-2=8），`prereqs` 填先修课程代码。改完删除 `backend/studygui.db` 重启，服务会自动重建并重新写入。

写数据时注意：**先修课的 term 必须小于后续课的 term**，同学期的先修关系会被 `seed.py` 自动丢弃（否则该课永远无法满足先修）。

## 大模型配置

复制 `.env.example` 为 `.env`，填入任一 OpenAI 兼容服务的信息后重启。未配置时自动降级为纯规则推荐。

## 进度

- [x] 阶段 1：后端骨架 + 数据模型 + 课程库
- [x] 阶段 2：规则推荐引擎 + 单元测试
- [x] 阶段 3：接口层
- [x] 阶段 3b：前端四个页面（档案 / 计划 / 先修图 / 问答）
- [x] 阶段 4：导入真实培养方案（71 门课 / 51 条先修关系）
- [ ] 阶段 5：接入大模型问答
- [ ] 阶段 6：部署
