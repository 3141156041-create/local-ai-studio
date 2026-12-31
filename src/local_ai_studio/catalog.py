# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-aa82846e-f005999f
"""工具与模型目录：市面主流 AI 功能，按本机能力适配。

engine: llm=本地大模型(Ollama) / ffmpeg=剪辑引擎 / comfy=ComfyUI或SD /
        whisper=语音转文字 / tts=配音 / ocr / rembg / builtin=内置算法
min_vram: 流畅所需显存 GB（0=纯CPU可跑）；model_task: 推荐模型用途
"""
CATEGORIES = ["create", "video", "image", "audio", "office"]

# id, category, zh, en, desc_zh, engine, min_vram, model_task, prompt_template
_TOOLS = [
 ("chat", "create", "AI聊天助手", "AI Chat", "和本地大模型对话，记住你的偏好", "llm", 0, "chat", "{input}"),
 ("writing", "create", "AI写作", "AI Writing", "文案、文章、小说、剧本一键成稿", "llm", 0, "chat",
  "请根据以下需求写一篇高质量中文稿件，结构清晰、有细节、不套话：\n{input}"),
 ("comic_drama", "create", "AI漫剧", "AI Comic Drama", "故事→分集分镜→画面提示词→竖屏成片", "comic", 0, "chat", "{input}"),
 ("video_script", "create", "短视频脚本", "Video Script", "钩子+分镜+口播稿+字幕文案", "llm", 0, "chat",
  "为以下主题写一条短视频脚本：前3秒钩子、分镜表、口播稿、字幕、标题和标签：\n{input}"),
 ("title_tags", "create", "标题与标签", "Titles & Tags", "爆款标题、封面字、话题标签", "llm", 0, "chat",
  "为以下内容生成10个标题、5个封面大字、15个话题标签：\n{input}"),
 ("translate", "create", "AI翻译", "AI Translate", "中英日韩等多语言互译，保留语气", "llm", 0, "chat",
  "把以下内容翻译成目标语言（未说明则中英互译），只输出译文：\n{input}"),
 ("summarize", "create", "摘要总结", "Summarize", "长文、会议、视频字幕一键提炼", "llm", 0, "chat",
  "总结以下内容：核心结论、要点列表、待办事项：\n{input}"),
 ("code", "create", "代码助手", "Code Assistant", "写代码、改bug、解释代码", "llm", 0, "code", "{input}"),
 ("prompt_opt", "create", "提示词优化", "Prompt Optimizer", "把粗糙想法变成专业提示词，越用越准", "evolve", 0, "chat", "{input}"),
 ("image_prompt", "image", "绘画提示词", "Image Prompts", "生成文生图/视频的专业提示词", "llm", 0, "chat",
  "把以下想法扩写成文生图提示词：中英双版，含主体、场景、光线、风格、镜头：\n{input}"),
 ("text2image", "image", "AI绘画", "Text to Image", "本地文生图（需ComfyUI/SD引擎）", "comfy", 6, "image", "{input}"),
 ("pro_painter", "image", "专业绘画", "Pro Painter", "图层·笔刷·AI生成·局部重绘·修图，全能绘画", "builtin", 0, "image", "{input}"),
 ("remove_bg", "image", "抠图去背景", "Remove Background", "一键透明背景（需rembg）", "rembg", 0, "", "{input}"),
 ("upscale", "image", "图片放大", "Image Upscale", "高清放大修复（需Real-ESRGAN）", "upscale", 4, "", "{input}"),
 ("pro_editor", "video", "专业剪辑", "Pro Video Editor", "多轨时间线·转场特效·调色·字幕·音频混音，媲美市面剪辑软件", "ffmpeg", 0, "", "{input}"),
 ("text2video", "video", "AI生成视频", "Text to Video", "本地文生视频（需ComfyUI+Wan/LTX）", "comfy_video", 8, "video", "{input}"),
 ("slideshow", "video", "图片成片", "Images to Video", "图片+字幕+配音合成竖屏视频，无需显卡", "ffmpeg", 0, "", "{input}"),
 ("trim", "video", "视频裁剪", "Trim Video", "剪掉片头片尾、截取片段", "ffmpeg", 0, "", "{input}"),
 ("merge", "video", "视频合并", "Merge Videos", "多段视频拼成一条", "ffmpeg", 0, "", "{input}"),
 ("compress", "video", "压缩转格式", "Compress / Convert", "减小体积、MP4/MOV/WebM互转", "ffmpeg", 0, "", "{input}"),
 ("vertical", "video", "竖屏裁切", "Vertical 9:16", "横屏一键变抖音/快手竖屏", "ffmpeg", 0, "", "{input}"),
 ("gif", "video", "制作GIF", "Make GIF", "视频片段转动图", "ffmpeg", 0, "", "{input}"),
 ("speed", "video", "变速", "Speed Change", "加速/慢动作", "ffmpeg", 0, "", "{input}"),
 ("subtitle", "video", "AI字幕", "AI Subtitles", "口播稿生成SRT字幕、字幕润色纠错", "builtin", 0, "chat", "{input}"),
 ("burn_subtitle", "video", "字幕烧录", "Burn Subtitles", "把SRT字幕压进画面", "ffmpeg", 0, "", "{input}"),
 ("cover", "video", "提取封面", "Extract Cover", "抽取任意一帧做封面", "ffmpeg", 0, "", "{input}"),
 ("highlight", "video", "高光切片", "Highlight Clips", "大模型读字幕，挑出最值得剪的片段", "llm", 0, "chat",
  "以下是一段视频字幕，请挑出5个最有传播力的高光片段，给出起止时间和标题：\n{input}"),
 ("stt", "audio", "语音转文字", "Speech to Text", "录音/视频转字幕文稿（需Whisper）", "whisper", 0, "stt", "{input}"),
 ("tts", "audio", "AI配音", "Text to Speech", "文案转语音旁白", "tts", 0, "tts", "{input}"),
 ("extract_audio", "audio", "提取音频", "Extract Audio", "视频转MP3/WAV", "ffmpeg", 0, "", "{input}"),
 ("denoise", "audio", "音频降噪", "Denoise Audio", "去除环境噪音", "ffmpeg", 0, "", "{input}"),
 ("doc_qa", "office", "文档问答", "Document Q&A", "本地文档知识库，问什么答什么", "evolve", 0, "chat", "{input}"),
 ("meeting", "office", "会议纪要", "Meeting Notes", "录音文稿→纪要+待办", "llm", 0, "chat",
  "把以下会议记录整理成纪要：结论、负责人、截止时间、待办清单：\n{input}"),
 ("mindmap", "office", "思维导图大纲", "Mind Map Outline", "主题→结构化大纲", "llm", 0, "chat",
  "把以下主题展开成思维导图大纲（Markdown层级）：\n{input}"),
 ("ocr", "office", "图片识字OCR", "OCR", "截图/照片提取文字（需Tesseract）", "ocr", 0, "", "{input}"),
 ("vision", "office", "看图理解", "Vision", "本地视觉模型看图答题", "llm_vision", 6, "vision", "{input}"),
 ("cite_guard", "office", "AI答案核查", "Answer Check",
  "查AI回答的引用、数字出处与绝对化表述，防编造", "builtin", 0, "chat",
  "{input}"),
 ("ai_label", "create", "AI内容标识", "AI Content Label",
  "给AI生成的文章/图片/视频加合规标识与出处记录", "builtin", 0, "",
  "{input}"),
 ("fit_check", "office", "适不适合我", "Fit Check",
  "按本机配置和预算判断AI工具/模型能不能跑、值不值", "builtin", 0, "chat",
  "{input}"),
]

