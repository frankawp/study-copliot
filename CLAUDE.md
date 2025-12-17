# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Learning Agent - AI智能学习助手，帮助用户学习技术文档。使用Firecrawl抓取文档内容，通过智谱GLM4生成学习计划并交互式引导学习。

## Development Commands

### Backend (FastAPI + LangChain)
```bash
# 进入后端目录并激活虚拟环境
cd backend
.venv\Scripts\Activate.ps1  # Windows

# 安装依赖
pip install -r requirements.txt

# 启动开发服务器
python -m uvicorn app.main:app --reload --port 8000
```

### Frontend (React + TypeScript + Vite)
```bash
cd frontend
npm install
npm run dev    # 开发服务器 http://localhost:5173
npm run build  # 生产构建
```

### API Documentation
启动后端后访问 http://localhost:8000/docs

## Architecture

```
backend/app/
├── main.py              # FastAPI入口，CORS配置
├── config.py            # Pydantic Settings配置管理
├── api/routes.py        # 所有API端点 (crawl, plan, chat, quiz, progress)
├── models/schemas.py    # Pydantic请求/响应模型
├── services/
│   ├── firecrawl_service.py  # Firecrawl API封装
│   ├── learning_agent.py     # LangChain Agent主逻辑
│   └── database.py           # SQLite ORM + Repository模式
└── tools/               # LangChain工具
    ├── crawl_tool.py    # 文档抓取工具
    ├── plan_tool.py     # 学习计划生成
    ├── teach_tool.py    # 主题教学
    ├── quiz_tool.py     # 测试题生成
    └── progress_tool.py # 进度跟踪

frontend/src/
├── App.tsx              # 主组件，状态管理
├── services/api.ts      # API客户端，SSE流式支持
├── types/index.ts       # TypeScript接口定义
└── components/          # React组件
```

## Key Technical Patterns

- **后端**: 全异步架构 (async/await)，Repository模式，LangChain AgentExecutor工具调用
- **前端**: React Hooks状态管理，SSE流式响应，Tailwind CSS
- **LLM**: 智谱GLM4通过OpenAI兼容API，LangChain工具绑定

## Environment Variables

必须在 `backend/.env` 中配置:
- `FIRECRAWL_API_KEY` - Firecrawl API密钥
- `ZHIPU_API_KEY` - 智谱AI API密钥
- `LLM_MODEL` - 模型名称 (默认: glm-4.6)
- `LLM_API_BASE` - API基础URL

## Main API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/crawl` | 抓取文档URL返回Markdown |
| POST | `/api/plan` | 从URL生成学习计划 |
| POST | `/api/chat` | 与Agent对话 (SSE流式) |
| GET | `/api/progress/{session_id}` | 获取学习进度 |
| POST | `/api/quiz` | 生成测试题 |

<!-- OPENSPEC:START -->
## OpenSpec Instructions

These instructions are for AI assistants working in this project.

Always open `@/openspec/AGENTS.md` when the request:
- Mentions planning or proposals (words like proposal, spec, change, plan)
- Introduces new capabilities, breaking changes, architecture shifts, or big performance/security work
- Sounds ambiguous and you need the authoritative spec before coding

Use `@/openspec/AGENTS.md` to learn:
- How to create and apply change proposals
- Spec format and conventions
- Project structure and guidelines

Keep this managed block so 'openspec update' can refresh the instructions.

<!-- OPENSPEC:END -->