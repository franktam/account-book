# 记账工具 - 项目记忆

## 项目概述
Python + Streamlit + SQLite3 本地 Web 记账工具，6个预设分类（餐饮/交通/购物/娱乐/居住/其他）

## 技术约定
- 模块化拆分：app.py(主入口) + database.py(数据层) + pages/(4个页面模块)
- 图表库：Plotly；数据处理：pandas
- 日期存储格式：YYYY-MM-DD 字符串
- 删除二次确认：st.session_state

## 文件结构
- app.py — 主入口，侧边栏导航
- database.py — 所有 SQL 操作
- pages/page_add.py — 添加账目
- pages/page_list.py — 查看列表
- pages/page_delete.py — 删除账目
- pages/page_stats.py — 分类统计（柱状图+汇总表）
