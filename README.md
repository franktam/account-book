# 记账工具 — 项目初始化文档

> Python + Streamlit + SQLite3 本地记账 Web 工具。单文件运行，浏览器访问。

---

## 1. 文件结构（模块化）

```
记账工具/
├── app.py                  # 主入口（侧边栏导航 + 页面路由）
├── database.py             # 数据库层（所有 SQL 操作封装在此）
├── pages/
│   ├── __init__.py         # 包声明（空文件）
│   ├── page_add.py         # 页面：添加账目
│   ├── page_list.py        # 页面：查看列表
│   ├── page_delete.py      # 页面：删除账目
│   └── page_stats.py       # 页面：分类统计
├── records.db              # SQLite 数据库文件（首次运行自动创建）
├── requirements.txt        # Python 依赖
└── README.md               # 本文件
```

> **规则：** `pages/` 下每个文件只提供一个 `show()` 函数，由 `app.py` 负责导入和调用。所有 SQL 操作统一放在 `database.py`，页面模块不直接写 SQL。

---

## 2. 数据库设计

**表名：** `expenses`

| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER PRIMARY KEY AUTOINCREMENT | 自增 ID（删除时用） |
| amount | REAL NOT NULL | 金额（正数） |
| category | TEXT NOT NULL | 分类名称 |
| date | TEXT NOT NULL | 日期（格式：YYYY-MM-DD） |
| note | TEXT | 备注（可为空） |

**预设 6 个分类：** `餐饮` `交通` `购物` `娱乐` `居住` `其他`

---

## 3. 各模块职责

### 3.1 database.py — 数据层（纯 Python，不依赖 Streamlit）

| 函数 | 说明 |
|------|------|
| `init_db()` | 建表（表不存在时自动创建） |
| `add_expense(amount, category, date, note)` | 插入一条账目 |
| `get_expenses(month=None, categories=None)` | 查询账目，支持按月份 / 分类筛选 |
| `delete_expense(id)` | 按 ID 删除一条账目 |
| `get_stats(start_date, end_date)` | 按日期范围统计各分类的笔数、金额、占比 |
| `get_all_months()` | 获取数据库中已有月份列表（供筛选下拉使用） |

### 3.2 app.py — 主入口

- 侧边栏 `selectbox` 导航（添加 / 查看 / 删除 / 统计）
- 启动时调用 `database.init_db()` 确保表已创建
- 根据用户选择 `import` 对应模块并调用 `show()`

### 3.3 pages/page_add.py — 添加账目

- 金额输入：`st.number_input`
- 分类选择：`st.selectbox`（6 个预设）
- 日期选择：`st.date_input`（默认当天）
- 备注输入：`st.text_input`
- 提交按钮 → 写入数据库 → green success 提示

### 3.4 pages/page_list.py — 查看列表

- 月份筛选：`st.selectbox`（从数据库动态获取）
- 分类筛选：`st.multiselect`（多选）
- 结果展示：`st.dataframe` 表格
- 底部显示"合计金额"

### 3.5 pages/page_delete.py — 删除账目

- 先展示全部账目列表（便于查看 ID）
- 输入要删除的 ID：`st.number_input`
- 点击删除 → `st.session_state` 二次确认 → 执行删除

### 3.6 pages/page_stats.py — 分类统计

- 日期范围选择：`st.date_input`
- 柱状图：Plotly 交互图表（各分类金额）
- 汇总表：`st.dataframe`（分类 / 笔数 / 金额 / 占比%）

---

## 4. 依赖清单（requirements.txt）

```
streamlit
plotly
pandas
```

> SQLite3 是 Python 内置模块，无需额外安装。

---

## 5. 运行方式

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 启动应用
streamlit run app.py
```

浏览器自动打开 `http://localhost:8501`

---

## 6. 实现顺序（按此依次开发）

| 步骤 | 文件 | 内容 |
|------|------|------|
| 1 | `requirements.txt` | 声明依赖 |
| 2 | `database.py` | 数据库层（所有 SQL 函数） |
| 3 | `pages/__init__.py` | 空文件，声明包 |
| 4 | `pages/page_add.py` | 添加账目页面 |
| 5 | `pages/page_list.py` | 查看列表页面 |
| 6 | `pages/page_delete.py` | 删除账目页面 |
| 7 | `pages/page_stats.py` | 分类统计页面 |
| 8 | `app.py` | 主入口，组装所有页面 |
| 9 | 运行测试 | `streamlit run app.py` |

---

## 7. 关键决策

| 决策点 | 选择 | 理由 |
|--------|------|------|
| 图表库 | Plotly | 交互性强，比内置 bar_chart 好看 |
| 数据处理 | pandas DataFrame | 统计 / 展示方便 |
| 删除确认 | `st.session_state` 二次确认 | 防止误删 |
| 日期存储 | 字符串 `YYYY-MM-DD` | 查询时直接字符串比较即可 |
| 金额类型 | REAL（浮点数） | 个人记账够用，无需整数分 |
