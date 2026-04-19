"""
程序唯一入口
运行方式：python main.py
维护人：成员 F（UI 与集成）/ 成员 A（LangGraph 编排）
"""

import sys
from pathlib import Path

# 将项目根目录加入 sys.path，确保跨模块导入正常
sys.path.insert(0, str(Path(__file__).resolve().parent))


def main():
    """启动 Gradio Web 界面"""
    try:
        from ui.app import launch_app
        launch_app()
    except ImportError as e:
        print(f"[ERROR] 无法启动界面，请先安装依赖：pip install -r requirements.txt\n{e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
