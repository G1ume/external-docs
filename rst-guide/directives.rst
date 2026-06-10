常用指令参考
=============

指令（Directive）是 rST 的扩展机制，通过 ``.. 指令名::`` 的格式调用，实现比基础语法更丰富的排版功能。
本文汇总日常写作中最实用的指令。


指令通用语法
------------

所有指令遵循相同的结构::

   .. 指令名:: 参数
      :选项1: 值
      :选项2: 值

      指令内容（正文）

规则：

- 指令名后跟参数（可选）
- 选项以 ``:选项名:`` 格式，紧跟指令声明行
- 正文与选项之间有空行，正文需缩进
- 部分指令无正文，仅有选项


提示与警告（Admonitions）
-------------------------

Sphinx 提供了一系列语义化的提示框，用于标注重要信息。

note（注意）
~~~~~~~~~~~~

::

   .. note::

      这是一条普通提示。

渲染结果：

.. note::

   这是一条普通提示。

tip（技巧）
~~~~~~~~~~~

::

   .. tip::

      这是一个实用技巧。

渲染结果：

.. tip::

   这是一个实用技巧。

warning（警告）
~~~~~~~~~~~~~~~

::

   .. warning::

      请注意潜在风险。

渲染结果：

.. warning::

   请注意潜在风险。

danger（危险）
~~~~~~~~~~~~~~

::

   .. danger::

      此操作不可逆，请谨慎操作。

渲染结果：

.. danger::

   此操作不可逆，请谨慎操作。

important（重要）
~~~~~~~~~~~~~~~~~

::

   .. important::

      这是重要信息。

渲染结果：

.. important::

   这是重要信息。

seealso（参见）
~~~~~~~~~~~~~~~

::

   .. seealso::

      更多细节请参考官方文档。

渲染结果：

.. seealso::

   更多细节请参考官方文档。

自定义标题的提示框
~~~~~~~~~~~~~~~~~~

使用 ``admonition`` 指令可以自定义标题::

   .. admonition:: 自定义标题

      正文内容。


目录树（toctree）
-----------------

``toctree`` 是 Sphinx 的核心指令，用于构建文档层级导航::

   .. toctree::
      :maxdepth: 2
      :caption: 章节标题
      :numbered:
      :hidden:

      intro
      chapter1/index
      chapter2/index

选项说明：

- ``:maxdepth:`` —— 目录展示的最大层级深度
- ``:caption:`` —— 目录的标题
- ``:numbered:`` —— 自动为条目添加编号
- ``:hidden:`` —— 只生成导航结构，不在页面内显示目录
- ``:glob:`` —— 启用通配符匹配（如 ``chapter*``）

.. tip::

   每个被引用的文档自身也可以包含 ``toctree``，从而构建多层级的文档树。


代码展示
--------

code-block
~~~~~~~~~~

带语法高亮的代码块（Sphinx 内置，基于 Pygments）::

   .. code-block:: python
      :linenos:
      :emphasize-lines: 2,4
      :caption: example.py
      :name: code-example

      def greet(name: str) -> str:
          message = f"Hello, {name}!"
          print(message)
          return message

支持的语言列表（部分）：

``python``、``javascript``、``typescript``、``rust``、``go``、``java``、
``c``、``cpp``、``bash``、``sql``、``json``、``yaml``、``toml``、
``html``、``css``、``dockerfile``、``nginx``、``ini``、``diff``

literalinclude
~~~~~~~~~~~~~~

直接引用外部源代码文件::

   .. literalinclude:: example.py
      :language: python
      :lines: 1-10
      :emphasize-lines: 3
      :linenos:

选项说明：

- ``:language:`` —— 指定高亮语言
- ``:lines:`` —— 只显示指定行范围（如 ``1-10``、``1,3,5-8``）
- ``:start-after:`` / ``:end-before:`` —— 按标记截取内容
- ``:dedent:`` —— 去除公共缩进


