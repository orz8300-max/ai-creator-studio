import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="AI 创作工作台", page_icon="🎬", layout="wide")
st.title("🎬 AI 创作工作台")
st.caption("输入主题与场景，生成短剧 / 短视频前期制作方案。")

with st.sidebar:
    st.header("API 设置")
    api_key = st.text_input("OpenAI API Key", type="password", help="仅在当前运行会话中使用；不要分享或提交。")
    model = st.text_input("模型 ID", value="gpt-4.1-mini", help="请填写你账户当前可用的模型 ID。")
    st.caption("API 使用可能产生费用。ChatGPT 订阅不等于 API 额度。")

col1, col2 = st.columns(2)
with col1:
    theme = st.text_input("故事主题", placeholder="例如：一次隐瞒的安全隐患")
    scene = st.text_area("故事场景", placeholder="例如：现代铁路检修基地、交接班现场……", height=110)
    genre = st.selectbox("题材", ["都市职场", "社会故事", "安全教育", "悬疑", "励志", "其他"])
    duration = st.selectbox("目标时长", ["30 秒", "1 分钟", "2 分钟", "3 分钟", "5 分钟"])
with col2:
    formats = st.multiselect("画幅版本", ["竖屏 9:16", "横屏 16:9"], default=["竖屏 9:16", "横屏 16:9"])
    style = st.text_input("画面风格", value="中国真人演员，写实电影质感")
    dialogue = st.text_input("对白语言", value="普通话中文对白")
    extra = st.text_area("补充要求", placeholder="人物、地点、道具、禁用元素、连续性要求等", height=110)

if st.button("生成制作方案", type="primary", disabled=not (theme.strip() and scene.strip())):
    if not api_key:
        st.error("请先在左侧输入 API Key。")
    else:
        prompt = f"""你是一名专业中文短剧编剧、导演和分镜师。请根据输入制作可执行的前期制作包。
主题：{theme}
场景：{scene}
题材：{genre}
时长：{duration}
画幅：{", ".join(formats) if formats else "请给出建议"}
风格：{style}
对白：{dialogue}
补充要求：{extra}

请用中文输出以下内容：
1. 创意定位与一句话梗概
2. 故事结构与情绪节奏
3. 人物设定（外形、服装、性格、动机、人物连续性）
4. 完整剧本（场景、动作、对白、声音）
5. 分镜表（镜号、时长、景别/机位、画面动作、对白/音效、转场）
6. 每个镜头独立的视频生成提示词，写明主体、动作、环境、镜头运动、光线、风格和负面约束
7. 横竖屏适配建议
8. 制作检查清单

不要虚构真实机构的内部规章或专业安全结论。涉及安全生产、铁路作业或其他高风险专业内容时，明确标注需由专业人员审核。"""
        try:
            client = OpenAI(api_key=api_key)
            with st.spinner("正在编写制作方案……"):
                response = client.responses.create(model=model, input=prompt)
            result = response.output_text
            st.session_state["result"] = result
            st.success("制作方案已生成。")
        except Exception as exc:
            st.error(f"生成失败：{exc}")

if "result" in st.session_state:
    st.markdown("---")
    st.subheader("制作方案")
    st.markdown(st.session_state["result"])
    st.download_button("下载 Markdown 方案", st.session_state["result"], file_name="ai-creator-studio-plan.md", mime="text/markdown")
