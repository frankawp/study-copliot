## 1. 项目初始化

- [x] 1.1 创建Python项目结构，配置pyproject.toml或requirements.txt
- [x] 1.2 配置虚拟环境(.venv)
- [x] 1.3 创建.env.example文件定义所需环境变量(FIRECRAWL_API_KEY, ZHIPU_API_KEY等)
- [x] 1.4 创建基础配置模块(config.py)

## 2. Firecrawl集成

- [x] 2.1 安装firecrawl-py依赖
- [x] 2.2 实现FirecrawlService类封装API调用
- [x] 2.3 实现URL抓取功能，返回Markdown内容
- [x] 2.4 实现页面链接提取功能
- [x] 2.5 实现本地缓存机制(文件系统)
- [ ] 2.6 编写Firecrawl集成单元测试

## 3. LangChain Agent构建

- [x] 3.1 安装langchain及相关依赖
- [x] 3.2 定义CrawlTool - 调用Firecrawl抓取文档
- [x] 3.3 定义PlanTool - 分析文档生成学习计划
- [x] 3.4 定义TeachTool - 分步讲解知识点
- [x] 3.5 定义QuizTool - 生成测试题目
- [x] 3.6 定义ProgressTool - 管理学习进度
- [x] 3.7 组装LearningAgent，配置工具和提示词
- [x] 3.8 实现对话历史管理
- [ ] 3.9 编写Agent单元测试

## 4. 数据持久化

- [x] 4.1 设计SQLite数据库schema(学习会话、进度、测试结果)
- [x] 4.2 实现数据库初始化和迁移脚本
- [x] 4.3 实现ProgressRepository类封装数据库操作
- [x] 4.4 实现文档缓存存储和检索
- [ ] 4.5 编写数据层单元测试

## 5. FastAPI后端

- [x] 5.1 安装FastAPI和uvicorn依赖
- [x] 5.2 创建FastAPI应用主入口
- [x] 5.3 实现POST /api/crawl - 抓取文档接口
- [x] 5.4 实现POST /api/plan - 生成学习计划接口
- [x] 5.5 实现POST /api/chat - Agent对话接口(SSE流式)
- [x] 5.6 实现GET /api/progress - 获取学习进度接口
- [x] 5.7 实现POST /api/quiz - 生成测试题接口
- [x] 5.8 实现POST /api/quiz/submit - 提交测试答案接口
- [x] 5.9 配置CORS中间件
- [ ] 5.10 编写API集成测试

## 6. React前端

- [x] 6.1 使用Vite初始化React + TypeScript项目
- [x] 6.2 安装Tailwind CSS并配置
- [x] 6.3 实现基础布局组件(Header, Sidebar, Main)
- [x] 6.4 实现文档输入页面(URL输入框、常用文档快捷入口)
- [x] 6.5 实现学习计划展示组件
- [x] 6.6 实现聊天界面组件(支持Markdown渲染、代码高亮)
- [x] 6.7 实现SSE客户端处理流式响应
- [x] 6.8 实现进度仪表板组件
- [x] 6.9 实现测试问答组件
- [x] 6.10 实现响应式设计适配移动端
- [ ] 6.11 集成前后端联调

## 7. 测试与验证

- [ ] 7.1 使用pandas文档URL进行端到端测试
- [ ] 7.2 验证文档抓取功能
- [ ] 7.3 验证学习计划生成功能
- [ ] 7.4 验证分步教学交互功能
- [ ] 7.5 验证进度跟踪功能
- [ ] 7.6 验证测试问答功能
- [ ] 7.7 验证进度恢复功能

## 8. 文档与部署

- [x] 8.1 编写README.md包含安装和使用说明
- [x] 8.2 编写API文档 (FastAPI自动生成/docs)
- [ ] 8.3 创建Docker配置文件(可选)
