"""
database.py — 记账工具数据层
所有 SQL 操作封装在此，不依赖 Streamlit
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "records.db")

# 预设6个分类
CATEGORIES = ["餐饮", "交通", "购物", "娱乐", "居住", "其他"]


def _connect():
    """获取数据库连接"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """建表（表不存在时自动创建）"""
    conn = _connect()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            amount   REAL    NOT NULL,
            category TEXT    NOT NULL,
            date     TEXT    NOT NULL,
            note     TEXT
        )
    """)
    conn.commit()
    conn.close()


def add_expense(amount, category, date, note):
    """插入一条账目，返回新记录的 id"""
    conn = _connect()
    cur = conn.execute(
        "INSERT INTO expenses (amount, category, date, note) VALUES (?, ?, ?, ?)",
        (amount, category, date, note),
    )
    conn.commit()
    new_id = cur.lastrowid
    conn.close()
    return new_id


def get_expenses(month=None, categories=None):
    """
    查询账目列表
    month:      'YYYY-MM' 字符串，按月份筛选（可选）
    categories: 分类名列表，按分类筛选（可选），空列表/None 表示全选
    """
    conn = _connect()
    sql = "SELECT * FROM expenses WHERE 1=1"
    params = []

    if month:
        sql += " AND date LIKE ?"
        params.append(f"{month}%")

    if categories:
        placeholders = ",".join(["?"] * len(categories))
        sql += f" AND category IN ({placeholders})"
        params.extend(categories)

    sql += " ORDER BY date DESC, id DESC"
    rows = conn.execute(sql, params).fetchall()
    conn.close()

    # 转为 dict 列表方便 streamlit 使用
    return [dict(r) for r in rows]


def delete_expense(expense_id):
    """按 ID 删除一条账目，返回 True 表示删除成功，False 表示 ID 不存在"""
    conn = _connect()
    cur = conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    deleted = cur.rowcount > 0
    conn.close()
    return deleted


def get_stats(start_date, end_date):
    """
    按日期范围统计各分类的笔数、金额合计、占比
    返回 list[dict]，按金额降序排列
    """
    conn = _connect()
    rows = conn.execute(
        """
        SELECT category,
               COUNT(*)   AS count,
               SUM(amount) AS total
        FROM expenses
        WHERE date >= ? AND date <= ?
        GROUP BY category
        ORDER BY total DESC
        """,
        (start_date, end_date),
    ).fetchall()
    conn.close()

    grand_total = sum(r["total"] for r in rows) if rows else 0
    result = []
    for r in rows:
        pct = round(r["total"] / grand_total * 100, 1) if grand_total > 0 else 0.0
        result.append({
            "category": r["category"],
            "count": r["count"],
            "total": r["total"],
            "percent": pct,
        })
    return result


def get_all_months():
    """获取数据库中所有已有月份（YYYY-MM），按时间倒序"""
    conn = _connect()
    rows = conn.execute(
        "SELECT DISTINCT substr(date,1,7) AS month FROM expenses ORDER BY month DESC"
    ).fetchall()
    conn.close()
    return [r["month"] for r in rows]
