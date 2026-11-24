# 我的第一个网页应用 · Python 陪练

一个 4 步的爬梯子练习：从 10 行代码，到一个真的能用的网页应用。

> **第一次用、不想碰命令行？先看 [说明-先看我.txt](说明-先看我.txt)，双击就能跑。**
> 下面是给已经会用终端的人看的。

## 开始运行

桌面上有快捷方式 `Python陪练`，或者按 `Win + R` 粘贴：

```
C:\Users\w\Documents\deepseek-harness\default-workspace\my-first-app
```

进文件夹，**双击**其中一个 `.bat`（认图标：黑色小窗口；`.py` 双击是跑不起来的）：

```
1_第一步_看到页面.bat      ← 从这里开始
2_第二步_让它记住.bat
3_第三步_完整版.bat
4_第四步_接真AI.bat        ← 需要 DEEPSEEK_API_KEY，先跳过
```

浏览器会在约 10 秒后自动打开 `http://localhost:8501`。
**弹出的黑窗口是发动机，别关它**；关掉它网页就断了。

> **为什么 .bat 自己开浏览器，而不是交给 streamlit？**
> Windows 上 streamlit 走的是 Python 的 `webbrowser`，某些机器上
> 它会返回成功但一个窗口都不弹。所以每个 `.bat` 都用 `start`
> 自己打开浏览器。另外，如果 8501 已经在监听，`.bat` 会直接打开
> 已在运行的实例，而不是再起一个（避免端口冲突）。
> 手动兜底：直接访问 <http://localhost:8501>。

## 如果你就是想用命令行

```powershell
.\.venv\Scripts\python.exe -m streamlit run step3_app.py
```

> 为什么不用 `Activate.ps1`？Windows 默认禁止运行 `.ps1`，
> 新手十有八九会卡在"无法加载文件，因为在此系统上禁止运行脚本"。
> 直接调 `.venv` 里的 `python.exe` 绕开这个坑 —— 记住这个写法，以后省很多事。

**想从零重装依赖**（换机器、给同学装一份）：

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

`-i https://pypi.tuna.tsinghua.edu.cn/simple` 是清华镜像，国内必备，不然 pip 很慢。

## 四个文件，按顺序做

| 文件 | 学到什么 | 大概花多久 |
|---|---|---|
| `step1_hello.py` | 页面能跑、`st.chat_input` / `st.chat_message` 怎么用 | 20 分钟 |
| `step2_memory.py` | **`st.session_state`** —— 新人卡最久的一关 | 1 小时 |
| `step3_app.py` | 完整应用：出题 → 作答 → 批改 → 记分（不用联网） | 半天 |
| `step4_ai.py` | 把批改换成真模型，**只改一个函数** | 1 小时 |

`questions.py` 是题库，独立一个文件 —— 想加题只改它。

## 最重要的一句话

Streamlit 里，用户每点一次按钮，**整个脚本从头跑到尾**。
所以普通变量存不住东西，要跨操作记住的，必须放 `st.session_state`。
想通这句，你已经能做出 80% 的应用了。

## 接下来怎么继续

1. **先把 step3 跑通、再改它**（改标题、改颜色、加 5 道自己的题）——改比写重要。
2. **部署上线**：把整个文件夹推到 GitHub，用 [Streamlit Community Cloud](https://share.streamlit.io) 连仓库，免费得到一个公网链接，发给朋友就能用。
3. **再考虑接真 AI**：step4。
4. 之后才是数据库、登录、小程序。

## 踩坑备忘

- `ModuleNotFoundError: streamlit` → 你没用 `.venv` 里那个 exe。用 `.\.venv\Scripts\streamlit.exe` 启动就不会错。
- 端口被占 → `streamlit run step3_app.py --server.port 8502`
- 改了代码没反应 → 确认终端里的 streamlit 还活着；页面上点右上角 `Rerun`。
- 中文乱码 → PowerShell 里先执行 `chcp 65001`。
