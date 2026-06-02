# 股票分析工具

## 技术栈

| 组件 | 工具 | 说明 |
|------|------|------|
| 本地LLM | Ollama | 支持通义/Qwen、GLM 等模型 |
| 行情数据 | AKShare | 免费、开源、国内股票数据 |
| 知识库 | Obsidian | 笔记和分析报告存储 |

## 安装步骤

### 1. 安装 Ollama

```bash
# 下载安装 https://ollama.com/download
ollama --version
```

### 2. 下载模型

```bash
ollama pull qwen2.5
```

### 3. 安装 Python 依赖

```bash
cd D:\project\cc-p\stock-analysis
pip install -r requirements.txt
```

## 目录结构

```
stock-analysis/
├── scripts/
│   ├── fetch_data.py
│   ├── analyze.py
│   └── report.py
└── requirements.txt
```