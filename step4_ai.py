"""
第 4 步（可选，需要 API key）：把「裁判」换成真模型

和第 3 步相比，**只多了 ask_ai() 这一个函数**，界面一行没改。
记住这件事：调用大模型，在代码里就只是一个普通的函数调用。
它既不神秘，也不难 —— 难的永远是你有没有把流程想清楚。

准备：
  1) pip install openai
  2) 去 https://platform.deepseek.com 拿一个 key，然后在 PowerShell 里设环境变量：
        $env:DEEPSEEK_API_KEY = "sk-你的key"
  3) streamlit run step4_ai.py

换成通义/智谱/Kimi/本地 Ollama 也一样，只要它支持 OpenAI 兼容接口，改 BASE_URL 和 MODEL 就行。
"""

import os
import random

import streamlit as st
from openai import OpenAI

from questions import QUESTIONS

st.set_page_config(page_title="Python 陪练 · AI", page_icon="🤖")
st.title("🤖 Python 陪练 · AI 批改")
st.caption("批改你的答案，指出你漏掉了什么。")

MODEL = "deepseek-chat"
BASE_URL = "https://api.deepseek.com"     # 别的厂商改成它家的接口地址

PROMPT = """你是一位耐心的 Python 老师，正在批改学生口头复述的答案。

题目：{question}
参考答案：{reference}
学生的回答：{answer}

请用中文回答，严格按这三行，不要寒暄、不要客套：
1. 判断：答对了 / 答对一半 / 没答到点上
2. 漏掉的关键点：（如果没漏就写"没有"）
3. 一句话讲透：用生活化的比喻解释这道题
"""


@st.cache_resource          # 只创建一次客户端，别每次都新建
def get_client():
    return OpenAI(api_key=os.environ["DEEPSEEK_API_KEY"], base_url=BASE_URL)


def ask_ai(question, reference, answer):
    resp = get_client().chat.completions.create(
        model=MODEL,
        temperature=0.3,    # 批改作业要稳定，调低
        messages=[{
            "role": "user",
            "content": PROMPT.format(question=question, reference=reference, answer=answer),
        }],
    )
    return resp.choices[0].message.content


def new_question():
    pool = [q for q in QUESTIONS if q is not st.session_state.current]
    st.session_state.current = random.choice(pool)
    st.session_state.feedback = None
    st.session_state.round += 1


# ---------------- 状态 ----------------
for key, default in [("round", 0), ("feedback", None), ("history", [])]:
    if key not in st.session_state:
        st.session_state[key] = default
if "current" not in st.session_state:
    st.session_state.current = QUESTIONS[0]

item = st.session_state.current

# ---------------- 界面 ----------------
st.subheader(item["q"])

if st.session_state.feedback is None:
    answer = st.text_area("你的答案", key=f"ans_{st.session_state.round}", height=120)
    if st.button("交给 AI 批改", type="primary"):
        if not answer.strip():
            st.warning("先写点什么 🙂")
        elif not os.environ.get("DEEPSEEK_API_KEY"):
            st.error("没找到 DEEPSEEK_API_KEY 环境变量。按文件开头的三步设置一下，然后重启 streamlit。")
        else:
            with st.spinner("AI 正在读你的答案…"):
                try:
                    text = ask_ai(item["q"], item["answer"], answer)
                except Exception as exc:
                    st.error(f"调用失败：{exc}")
                    st.stop()
            st.session_state.feedback = text
            st.session_state.history.append({"q": item["q"], "text": text})
            st.rerun()
else:
    st.markdown(st.session_state.feedback)
    st.info(f"**参考答案**：{item['answer']}")
    if st.button("下一题", type="primary"):
        new_question()
        st.rerun()

if st.session_state.history:
    with st.expander(f"批改记录（{len(st.session_state.history)}）"):
        for row in reversed(st.session_state.history):
            st.markdown(f"**{row['q']}**")
            st.markdown(row["text"])
            st.divider()
