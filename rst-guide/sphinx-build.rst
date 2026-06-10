Sphinx 构建参考
================

Sphinx 是 Python 生态中最主流的文档构建工具，将 rST/Markdown 源文件转换为 HTML、PDF、EPUB 等格式。
本文介绍 Sphinx 项目的配置、构建命令和部署方式。


快速开始
--------

安装
~~~~

.. code-block:: bash

   # 基础安装
   pip install sphinx

   # 安装常用主题和扩展
   pip install furo myst-parser sphinx-design

   # 或一次性安装推荐依赖
   pip install -r requirements.txt

创建项目
~~~~~~~~

.. code-block:: bash

   # 交互式创建（会询问项目名、作者、语言等）
   sphinx-quickstart

   # 也可以直接在已有目录中手动创建 conf.py 和 index.rst

构建文档
~~~~~~~~

.. code-block:: bash

   # 构建 HTML
   make html

   # 或直接用 sphinx-build
   sphinx-build -b html . _build/html

   # 清理并重新构建
   make clean && make html

   # 构建其他格式
   make latex    # LaTeX（可进一步生成 PDF）
   make epub     # EPUB 电子书
   make linkcheck  # 检查链接有效性


项目结构
--------

一个典型的 Sphinx 项目结构::

   docs/
   ├── conf.py              # Sphinx 配置文件
   ├── index.rst            # 首页（根目录树）
   ├── Makefile             # 构建命令入口
   ├── requirements.txt     # Python 依赖
   ├── _static/             # 静态资源（CSS、JS、图片）
   ├── _templates/          # 自定义 Jinja2 模板
   ├── _build/              # 构建输出（应加入 .gitignore）
   ├── chapter1/
   │   ├── index.rst
   │   └── details.rst
   └── chapter2/
       └── index.rst

关键规则：

- 每个目录需要一个 ``index.rst`` 作为该目录的入口
- 下划线开头的目录被视为特殊目录（如 ``_static``、``_build``、``_templates``）
- 被 ``toctree`` 引用的文档不需要自己的 ``toctree`` （除非要构建子导航）


conf.py 配置详解
----------------

项目信息
~~~~~~~~

.. code-block:: python

   project = "我的知识库"       # 项目名称
   copyright = "2024, 作者名"    # 版权信息
   author = "作者名"            # 作者
   release = "1.0"              # 版本号
   version = "1.0"              # 简短版本号

通用配置
~~~~~~~~

.. code-block:: python

   # 扩展列表
   extensions = [
       "sphinx.ext.autodoc",     # 自动从代码生成文档
       "sphinx.ext.intersphinx", # 跨项目引用
       "sphinx.ext.mathjax",     # 数学公式渲染
       "sphinx.ext.viewcode",    # 源代码链接
       "sphinx.ext.todo",        # 待办事项支持
       "sphinx.ext.napoleon",    # NumPy/Google 风格 docstring
       "myst_parser",            # Markdown 支持
       "sphinx_design",          # 选项卡、网格等 UI 组件
   ]

   # 源文件格式
   source_suffix = {
       ".rst": "restructuredtext",
       ".md": "markdown",
   }

   # 主文档（默认 index）
   master_doc = "index"

   # 排除的文件和目录
   exclude_patterns = ["_build", "Thumbs.db", ".DS_Store", "**/.git"]

   # 默认语言
   language = "zh_CN"

   # 启用待办事项显示
   todo_include_todos = True

HTML 输出配置
~~~~~~~~~~~~~

.. code-block:: python

   # 主题选择
   html_theme = "furo"         # 推荐：现代、响应式

   # 静态文件目录
   html_static_path = ["_static"]

   # 自定义 CSS（放在 _static/ 下）
   html_css_files = ["custom.css"]

   # HTML 标题
   html_title = "我的知识库"

   # 网站图标
   html_favicon = "_static/favicon.ico"
   html_logo = "_static/logo.png"

   # 主题选项
   html_theme_options = {
       "light_css_variables": {
           "color-brand-primary": "#2563eb",
       },
       "dark_css_variables": {
           "color-brand-primary": "#60a5fa",
       },
   }

常用主题对比：

.. list-table::
   :header-rows: 1
   :widths: 20 30 50

   * - 主题
     - 安装命令
     - 特点
   * - Furo
     - ``pip install furo``
     - 现代、深色模式、响应式，适合知识库
   * - Read the Docs
     - ``pip install sphinx-rtd-theme``
     - 经典风格，Read the Docs 默认主题
   * - PyData
     - ``pip install pydata-sphinx-theme``
     - NumPy/Pandas 风格，适合科学计算文档
   * - Book
     - ``pip install sphinx-book-theme``
     - 书籍风格，适合教程和教材

Intersphinx 跨项目引用
~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   intersphinx_mapping = {
       "python": ("https://docs.python.org/3", None),
       "sphinx": ("https://www.sphinx-doc.org/en/master/", None),
       "numpy": ("https://numpy.org/doc/stable/", None),
   }

配置后可在文档中引用外部对象::

   参见 :py:func:`python:print` 函数。
   参见 :py:class:`python:dict` 类型。


常用扩展
--------

autodoc（自动文档化）
~~~~~~~~~~~~~~~~~~~~~

从 Python 源代码的 docstring 自动生成文档::

   .. automodule:: mymodule
      :members:
      :undoc-members:
      :show-inheritance:

   .. autofunction:: mymodule.my_function

   .. autoclass:: mymodule.MyClass
      :members:
      :special-members: __init__

napoleon（docstring 格式）
~~~~~~~~~~~~~~~~~~~~~~~~~~

支持 Google 风格和 NumPy 风格的 docstring::

   # conf.py
   extensions = ["sphinx.ext.napoleon"]
   napoleon_google_docstring = True
   napoleon_numpy_docstring = True

