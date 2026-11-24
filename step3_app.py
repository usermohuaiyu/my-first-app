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
  · 改判分松紧：第 102 行  passed = hit * 2 >= total_points
"""

import random

import streamlit as st

from questions import QUESTIONS   # ← 题库在那个文件里

st.set_page_config(page_title="Python 陪练", page_icon="🐍")
st.title("啵啵啵 Python 陪练")
st.caption("你哪是造物者难辞其咎的败笔, 你是芸芸众生望尘莫及的瑰丽")


def judge(text, item):
    """把学生答案和题目的评分要点比一比，返回 (命中的要点数, 总要点数)。"""
    text = text.lower()
    hit = sum(
        1 for group in item["points"]
        if any(word.lower() in text for word in group)
    )
    return hit, len(item["points"])


# ============================================================
#  状态：所有"跨重跑要记住的东西"，一律放 session_state
# ============================================================
if "phase" not in st.session_state:
    st.session_state.phase = "asking"                 # asking（等作答）/ judged（已批改）
if "current" not in st.session_state:
    st.session_state.current = random.choice(QUESTIONS)
if "verdict" not in st.session_state:
    st.session_state.verdict = None
if "rows" not in st.session_state:
    st.session_state.rows = []                        # 每题一条记录，用来算正确率
if "round" not in st.session_state:
    st.session_state.round = 0                        # 换一次数字 = 换一个新的空输入框


# ============================================================
#  侧边栏：成绩单
# ============================================================
with st.sidebar:
    st.header("成绩单")

    total = len(st.session_state.rows)
    ok = sum(1 for row in st.session_state.rows if row["ok"])

    col1, col2 = st.columns(2)
    col1.metric("答过", total)
    col2.metric("答对", ok)

    if total:
        st.progress(ok / total)
        st.caption(f"正确率 {ok / total:.0%}")
    else:
        st.caption("还没开始")

    st.divider()
    if st.button("清空重来"):
        for key in ["phase", "current", "verdict", "rows", "round"]:
            st.session_state.pop(key, None)
        st.rerun()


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
        if not answer.strip():
            st.warning("先写点什么再交 🙂")
        else:
            hit, total_points = judge(answer, item)
            passed = hit * 2 >= total_points      # 抓到一半要点就算过

            st.session_state.verdict = {
                "text": answer, "hit": hit,
                "total": total_points, "ok": passed,
            }
            st.session_state.rows.append({
                "q": item["q"], "text": answer, "ok": passed,
            })
            st.session_state.phase = "judged"
            st.rerun()

else:
    v = st.session_state.verdict

    if v["ok"]:
        st.success(f"要点抓到了 {v['hit']}/{v['total']} 👏")
    else:
        st.error(f"只抓到 {v['hit']}/{v['total']} 个要点，看下参考答案")

    st.markdown(f"**你的回答**\n\n> {v['text']}")
    st.info(f"**参考答案**：{item['answer']}")

    if st.button("下一题", type="primary"):
        pool = [q for q in QUESTIONS if q is not item] or QUESTIONS
        st.session_state.current = random.choice(pool)
        st.session_state.verdict = None
        st.session_state.phase = "asking"
        st.session_state.round += 1
        st.rerun()


# ============================================================
#  底部：答题记录（可折叠）
# ============================================================
if st.session_state.rows:
    with st.expander(f"我答过的 {len(st.session_state.rows)} 题"):
        for row in reversed(st.session_state.rows):
            st.markdown(f"{'✅' if row['ok'] else '❌'} **{row['q']}**")
            st.caption(f"你写的是：{row['text']}")
