## Why

目前学习技术文档需要手动浏览网页、整理知识点并制定学习计划，这个过程既耗时又容易遗漏重要内容。需要一个智能Agent来自动化抓取技术文档、生成学习计划、分步引导学习并跟踪进度。

## What Changes

- 新增基于Web界面的Learning Agent应用
- 集成Firecrawl进行技术文档网页爬取
- 集成LangChain构建Agent对话能力
- 实现学习计划自动生成功能
- 实现分步教学交互系统
- 实现学习进度跟踪功能
- 实现测试问答功能验证学习效果

## Impact

- Affected specs: learning-agent (新增)
- Affected code:
  - 后端: FastAPI服务、LangChain Agent、Firecrawl集成
  - 前端: Web界面组件
  - 存储: 学习进度数据持久化
