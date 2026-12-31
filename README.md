# AI Creator Studio（AI 创作工作台）

一个面向中文创作者的 AI 短剧与短视频前期制作工具。输入主题和场景，生成故事梗概、剧本、人物设定、分镜和逐镜视频提示词。

## 功能
- 中文故事梗概与完整剧本
- 角色设定、人物关系和场景设定
- 分镜表：景别、画面、动作、对白、声音、时长
- 逐镜视频生成提示词
- 横屏 / 竖屏制作建议
- 将结果下载为 Markdown

## 本地运行
需要 Python 3.10 或更高版本。

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

在页面侧栏输入你自己的 OpenAI API Key 和可用模型 ID。API 调用会产生费用；ChatGPT 会员与 API 计费相互独立。请先查看 https://platform.openai.com/settings/organization/billing/overview 。

## 安全与隐私
- 不要把 API Key 写进源码或提交到 GitHub。
- 不要输入公司机密、内部铁路资料、个人敏感信息或未获授权的素材。
- 输入内容会发送至 OpenAI API 处理，并受 OpenAI API 条款及隐私政策约束；本项目不承诺端到端私密处理。
- 安全教育内容必须由具备资质的专业人员审核后才能发布。

## 项目范围
当前版本只生成文字制作方案，不直接生成图片或视频文件。后续可按社区反馈增加导出格式和工作流集成。

## License
MIT，详见 LICENSE。
