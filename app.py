import streamlit as st
from openai import OpenAI
from openai import APIConnectionError, APIError, AuthenticationError, RateLimitError

from prompt_builder import build_prompt

st.set_page_config(page_title="AI 创作工作台", page_icon="🎬", layout="wide")
st.title("🎬 AI 创作工作台")
st.caption("输入主题与场景，生成短剧 / 短视频前期制作方案。")

with st.sidebar:
    st.header("API 设置")
    api_key = st.text_input(
        "OpenAI API Key",
        type="password",
        help="仅用于本次运行会话；不要粘贴到聊天、Issue 或代码仓库。",
    )
    model = st.text_input(
        "模型 ID",
        value="gpt-4.1-mini",
        help="请确认该模型对你的 API 项目可用；模型 ID 可能随时间变化。",
    )
    st.caption("API 调用可能产生费用。ChatGPT 订阅与 API 计费相互独立。")
    st.caption("不要在这里输入公司机密、内部文件或敏感个人信息。")

with st.form("creation_form"):
    left, right = st.columns(2)
    with left:
        theme = st.text_input("故事主题", placeholder="例如：一次被忽视的安全隐患")
        scene = st.text_area(
            "故事场景",
            placeholder="例如：现代铁路检修基地、交接班现场……",
            height=110,
        )
        genre = st.selectbox(
            "题材", ["都市职场", "社会故事", "安全教育", "悬疑", "励志", "其他"]
        )
        duration = st.selectbox(
            "目标时长", ["30 秒", "1 分钟", "2 分钟", "3 分钟", "5 分钟"]
        )
    with right:
        formats = st.multiselect(
            "画幅版本",
            ["竖屏 9:16", "横屏 16:9"],
            default=["竖屏 9:16", "横屏 16:9"],
        )
        style = st.text_input("画面风格", value="中国真人演员，写实电影质感")
        dialogue = st.text_input("对白语言", value="普通话中文对白")
        extra = st.text_area("补充要求", placeholder="人物、地点、道具、连续性要求等", height=110)

    submitted = st.form_submit_button("生成制作方案", type="primary")

if submitted:
    if not theme.strip() or not scene.strip():
        st.error("请先填写故事主题和故事场景。")
    elif not api_key.strip():
        st.error("请先在左侧输入 API Key。")
    elif not model.strip():
        st.error("请填写模型 ID。")
    else:
        prompt = build_prompt(
            theme=theme,
            scene=scene,
            genre=genre,
            duration=duration,
            formats=formats,
            style=style,
            dialogue=dialogue,
            extra=extra,
        )
        try:
            client = OpenAI(api_key=api_key.strip())
            with st.spinner("正在编写制作方案……"):
                response = client.responses.create(model=model.strip(), input=prompt)
            result = response.output_text
            if not result or not result.strip():
                st.error("模型没有返回可显示的文字，请检查模型权限后重试。")
            else:
                st.session_state["result"] = result
                st.success("制作方案已生成。")
        except AuthenticationError:
            st.error("API Key 无效或没有权限。请检查密钥和 API 项目设置。")
        except RateLimitError:
            st.error("请求受到速率或额度限制。请检查 API 用量与账单设置。")
        except APIConnectionError:
            st.error("连接 OpenAI API 失败。请检查网络后重试。")
        except APIError as exc:
            st.error(f"OpenAI API 返回错误：{exc}")
        except Exception as exc:
            st.error(f"发生未预期错误：{exc}")

if "result" in st.session_state:
    st.markdown("---")
    st.subheader("制作方案")
    st.markdown(st.session_state["result"])
    st.download_button(
        "下载 Markdown 方案",
        data=st.session_state["result"],
        file_name="ai-creator-studio-plan.md",
        mime="text/markdown",
    )
