## ADDED Requirements

### Requirement: Document Crawling

系统 SHALL 支持通过Firecrawl API抓取技术文档网页内容。

#### Scenario: 抓取单个文档页面
- **WHEN** 用户提供一个技术文档URL(如 https://pandas.pydata.org/docs/user_guide/10min.html)
- **THEN** 系统调用Firecrawl API抓取该页面
- **AND** 将页面内容转换为Markdown格式
- **AND** 提取页面中的相关链接列表

#### Scenario: 抓取失败处理
- **WHEN** Firecrawl API调用失败或超时
- **THEN** 系统显示友好的错误提示
- **AND** 提供重试选项
- **AND** 提供手动输入文档内容的备选方案

#### Scenario: 内容缓存
- **WHEN** 用户请求抓取已经抓取过的URL
- **THEN** 系统从本地缓存返回内容
- **AND** 提供刷新缓存的选项

---

### Requirement: Learning Plan Generation

系统 SHALL 能够根据抓取的文档内容自动生成学习计划。

#### Scenario: 生成学习计划
- **GIVEN** 系统已成功抓取文档内容
- **WHEN** 用户请求生成学习计划
- **THEN** 系统分析文档结构和内容
- **AND** 提取关键概念和知识点
- **AND** 按照逻辑顺序组织学习路径
- **AND** 为每个知识点标注难度级别

#### Scenario: 多页面学习计划
- **GIVEN** 文档页面包含相关链接(如目录页)
- **WHEN** 用户选择多个相关页面
- **THEN** 系统生成涵盖所有选中页面的综合学习计划
- **AND** 按照依赖关系排序学习顺序

---

### Requirement: Interactive Teaching

系统 SHALL 通过对话式交互引导用户分步学习。

#### Scenario: 分步教学
- **GIVEN** 用户已开始学习某个知识点
- **WHEN** 用户进入教学会话
- **THEN** 系统按照学习计划逐步讲解内容
- **AND** 提供相关代码示例
- **AND** 解释代码的作用和运行结果

#### Scenario: 问答交互
- **GIVEN** 用户正在学习某个知识点
- **WHEN** 用户提出问题
- **THEN** 系统基于当前学习内容和上下文回答问题
- **AND** 如果问题超出当前知识点范围，提示后续会学到

#### Scenario: 流式响应
- **WHEN** 系统生成教学内容
- **THEN** 使用SSE流式输出响应
- **AND** 用户可以实时看到内容生成过程

---

### Requirement: Progress Tracking

系统 SHALL 持久化保存用户的学习进度。

#### Scenario: 记录学习进度
- **WHEN** 用户完成一个知识点的学习
- **THEN** 系统标记该知识点为已完成
- **AND** 记录完成时间
- **AND** 更新整体学习进度百分比

#### Scenario: 恢复学习会话
- **WHEN** 用户返回应用继续学习
- **THEN** 系统自动加载之前的学习进度
- **AND** 从上次停止的位置继续
- **AND** 显示已完成和待学习的内容

#### Scenario: 进度可视化
- **WHEN** 用户查看学习进度
- **THEN** 系统显示进度仪表板
- **AND** 展示已完成/进行中/待学习的知识点列表
- **AND** 显示总学习时间统计

---

### Requirement: Quiz and Assessment

系统 SHALL 提供测试功能验证用户学习效果。

#### Scenario: 生成测试题目
- **GIVEN** 用户完成一组知识点学习
- **WHEN** 用户请求测试
- **THEN** 系统根据已学内容生成测试题
- **AND** 支持选择题、填空题、代码理解题

#### Scenario: 答题评估
- **WHEN** 用户提交测试答案
- **THEN** 系统评估答案正确性
- **AND** 提供详细解析
- **AND** 关联相关知识点便于回顾

#### Scenario: 薄弱点识别
- **GIVEN** 用户完成多次测试
- **WHEN** 系统分析测试结果
- **THEN** 识别用户的薄弱知识点
- **AND** 建议重点复习内容

---

### Requirement: Web Interface

系统 SHALL 提供直观易用的Web用户界面。

#### Scenario: 文档输入
- **WHEN** 用户访问应用首页
- **THEN** 显示URL输入框
- **AND** 支持输入单个或多个文档URL
- **AND** 提供常用技术文档快捷入口

#### Scenario: 学习聊天界面
- **WHEN** 用户进入学习会话
- **THEN** 显示聊天式对话界面
- **AND** 支持Markdown渲染
- **AND** 支持代码高亮显示
- **AND** 提供快捷操作按钮(下一步、测试、跳过等)

#### Scenario: 响应式设计
- **WHEN** 用户在不同设备访问应用
- **THEN** 界面自适应屏幕尺寸
- **AND** 在移动端保持可用性
