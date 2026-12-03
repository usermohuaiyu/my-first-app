"""
第 3 步：一个**真的能用**的东西 —— Python 陪练（不需要 API key，不需要联网）

跑法：  streamlit run step3_app.py

它就是一个"有边界的 AI 聊天机器人"：
不是让你随便聊，而是「它出题 → 你答 → 它批改」。有边界，所以做得完、用得上。

这一版没有调用任何大模型，批改靠关键词。为什么？
先让「界面 + 状态 + 流程」跑通。这三件事跟 AI 一点关系都没有，却是你一定会卡住的地方。
第 4 步再把批改换成真模型 —— 你会发现只改了一个函数。

可改的地方（建议今天就改一个）：
  · 改页面标题：第 28 行  st.title(...)
  · 改那句说明文字：第 29 行  st.caption(...)
  · 改按钮上的字：第 97 行 / 第 125 行
  · 加题：编辑 questions.py
  · 改判分松紧：改判分松紧：第 111 行  passed = hit >= 1
"""

import random

import streamlit as st

from questions import QUESTIONS   # ← 题库在那个文件里

import sqlite3

st.set_page_config(page_title="Python 陪练", page_icon="🐍")
st.title("啵啵啵 Python 陪练")
st.caption("你哪是造物者难辞其咎的败笔, 你是芸芸众生望尘莫及的瑰丽")


# 判断评分函数
def judge(text, item):
    """把学生答案和题目的评分要点比一比。

    Args:
        text: 学生的答案，字符串
        item: 一道题的字典，必须含 "points" 键

    Returns:
        (命中的要点数, 总要点数)，两个整数
    """
    text = text.lower()
    hit = sum(
        1 for group in item["points"] # 遍历并返回1(如果判断条件成立)
        if any(word.lower() in text for word in group)
    )   # 判断同义词中是否有任意一个命中
    return hit, len(item["points"])

def save_attempt(question, answer, ok):
    """把一次答题写进 my.db 的 attempts 表

    Args:
    question: 题目原文
    answer: 用户写的内容
    ok: 是否通过（True/False，存进库时转成 1/0）
    """
    conn = sqlite3.connect("my.db")
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS attempts ("
                "id INTEGER PRIMARY KEY, question TEXT, answer TEXT,"
                " ok INTEGER, created_at TEXT)")
    c.execute("INSERT INTO attempts (question, answer, ok, created_at)"
                "VALUES (?,?,?,datetime('now','localtime'))",
                (question, answer, 1 if ok else 0),)
    conn.commit()   
    conn.close()

def load_stats():
    conn = sqlite3.connect("my.db")
    c = conn.cursor()
    total = c.execute("SELECT COUNT(*)FROM attempts").fetchone()[0]
    ok = c.execute("SELECT COUNT(*)FROM attempts WHERE ok=1").fetchone()[0]
    conn.close()
    return total, ok, (ok / total if total else 0)

def load_attempts(limit=20):
    conn = sqlite3.connect("my.db")
    c = conn.cursor()
    rows = c.execute(
        "SELECT question, answer, ok, created_at"
        " FROM attempts ORDER BY id DESC LIMIT ?", (limit,)
    ).fetchall()
    conn.close()
    return rows

def init_db():
    conn = sqlite3.connect("my.db")
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS attempts ("
              "id INTEGER PRIMARY KEY, question TEXT, answer TEXT,"
              " ok INTEGER, created_at TEXT)")
    conn.commit()
    conn.close()

init_db()  

# 网页名字与不同大小标题; 一个评分函数
# ============================================================
#  状态：所有"跨重跑要记住的东西"，一律放 session_state
# ============================================================
if "phase" not in st.session_state:
    st.session_state.phase = "asking"                 # asking（等作答）/ judged（已批改）
if "current" not in st.session_state:
    st.session_state.current = random.choice(QUESTIONS) # 保证每次交互题目字典不变
if "verdict" not in st.session_state:                    
    st.session_state.verdict = None                    # 用来放裁决信息
if "round" not in st.session_state:
    st.session_state.round = 0                        # 换一次数字 = 换一个新的空输入框

# 网页答完一题后需要保留存储的信息
# ============================================================
#  侧边栏：成绩单
# ============================================================

with st.sidebar:
    st.header("成绩单")

    data = load_stats()
    total = data[0]
    ok = data[1]

    col1, col2 = st.columns(2) # 把页面横向切成 n 列，返回一个列表
    col1.metric("答过", total)
    col2.metric("答对", ok) # 显示一个「小标题 + 大数字」的指标卡片

    if total:
        st.progress(ok / total) #画进度条
        st.caption(f"正确率 {ok / total:.0%}") # 显示小灰字
    else:
        st.caption("还没开始") 

    st.divider()
    if st.button("清空重来"):
        for key in ["phase", "current", "verdict", "round"]:
            st.session_state.pop(key, None)

        conn = sqlite3.connect("my.db")
        conn.execute("DELETE FROM attempts")
        conn.commit()
        conn.close()

        st.rerun()

# 成绩单展示与重置键按钮
# ============================================================
#  主区：出题 → 作答 → 批改 → 下一题
# ============================================================
item = st.session_state.current
st.subheader(item["q"])

if st.session_state.phase == "asking":
    answer = st.text_area(
        "用你自己的话说，不用背标准答案：",
        key=f"answer_{st.session_state.round}",   # 换 key = 换一个全新的空框
        height=120,
        placeholder="例如：一个能改，一个不能改……",
    )

    if st.button("提交", type="primary"):
        if not answer.strip(): # 判断回答是否为空; strip() 去掉首尾空格，返回新字符串
            st.warning("先写点什么再交 🙂")
        else:
            hit, total_points = judge(answer, item)
            passed = hit >= 1      # 抓到一个要点就算过

            st.session_state.verdict = {
                "text": answer, "hit": hit,
                "total": total_points, "ok": passed,
            }
            save_attempt(item["q"], answer, passed)   
            st.session_state.phase = "judged"
            st.rerun()

else:
    v = st.session_state.verdict

    if v["ok"]:
        st.success(f"要点抓到了 {v['hit']}/{v['total']} 👏") # 绿色背景框
    else:
        st.error(f"只抓到 {v['hit']}/{v['total']} 个要点，看下参考答案") # 红色背景框
    st.markdown(f"**你的回答**\n\n> {v['text']}")  # 渲染Markdown st.write也可以
    st.info(f"**参考答案**：{item['answer']}")  # 蓝色背景框

    if st.button("下一题", type="primary"):
        pool = [q for q in QUESTIONS if q is not item] or QUESTIONS
        st.session_state.current = random.choice(pool)
        st.session_state.verdict = None
        st.session_state.phase = "asking"
        st.session_state.round += 1
        st.rerun()

# 答题批改加答案展示; 下一题
# ============================================================
#  底部：答题记录（可折叠）
# ============================================================
rows = load_attempts()
if rows:
    title = f"我答过的 {total} 题"
    if len(rows) < total:
        title += f"（只显示最近 {len(rows)} 条）"
    with st.expander(title):
        for row in rows:
            mark = "✅" if row[2] else "❌"
            st.markdown(f"{mark} **{row[0]}**")
            st.caption(f"你写的是：{row[1]}")
            st.caption(f"时间：{row[3]}")
