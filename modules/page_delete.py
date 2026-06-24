"""
page_delete.py — 删除账目页面
"""

import streamlit as st
import pandas as pd
import database


def show():
    st.header("删除账目")

    # 获取全部账目
    expenses = database.get_expenses()
    if not expenses:
        st.info("暂无账目记录")
        return

    # 展示列表
    st.subheader("当前账目列表")
    df = pd.DataFrame(expenses)
    df = df[["id", "date", "category", "amount", "note"]]
    df.columns = ["ID", "日期", "分类", "金额", "备注"]
    df["金额"] = df["金额"].apply(lambda x: f"¥{x:.2f}")

    st.dataframe(df, use_container_width=True, hide_index=True)

    # 删除
    st.subheader("删除操作")
    delete_id = st.number_input("输入要删除的账目 ID", min_value=1, step=1, value=1)

    # 二次确认
    if "confirm_delete" not in st.session_state:
        st.session_state.confirm_delete = False

    if st.button("删除", type="primary"):
        if delete_id <= 0:
            st.error("请输入有效的 ID")
        else:
            st.session_state.confirm_delete = True
            st.session_state.pending_delete_id = delete_id

    if st.session_state.confirm_delete:
        target_id = st.session_state.pending_delete_id
        st.warning(f"确认删除 ID 为 **{target_id}** 的账目吗？此操作不可撤销。")

        col1, col2 = st.columns(2)
        with col1:
            if st.button("确认删除", type="primary"):
                success = database.delete_expense(target_id)
                if success:
                    st.success(f"已删除 ID 为 {target_id} 的账目")
                    st.session_state.confirm_delete = False
                    st.rerun()
                else:
                    st.error(f"未找到 ID 为 {target_id} 的账目")
                    st.session_state.confirm_delete = False

        with col2:
            if st.button("取消", type="secondary"):
                st.session_state.confirm_delete = False
                st.rerun()