版本标记
--------

versionadded
~~~~~~~~~~~~

标记功能新增的版本::

   .. versionadded:: 2.1

      新增了 ``timeout`` 参数。

渲染结果：

.. versionadded:: 2.1

   新增了 ``timeout`` 参数。

versionchanged
~~~~~~~~~~~~~~

标记功能变更的版本::

   .. versionchanged:: 3.0

      返回值从字符串改为字典。

deprecated
~~~~~~~~~~

标记已废弃的功能::

   .. deprecated:: 3.2

      请使用 ``new_function()`` 替代。


待办事项（todo）
----------------

需要先在 ``conf.py`` 中启用 ``sphinx.ext.todo`` 扩展::

   extensions = ["sphinx.ext.todo"]
   todo_include_todos = True

在文档中标记待办::

   .. todo::

      完善这一章节的内容。

渲染结果：

.. todo::

   完善这一章节的内容。


数学公式
--------

行内公式
~~~~~~~~

使用 ``:math:`` 角色::

   勾股定理：:math:`a^2 + b^2 = c^2`

渲染结果：勾股定理：:math:`a^2 + b^2 = c^2`

块级公式
~~~~~~~~

使用 ``math`` 指令::

   .. math::

      E = mc^2

      \int_0^\infty e^{-x^2} dx = \frac{\sqrt{\pi}}{2}

渲染结果：

.. math::

   E = mc^2

   \int_0^\infty e^{-x^2} dx = \frac{\sqrt{\pi}}{2}

带编号的公式::

   .. math::
      :label: euler

      e^{i\pi} + 1 = 0

引用公式时使用 ``:eq:`euler``` 即可自动生成链接。


选项卡与折叠
------------

Sphinx 原生不支持选项卡，可通过第三方扩展 `sphinx-design`_ 实现::

   pip install sphinx-design

在 ``conf.py`` 中添加::

   extensions = ["sphinx_design"]

使用选项卡::

   .. tab-set::

      .. tab-item:: Python

         .. code-block:: python

            print("Hello")

      .. tab-item:: JavaScript

         .. code-block:: javascript

            console.log("Hello");

.. _sphinx-design: https://sphinx-design.readthedocs.io


文档元数据
----------

topic
~~~~~

定义一个独立的主题区块::

   .. topic:: 摘要

      本文档介绍了 rST 的常用指令……

rubric
~~~~~~

添加一个不出现在目录中的小标题::

   .. rubric:: 附加说明

contents（本页目录）
~~~~~~~~~~~~~~~~~~~~

在页面内生成局部目录::

   .. contents:: 本页目录
      :local:
      :depth: 2
      :backlinks: top

选项说明：

- ``:local:`` —— 只列出当前位置以下的章节
- ``:depth:`` —— 最大层级
- ``:backlinks: top`` —— 在章节末尾添加返回顶部的链接


索引与标签
----------

index
~~~~~

添加索引条目::

   .. index:: reStructuredText

   .. index::
      single: Python; 安装
      pair: Sphinx; 配置

glossary
~~~~~~~~

定义术语表，可被 ``:term:`` 角色引用::

   .. glossary::

      rST
         reStructuredText 的缩写，一种轻量级标记语言。

      Sphinx
         Python 官方文档使用的文档构建工具。

在正文中引用::

   参见 :term:`rST` 和 :term:`Sphinx`。


容器与排版
----------

container
~~~~~~~~~

添加一个带 CSS 类的容器，用于自定义样式::

   .. container:: custom-class

      容器内的内容。

sidebar
~~~~~~~

侧边栏，适合放置补充说明::

   .. sidebar:: 旁注

      这是一条补充说明。

parsed-literal
~~~~~~~~~~~~~~

允许使用内联标记的字面块::

   .. parsed-literal::

      **粗体** 和 ``代码`` 在字面块中也会生效。
