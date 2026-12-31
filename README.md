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

## 功能（39 个工具）

- **创作**：AI聊天、AI写作、AI漫剧（故事→分镜→画面提示词→竖屏成片）、
  短视频脚本、标题标签、翻译、摘要、代码助手、提示词优化
- **视频剪辑**：AI生成视频（ComfyUI+Wan/LTX）、图片成片、裁剪、合并、
  压缩转格式、竖屏9:16、GIF、变速、AI字幕、字幕烧录、提取封面、高光切片
- **图像**：专业绘画（图层/笔刷/AI生成/修图）、AI绘画（ComfyUI/SD）、绘画提示词、抠图去背景、图片放大
- **音频**：语音转文字（Whisper）、AI配音、提取音频、音频降噪
- **效率办公**：文档问答、会议纪要、思维导图大纲、OCR、看图理解、AI答案核查、适不适合我
- **可信三件套（v0.4.0）**：AI答案核查（引用/数字出处/绝对化表述检查，附来源原文可对照，有本地模型时叠加复核）、AI内容标识（发布文案+水印文字+出处记录与内容指纹，保存标识包）、适不适合我（按本机配置与预算判断工具/模型能不能跑、值不值，并推荐更适配的选择）。三者均为内置引擎，无模型也能用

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
local-ai-studio check "销量必然增长300%"   # AI答案核查
local-ai-studio label "标题：漫剧第一集" "正文…"  # AI内容标识
local-ai-studio fit "qwen2.5:14b 预算0"    # 适不适合我
local-ai-studio remember "我喜欢热血风格"
local-ai-studio evolve                 # 查看进化等级
local-ai-studio --lang en tools        # 10大语言
```

支持 10 大语言：中文、English、日本語、한국어、Español、Français、
Deutsch、Português、Русский、العربية（阿拉伯文 RTL）。

赞助支持：https://afdian.com/a/musediary

## 专业剪辑 × AI 联动（v0.2.0）

左侧「专业剪辑」进入多轨时间线编辑器，媲美市面剪辑软件的核心流程：

- **多轨时间线**：V2 画中画 / V1 主轨 / T1 文字 / A1 音乐 / A2 配音，拖动移动、拖边缘裁剪、播放头分割、复制/删除、缩放、实时预览
- **转场特效**：淡入淡出、溶解、擦除、滑动、圆形开合等 27 种，时长可调，音频同步交叉淡化
- **调色**：鲜艳/胶片/暖/冷/黑白/复古/青橙等预设 + 亮度/对比度/饱和度
- **字幕**：SRT 字幕轨烧录，字号/颜色/描边/位置可调；文字轨任意位置样式
- **音频**：每轨音量、淡入淡出、音乐/配音混音、母带响度标准化（-14 LUFS）
- **导出**：16:9/9:16/1:1/4:5/21:9、24/30/60fps、H.264/H.265、画质档位、进度条
- **AI 自动剪辑**：静音检测去停顿 + 场景检测按镜头切分，自动加转场调色
- **AI 字幕**：口播稿生成 SRT，或 Whisper 语音识别，自动挂字幕轨
- **AI 配音**：系统离线语音（Windows SAPI/macOS say/Piper/eSpeak）生成旁白进配音轨
- **AI 漫剧一键成片**：故事→本地大模型分镜→竖屏分镜卡+字幕+旁白→自动导出

## 专业绘画 × AI 生成（v0.3.0）

左侧「专业绘画」进入图层画布，全能绘画：

- **图层**：新建/复制/删除/排序/向下合并、可见/锁定、不透明度、15 种混合模式
  （正片叠底/滤色/叠加/柔光…）、移动/缩放、工程保存与打开（.paint.json）
- **笔刷**：画笔/铅笔/马克笔/水彩/喷枪/喷溅/橡皮/克隆图章/涂抹/模糊笔/
  填充/取色/直线/矩形/椭圆/文字/选区，大小/不透明度/硬度/间距/防抖可调，
  支持压感笔、撤销重做、图片拖入画布
- **AI 生成**：文生图/图生图/局部重绘（涂抹蒙版），10 种风格预设
  （动漫/写实/水墨/油画/赛博朋克…），步数/CFG/种子/重绘幅度可调，
  结果落到新图层；走本机 ComfyUI 或 SD WebUI，无引擎如实提示安装
- **修图**：亮度/对比度/饱和度/色相、AI 自动增强、模糊/锐化/黑白/复古/
  色调分离/像素化/暗角/降噪/素描/浮雕等滤镜，翻转/旋转/裁剪到选区/放大导出
- 导出 PNG/JPG/WebP；「载入示例画」一键体验 4 图层落日山海

![专业绘画](screenshots/painter.png)

## Copyright & License

Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create). Licensed under the MIT License (see
`LICENSE`); copyright notice and watermark (`MUSE-WM-aa82846e-f005999f`) must be retained.
Name/icon are not licensed under MIT. See `NOTICE.md`; verify integrity
with `python pack_entry.py --verify-integrity`.
