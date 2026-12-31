# 本地AI工具箱 · Local AI Studio

部署了本地大模型之后，用它干活的工具箱：**剪辑、生成视频、AI漫剧、市面主流 AI 功能**，
全部在本机运行，不上传。自动检测硬件与已装模型，每个工具标明
「可用 / 需下载模型 / 需安装引擎 / 配置不够」，并推荐适配你电脑的模型。

## 📥 下载直接使用

到 [Releases](https://github.com/3141156041-create/local-ai-studio/releases)
下载对应系统安装包，双击打开即是简约窗口，无需 Python。
源码运行：双击 `start-windows.bat` / `start-mac.command` / `./start-linux.sh`。

![发现页](screenshots/discover.png)
![记忆进化](screenshots/evolve.png)
![AI漫剧](screenshots/comic-drama.png)

## 功能（34 个工具）

- **创作**：AI聊天、AI写作、AI漫剧（故事→分镜→画面提示词→竖屏成片）、
  短视频脚本、标题标签、翻译、摘要、代码助手、提示词优化
- **视频剪辑**：AI生成视频（ComfyUI+Wan/LTX）、图片成片、裁剪、合并、
  压缩转格式、竖屏9:16、GIF、变速、AI字幕、字幕烧录、提取封面、高光切片
- **图像**：AI绘画（ComfyUI/SD）、绘画提示词、抠图去背景、图片放大
- **音频**：语音转文字（Whisper）、AI配音、提取音频、音频降噪
- **效率办公**：文档问答、会议纪要、思维导图大纲、OCR、看图理解

诚实说明：文生图/文生视频需要 ComfyUI 等本地引擎与对应模型，工具箱负责
检测、推荐适配模型与生成提示词；剪辑类由 ffmpeg 真实执行；大模型类走
本机 Ollama。没有引擎时界面会明确提示安装方法，不会假装能跑。

## 🧠 越用越聪明：记忆进化

- **记忆**：记住你的偏好、风格、人物设定，每次生成自动调用
- **反馈学习**：点「好用/不好用」，自动统计胜率、沉淀经验规则
- **提示优化**：结合记忆与历史好评样本，把粗糙想法改成专业提示词
- **知识积累**：文档笔记入库，回答时自动检索引用（本地 RAG）
- **进化等级**：Lv.1 新手 → Lv.7 专属大脑，成长看得见
- 全部数据只存本机 `~/.local-ai-studio/`，可导出/导入

## 适配本地大模型

打开即自动检测 CPU/内存/显卡/显存与 Ollama 已装模型：
聊天写作推荐 Qwen2.5、代码推荐 Qwen2.5-Coder、看图推荐 Qwen2.5-VL，
按显存分「流畅/能跑/跑不动」，缺模型时一键下载推荐模型。

## 命令行

```bash
local-ai-studio detect                 # 检测硬件与引擎
local-ai-studio tools                  # 全部工具及可用状态
local-ai-studio recommend --task code  # 按硬件推荐模型
local-ai-studio ask "写一条漫剧开场" --tool comic_drama
local-ai-studio srt "大家好，今天聊聊本地大模型"
local-ai-studio remember "我喜欢热血风格"
local-ai-studio evolve                 # 查看进化等级
local-ai-studio --lang en tools        # 10大语言
```

支持 10 大语言：中文、English、日本語、한국어、Español、Français、
Deutsch、Português、Русский、العربية（阿拉伯文 RTL）。

赞助支持：https://afdian.com/a/musediary
