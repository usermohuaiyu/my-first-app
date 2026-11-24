"""
第 1 步：让页面先动起来（只有 12 行核心代码）

跑法：  streamlit run step1_hello.py

这一页只做一件事：你打字 → 它回话。
学生最常见的错误是"想一次做完"，结果 200 行代码哪里错了都不知道。
先做能跑的 10 行，比写不完的 200 行强。

注意：你会发现「发第二条消息后，第一条不见了」。
这不是 bug，是第 2 步要解决的事 —— 记住这个现象，你就懂了 session_state。
"""

import streamlit as st

st.title("我的第一个陪练 🤖")

# st.chat_input 会生成一个固定在页面底部的输入框。
# 用户按下回车的那一刻，这个函数才返回值；平时返回 None。
user_said = st.chat_input("说点什么…")

if user_said is not None:
    # chat_message("user") 画出右边那个气泡，"assistant" 是左边的
    with st.chat_message("user"):
        st.write(user_said)

    # 这里就是以后接真 AI 的位置。现在先用一行假回复占住这个位置。
    with st.chat_message("assistant"):
        st.write(f"你说的是：{user_said}")
