# min_agent —— 订单与物流查询助手（最小化 AI Agent 示例）

一个基于大模型 Function Calling 的极简 ReAct 风格 Agent 演示项目：模型根据用户意图自主判断是否调用工具、调用哪个工具，并把工具返回的结果整理成自然语言回答。项目内置两个模拟查询工具，适合用于学习 Agent 的消息循环、工具调用与上下文记忆机制。

## 功能特性

- **自主工具调用**：模型依据系统提示词和工具定义，自动选择 `get_order` / `get_logistics` 工具。
- **多轮决策循环**：支持“订单号 → 查快递单号 → 查物流”的链式工具调用，最多执行 `MAX_STEPS` 轮，防止无限调用。
- **上下文记忆**：维护对话历史，支持“刚才的订单”“这个订单”等指代词的连续提问。
- **记忆清空**：对话中输入 `clear` 即可重置上下文（保留系统提示词）。
- **异常处理**：对模型超时、网络错误、鉴权失败、限流、工具不存在、参数 JSON 解析失败、参数类型错误等情况做了兜底处理，返回结构化错误信息而非直接崩溃。
- **模拟数据**：订单与物流数据保存在内存字典中，不依赖真实后端服务，便于本地调试和演示。

## 项目结构


## 环境要求

- Python 3.10 及以上（项目虚拟环境使用 Python 3.14）
- 一个 DeepSeek API Key（在 DeepSeek 开放平台申请）
- 可访问 DeepSeek API 的网络环境

## 快速开始

### 1. 创建并激活虚拟环境

Windows（PowerShell）：

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
DEEPSEEK_API_KEY=你的 DeepSeek API Key
BASE_URL = "https://api.deepseek.com"   # 模型接口地址
MODEL_NAME = "deepseek-flash"           # 模型名称（须支持 Function Calling）
MAX_STEPS = 5                          # 单次任务最大决策轮数
