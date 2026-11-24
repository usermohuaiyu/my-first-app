"""
第 2 步：给它加上记忆（新人卡最久的一关）

跑法：  streamlit run step2_memory.py

Streamlit 的运行方式和普通 Python 脚本不一样：
用户每操作一次（点按钮、按回车），**整个脚本从头到尾重跑一遍**。

所以变量 `x = 1` 存不住任何东西 —— 重跑就被重置了。
要跨重跑存东西，必须放进 st.session_state（一个"每次重跑都还在"的字典）。

想通这一句话，你就能做 80% 的 Streamlit 应用了。
"""

import streamlit as st

st.title("我的第一个陪练 🤖")

# 1) 第一次运行时，session_state 里还没有 messages，先塞一个空列表
if "messages" not in st.session_state:
    st.session_state.messages = []

# 2) 每次重跑，先把历史从头画一遍（不然重跑后画面就空了）
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["text"])

# 3) 新消息：先存起来，再画出来
if (user_said := st.chat_input("说点什么…")) is not None:
    st.session_state.messages.append({"role": "user", "text": user_said})
    with st.chat_message("user"):
        st.write(user_said)

    reply = f"你说的是：{user_said}"          # ← 这行以后换成真 AI
    st.session_state.messages.append({"role": "assistant", "text": reply})
    with st.chat_message("assistant"):
        st.write(reply)
