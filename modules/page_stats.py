"""
page_stats.py — 分类统计页面
"""

import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date
import database


def show():
    st.header("分类统计")

    # 日期范围
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("开始日期", value=date.today().replace(day=1))
    with col2:
        end_date = st.date_input("结束日期", value=date.today())

    if st.button("查询统计", type="primary"):
        start_str = start_date.strftime("%Y-%m-%d")
        end_str = end_date.strftime("%Y-%m-%d")

        stats = database.get_stats(start_str, end_str)

        if not stats:
            st.info("该时间段内暂无账目记录")
            return

        # 柱状图
        fig = px.bar(
            stats,
            x="category",
            y="total",
            color="category",
            text="total",
            labels={"category": "分类", "total": "金额（元）"},
            title=f"各分类支出统计（{start_str} ~ {end_str}）",
            color_discrete_sequence=px.colors.qualitative.Pastel,
        )
        fig.update_traces(texttemplate="¥%{text:.2f}", textposition="outside")
        fig.update_layout(
            showlegend=False,
            xaxis_title="",
            yaxis_title="金额（元）",
        )
        st.plotly_chart(fig, use_container_width=True)

        # 汇总表
        st.subheader("统计汇总")

        df = pd.DataFrame(stats)
        df.columns = ["分类", "笔数", "金额合计", "占比(%)"]
        df["金额合计"] = df["金额合计"].apply(lambda x: f"¥{x:.2f}")
        df["占比(%)"] = df["占比(%)"].apply(lambda x: f"{x}%")

        # 合计行（直接基于已有 stats 计算）
        total_sum = sum(r["total"] for r in stats)
        total_count = sum(r["count"] for r in stats)

        df.loc[len(df)] = ["合计", total_count, f"¥{total_sum:.2f}", "100%"]

        st.dataframe(df, use_container_width=True, hide_index=True)
