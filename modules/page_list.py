"""
page_list.py — 查看账目列表页面
"""

import streamlit as st
import pandas as pd
import database


def show():
    st.header("查看账目列表")

    # 获取已有月份
    months = database.get_all_months()

    col1, col2 = st.columns(2)

    with col1:
        month_options = ["全部"] + months
        selected_month_display = st.selectbox("按月份筛选", month_options)
        selected_month = None if selected_month_display == "全部" else selected_month_display

    with col2:
        selected_categories = st.multiselect(
            "按分类筛选（可多选）",
            database.CATEGORIES,
            default=database.CATEGORIES,  # 默认全选
        )

    # 查询
    expenses = database.get_expenses(month=selected_month, categories=selected_categories)

    if not expenses:
        st.info("暂无账目记录，去添加一条吧！")
        return

    # 转为 DataFrame
    df = pd.DataFrame(expenses)

    # 调整列顺序和列名
    df = df[["id", "date", "category", "amount", "note"]]
    df.columns = ["ID", "日期", "分类", "金额", "备注"]
    df["金额"] = df["金额"].apply(lambda x: f"¥{x:.2f}")

    st.dataframe(df, use_container_width=True, hide_index=True)

    # 合计
    total = sum(e["amount"] for e in expenses)
    st.markdown(f"**共 {len(expenses)} 条记录，合计：¥{total:.2f}**")