Google 风格示例：

.. code-block:: python

   def calculate(a: int, b: int) -> int:
       """计算两个数的和。

       Args:
           a: 第一个数。
           b: 第二个数。

       Returns:
           两数之和。

       Raises:
           ValueError: 如果输入为负数。
       """
       return a + b

MyST（Markdown 支持）
~~~~~~~~~~~~~~~~~~~~~

允许在 Sphinx 项目中使用 ``.md`` 文件，支持 rST 指令::

   # conf.py
   extensions = ["myst_parser"]

Markdown 文件中使用 rST 指令：

.. code-block:: markdown

   ```{note}
   这是 MyST 中的提示框。
   ```

   ```{code-block} python
   print("Hello from Markdown!")
   ```

sphinx-design（UI 组件）
~~~~~~~~~~~~~~~~~~~~~~~~

提供选项卡、卡片、网格等组件::

   # conf.py
   extensions = ["sphinx_design"]


构建命令详解
------------

sphinx-build
~~~~~~~~~~~~

核心构建命令::

   sphinx-build [选项] <源目录> <输出目录> [文件名...]

常用选项：

- ``-b <构建器>`` —— 指定输出格式（html、latex、epub、linkcheck 等）
- ``-a`` —— 重新生成所有文件（忽略缓存）
- ``-E`` —— 不使用已保存的环境（强制完全重新读取）
- ``-n`` —— 严格模式，对所有缺失引用发出警告
- ``-W`` —— 将警告视为错误（CI 中常用）
- ``-v`` —— 详细输出（多次使用增加详细程度）
- ``-q`` —— 安静模式，只显示错误

.. code-block:: bash

   # 严格构建（CI 推荐）
   sphinx-build -b html -W --keep-going . _build/html

   # 只构建指定文件
   sphinx-build -b html . _build/html chapter1/index.rst

make 命令
~~~~~~~~~

Makefile 是对 ``sphinx-build`` 的封装::

   make html        # 构建 HTML
   make latex       # 构建 LaTeX
   make latexpdf    # 构建 LaTeX 并生成 PDF（需要 texlive）
   make epub        # 构建 EPUB
   make linkcheck   # 检查链接
   make clean       # 清除构建缓存
   make man         # 生成 man 手册页


实时预览
--------

方式一：sphinx-autobuild
~~~~~~~~~~~~~~~~~~~~~~~~

文件变更时自动重新构建并刷新浏览器::

   pip install sphinx-autobuild
   sphinx-autobuild . _build/html

默认在 ``http://localhost:8000`` 启动。

方式二：VS Code 扩展
~~~~~~~~~~~~~~~~~~~~

安装 `reStructuredText`_ 扩展，支持实时预览和语法检查。

.. _reStructuredText: https://marketplace.visualstudio.com/items?itemName=lextudio.restructuredtext


部署
----

Read the Docs
~~~~~~~~~~~~~

最流行的 Sphinx 文档托管平台：

1. 在项目中创建 ``.readthedocs.yaml``：

   .. code-block:: yaml

      version: 2

      build:
        os: ubuntu-22.04
        tools:
          python: "3.12"

      sphinx:
        configuration: conf.py

      python:
        install:
          - requirements: requirements.txt

2. 在 `Read the Docs`_ 注册并导入项目
3. 每次推送代码自动构建和部署

.. _Read the Docs: https://readthedocs.org

GitHub Pages
~~~~~~~~~~~~

使用 GitHub Actions 自动部署到 GitHub Pages：

.. code-block:: yaml
   :caption: .github/workflows/docs.yml

   name: Build and Deploy Docs

   on:
     push:
       branches: [main]

   jobs:
     docs:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v4

         - uses: actions/setup-python@v5
           with:
             python-version: "3.12"

         - name: Install dependencies
           run: pip install -r requirements.txt

         - name: Build docs
           run: sphinx-build -b html . _build/html

         - name: Deploy to GitHub Pages
           uses: peaceiris/actions-gh-pages@v4
           with:
             github_token: ${{ secrets.GITHUB_TOKEN }}
             publish_dir: ./_build/html


自定义样式
----------

在 ``_static/`` 目录下创建 ``custom.css``，并在 ``conf.py`` 中引用：

.. code-block:: python

   # conf.py
   html_css_files = ["custom.css"]

示例自定义样式：

.. code-block:: css
   :caption: _static/custom.css

   /* 修改正文最大宽度 */
   .body {
       max-width: 800px;
   }

   /* 自定义提示框颜色 */
   .admonition.note {
       border-left-color: #2563eb;
   }

   /* 代码块圆角 */
   pre {
       border-radius: 8px;
   }


排错指南
--------

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - 问题
     - 解决方案
   * - ``WARNING: document isn't included in any toctree``
     - 将文档添加到某个 ``toctree`` 指令中，或从 ``exclude_patterns`` 中排除
   * - ``WARNING: undefined label``
     - 检查 ``:ref:`` 引用的标签是否存在，标签名大小写敏感
   * - ``WARNING: duplicate label``
     - 同一标签在多个文档中出现，使用 ``:name:`` 改为唯一名称
   * - 构建后样式不更新
     - 执行 ``make clean && make html``，浏览器硬刷新（Ctrl+Shift+R）
   * - 中文搜索不可用
     - 确认 ``conf.py`` 中 ``language = "zh_CN"`` 和 ``html_search_language = "zh"``
   * - Markdown 文件未识别
     - 确认已安装 ``myst-parser`` 并在 ``extensions`` 中启用
   * - 图片不显示
     - 检查路径是否正确，推荐使用绝对路径（以 ``/`` 开头）
