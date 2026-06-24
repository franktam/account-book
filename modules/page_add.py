"""
page_add.py — 添加账目页面
"""

import streamlit as st
from datetime import date
import database


def show():
    st.header("添加账目")

    col1, col2 = st.columns(2)

    with col1:
        amount = st.number_input("金额（元）", min_value=0.0, step=0.01, format="%.2f", value=0.0)

    with col2:
        category = st.selectbox("分类", database.CATEGORIES)

    col3, col4 = st.columns(2)

    with col3:
        entry_date = st.date_input("日期", value=date.today())

    with col4:
        note = st.text_input("备注（可选）", placeholder="例如：午餐外卖")

    if st.button("添加", type="primary", use_container_width=True):
        if amount is None or amount <= 0:
            st.error("请输入大于 0 的金额")
        else:
            new_id = database.add_expense(
                amount=amount,
                category=category,
                date=entry_date.strftime("%Y-%m-%d"),
                note=note if note else "",
            )
            st.success(f"添加成功！记录 ID：{new_id}")
            st.balloons()