TOOLS = [dict(id=t[0], category=t[1], name_zh=t[2], name_en=t[3], desc=t[4],
              engine=t[5], min_vram=t[6], model_task=t[7], template=t[8])
         for t in _TOOLS]
TOOL_BY_ID = {t["id"]: t for t in TOOLS}

# 任务 -> 候选模型（Ollama tag, 参数B, 流畅显存GB, 最低内存GB, 说明）
MODELS = {
 "chat": [
   ("qwen2.5:14b", 14, 12, 24, "中文最强档，写作漫剧脚本首选"),
   ("qwen2.5:7b", 7, 6, 12, "中文均衡档，多数电脑流畅"),
   ("llama3.1:8b", 8, 6, 12, "英文与通用推理"),
   ("gemma3:4b", 4, 4, 8, "轻量档，老电脑也能跑"),
   ("qwen2.5:3b", 3, 3, 6, "极速档"),
 ],
 "code": [
   ("qwen2.5-coder:14b", 14, 12, 24, "代码强档"),
   ("qwen2.5-coder:7b", 7, 6, 12, "代码均衡档"),
   ("deepseek-coder-v2:16b", 16, 12, 24, "代码推理"),
 ],
 "vision": [
   ("qwen2.5vl:7b", 7, 8, 16, "看图理解中文强"),
   ("llava:7b", 7, 6, 12, "经典视觉模型"),
   ("gemma3:4b", 4, 4, 8, "轻量多模态"),
 ],
 "embed": [
   ("bge-m3", 0.6, 2, 4, "中文知识库检索"),
   ("nomic-embed-text", 0.1, 1, 2, "轻量向量"),
 ],
 "image": [
   ("flux1-schnell (ComfyUI)", 12, 12, 24, "画质最好，需ComfyUI"),
   ("sdxl-turbo (ComfyUI)", 6, 8, 16, "速度快，需ComfyUI"),
   ("sd1.5 (ComfyUI)", 1, 4, 8, "老显卡可跑"),
 ],
 "video": [
   ("wan2.1-14b (ComfyUI)", 14, 24, 48, "本地文生视频强档"),
   ("wan2.1-1.3b (ComfyUI)", 1.3, 8, 16, "8GB显存可跑"),
   ("ltx-video (ComfyUI)", 2, 8, 16, "速度快"),
 ],
 "stt": [("whisper-medium", 0.8, 4, 8, "中文识别准"),
         ("whisper-small", 0.2, 2, 4, "均衡档"),
         ("whisper-tiny", 0.04, 1, 2, "极速档")],
 "tts": [("piper (本地)", 0.1, 0, 2, "轻量离线配音"),
         ("cosyvoice (本地)", 0.5, 6, 12, "中文情感配音")],
}


