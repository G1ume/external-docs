# Sphinx 文档构建器配置文件
#
# 完整参考：https://www.sphinx-doc.org/en/master/usage/configuration.html

import os
import sys
from datetime import datetime

# -- 项目信息 ------------------------------------------------------------------

project = "我的知识库"
copyright = f"{datetime.now().year}, hickory"
author = "hickory"

# -- 通用配置 ------------------------------------------------------------------

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.intersphinx",
    "sphinx.ext.mathjax",
    "sphinx.ext.viewcode",
    "sphinx.ext.todo",
    "myst_parser",  # 通过 MyST 支持 Markdown
]

templates_path = ["_templates"]
exclude_patterns = ["_build", ".venv", "Thumbs.db", ".DS_Store"]

# 源文件后缀
source_suffix = {
    ".rst": "restructuredtext",
    ".md": "markdown",
}

# 默认语言
language = "zh_CN"

# -- HTML 输出配置 -------------------------------------------------------------

html_theme = "furo"
html_static_path = ["_static"]
html_title = "HickoryZ的知识库"
html_search_language = "zh"

# 主题选项
html_theme_options = {
    "source_repository": "",
    "source_branch": "main",
    "source_directory": "",
    "light_css_variables": {
        "color-brand-primary": "#2563eb",
        "color-brand-content": "#2563eb",
    },
    "dark_css_variables": {
        "color-brand-primary": "#60a5fa",
        "color-brand-content": "#60a5fa",
    },
}

# -- Intersphinx 跨项目引用 ----------------------------------------------------

intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
    "sphinx": ("https://www.sphinx-doc.org/en/master/", None),
}

# -- 待办事项扩展 --------------------------------------------------------------

todo_include_todos = True
