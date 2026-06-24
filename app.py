"""
app.py — 记账工具主入口
Streamlit 侧边栏导航，路由到各功能页面
"""

import streamlit as st
import database

# ----------------------------------------------------------------
# 页面配置
# ----------------------------------------------------------------
st.set_page_config(
    page_title="我的记账本",
    page_icon="💰",
    layout="wide",
)

# ----------------------------------------------------------------
# 初始化数据库
# ----------------------------------------------------------------
database.init_db()

# ----------------------------------------------------------------
# 侧边栏导航
# ----------------------------------------------------------------
st.sidebar.title("💰 记账本")

page = st.sidebar.selectbox(
    "选择功能",
    ["添加账目", "查看列表", "删除账目", "分类统计"],
)

st.sidebar.markdown("---")
st.sidebar.caption("Python + Streamlit + SQLite3")

# ----------------------------------------------------------------
# 路由到对应页面
# ----------------------------------------------------------------
if page == "添加账目":
    from modules import page_add
    page_add.show()

elif page == "查看列表":
    from modules import page_list
    page_list.show()

elif page == "删除账目":
    from modules import page_delete
    page_delete.show()

elif page == "分类统计":
    from modules import page_stats
    page_stats.show()
