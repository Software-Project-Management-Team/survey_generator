# 综述论文自动生成工具 (Survey Generator)

> 南开大学软件学院 · 软件项目管理课程 · 第19题

基于 **LangGraph (ReAct)** + **Kotaemon (RAG)** + **LLM** 的智能综述论文自动生成系统。  
用户输入研究主题，系统自动检索论文、解析入库、生成多章节综述，支持 Markdown / PDF / Word 三格式导出。

---

## 系统架构

```
用户输入 → ReAct 规划层 (LangGraph) → 工具调用
                                        ├── 论文检索 (arXiv / S2)
                                        ├── PDF 下载与解析
                                        └── RAG 检索 (Kotaemon)
                                              ↓
                                       综述生成 (LLM)
                                              ↓
                                  Markdown / PDF / Word 输出
```

## 项目结构

```
survey_generator/
├── shared/          # 全局共享层：Pydantic 数据结构 + 路径配置（成员 A 维护）
├── core/            # 成员 A：LangGraph 核心图编排
├── rag/             # 成员 B：RAG 检索引擎（ChromaDB + BM25 混合检索）
├── fetcher/         # 成员 C：论文检索与 PDF 下载
├── parser/          # 成员 D：文档解析与向量化入库
├── generator/       # 成员 E：综述生成模块 + Prompt 工程
├── ui/              # 成员 F：Gradio 用户界面与系统集成
├── data/            # 运行时数据（gitignore：pdfs/, *.db）
├── config/          # 配置文件（kotaemon.yaml 等）
├── tests/           # 测试脚本
├── main.py          # 程序唯一入口
└── requirements.txt
```

## 快速开始

```bash
# 1. 克隆仓库
git clone https://github.com/<your-org>/survey_generator.git
cd survey_generator

# 2. 创建虚拟环境并安装依赖
python -m venv .venv
.venv\Scripts\activate      # Windows
pip install -r requirements.txt

# 3. 配置 API Key（复制模板后填写）
copy .env.example .env
# 编辑 .env，填入 OPENAI_API_KEY 或 DEEPSEEK_API_KEY

# 4. 启动应用
python main.py
```

## 成员分工

| 成员 | 负责模块 | 核心产出 |
|------|---------|---------|
| A | `core/` - LangGraph 图编排 | `graph.py`, `state.py`, `tools.py` |
| B | `rag/` - RAG 检索引擎 | `rag_engine.py`, `retriever_test.py` |
| C | `fetcher/` - 论文检索下载 | `paper_fetcher.py`, `downloader.py` |
| D | `parser/` - 文档解析向量化 | `pdf_parser.py`, `text_chunker.py`, `embedder.py` |
| E | `generator/` - 综述生成 | `prompts.py`, `generator.py`, `citation_checker.py` |
| F | `ui/` - 界面与集成 | `app.py`, `pipeline.py`, `exporter.py` |

## 核心依赖链

**数据获取 (C) → 数据处理 (D) → 知识入库 (B) → 智能规划 (A) + 内容生成 (E) → 界面集成 (F)**

## 环境要求

- Python ≥ 3.10
- 约 4 GB 磁盘空间（模型缓存 + PDF 数据）
- 有效的 DeepSeek / OpenAI API Key

---

*如需修改 `shared/` 下的公共接口，请先在群里知会所有成员。*
