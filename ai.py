import os
import streamlit as st
from openai import OpenAI

MODEL = "deepseek-chat" # 想换模型改
BASE_URL = "https://api.deepseek.com" # 想换厂商改

PROMPT = """你是一位耐心的 Python 老师，正在批改学生口头复述的答案。

题目：{question}
参考答案：{reference}
学生的回答：{answer}

请用中文回答，严格按这三条，不要寒暄：
1. 判断：答对了 / 答对一半 / 没答到点上
2. 漏掉的关键点
3. 一句话讲透：用生活化的比喻解释
"""


@st.cache_resource # 让 get_client() 整个程序只运行一次，之后复用同一个
def get_client():
    return OpenAI(api_key=os.environ["DEEPSEEK_API_KEY"], base_url=BASE_URL)


def ask_ai(question, reference, answer): # 属性, 属性, 方法
    resp = get_client().chat.completions.create(
        model=MODEL,
        temperature=1.5,
        messages=[{
            "role": "user",
            "content": PROMPT.format(question=question, reference=reference, answer=answer),
        }],
    )
    return resp.choices[0].message.content


if __name__ == "__main__":
    print(ask_ai("== 和 is 有什么区别", "比值还是比地址", "比地址"))



