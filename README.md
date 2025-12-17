# Learning Agent - 技术文档学习助手

一个基于AI的智能学习助手，帮助您学习技术文档。通过Firecrawl抓取文档内容，使用GLM4大模型生成学习计划并引导您分步学习。

## 功能特性

- **文档抓取**: 使用Firecrawl API自动抓取技术文档内容
- **学习计划生成**: 分析文档结构，自动生成结构化学习路径
- **交互式教学**: 通过对话式交互分步引导学习
- **进度跟踪**: 持久化保存学习进度，支持断点续学
- **测试问答**: 生成测试题目验证学习效果

## 技术栈

### 后端
- FastAPI - 异步Web框架
- LangChain - LLM应用框架
- 智谱GLM4 - 大语言模型
- Firecrawl - 网页爬取服务
- SQLite - 数据持久化

### 前端
- React 18 + TypeScript
- Tailwind CSS
- Vite

## 快速开始

### 环境要求

- Python 3.10+
- Node.js 18+
- Firecrawl API Key
- 智谱AI API Key

### 后端安装

```bash
cd backend

# 创建虚拟环境
python -m venv .venv

# 激活虚拟环境 (Windows)
.venv\Scripts\Activate.ps1

# 激活虚拟环境 (Linux/Mac)
source .venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 复制环境变量配置
cp .env.example .env

# 编辑 .env 文件，填入你的 API Keys
# FIRECRAWL_API_KEY=your_key
# ZHIPU_API_KEY=your_key

# 启动后端服务
python -m uvicorn app.main:app --reload --port 8000
```

### 前端安装

```bash
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

访问 http://localhost:5173 开始使用。

## 使用方法

1. 打开应用后，输入想要学习的技术文档URL（如 Pandas、NumPy官方文档）
2. 系统会自动抓取文档内容并生成学习计划
3. 选择主题开始学习，或直接与AI对话提问
4. 学习过程中可以随时查看进度、进行测试

## 项目结构

```
.
├── backend/                 # 后端代码
│   ├── app/
│   │   ├── api/            # API路由
│   │   ├── models/         # 数据模型
│   │   ├── services/       # 服务层
│   │   └── tools/          # LangChain工具
│   ├── requirements.txt
│   └── .env.example
├── frontend/               # 前端代码
│   ├── src/
│   │   ├── components/    # React组件
│   │   ├── services/      # API服务
│   │   └── types/         # TypeScript类型
│   └── package.json
└── openspec/              # OpenSpec规范文档
```

## API 文档

启动后端后访问 http://localhost:8000/docs 查看完整API文档。

### 主要接口

- `POST /api/crawl` - 抓取文档
- `POST /api/plan` - 生成学习计划
- `POST /api/chat` - 与Agent对话 (SSE)
- `GET /api/progress/{session_id}` - 获取学习进度
- `POST /api/quiz` - 生成测试题
- `POST /api/quiz/submit` - 提交测试答案

## 配置说明

### 环境变量

| 变量名 | 说明 | 示例 |
|--------|------|------|
| FIRECRAWL_API_KEY | Firecrawl API密钥 | fc-xxx |
| ZHIPU_API_KEY | 智谱AI API密钥 | xxx.xxx |
| LLM_MODEL | 使用的模型 | glm-4.6 |
| LLM_API_BASE | API基础URL | https://open.bigmodel.cn/api/paas/v4/ |
| DEBUG | 调试模式 | true/false |

## 许可证

MIT License