def recommend_models(hw, task="chat"):
    """按硬件给任务推荐模型：流畅/能跑/跑不动。"""
    vram = hw.effective_vram if hw else 0
    ram = hw.ram_gb if hw else 0
    out = []
    for tag, params, need_vram, need_ram, note in MODELS.get(task, []):
        if vram >= need_vram and ram >= max(need_ram, 4):
            tier = "smooth"
        elif ram >= need_ram:  # CPU/内存跑（慢）
            tier = "slow"
        else:
            tier = "no"
        out.append(dict(tag=tag, params=params, need_vram=need_vram,
                        need_ram=need_ram, note=note, tier=tier))
    rank = {"smooth": 0, "slow": 1, "no": 2}
    out.sort(key=lambda m: (rank[m["tier"]], -m["params"]))
    return out


def best_model(hw, task="chat", installed=None):
    """已装的优先；否则推荐能流畅跑的最大模型。"""
    recs = recommend_models(hw, task)
    installed = installed or []
    for m in recs:
        base = m["tag"].split(" ")[0]
        if any(i == base or i.startswith(base + ":") or base.startswith(i.split(":")[0])
               and ":" in base and i.split(":")[0] == base.split(":")[0]
               and i == base for i in installed):
            return m
    for m in recs:
        if m["tier"] == "smooth":
            return m
    for m in recs:
        if m["tier"] == "slow":
            return m
    return recs[-1] if recs else None
