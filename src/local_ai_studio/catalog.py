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
 ("invoice_helper", "office", "AI发票助手", "Invoice Helper",
  "发票识别台账、金额校验、重复报销提醒、CSV导出", "builtin", 0, "", "{input}"),
 ("contract_review", "office", "AI合同审查", "Contract Review",
  "本地查合同坑：自动续约/单方条款/高额违约金/缺失条款", "builtin", 0, "chat", "{input}"),
 ("meeting_assistant", "office", "AI会议助手", "Meeting Assistant",
  "录音文稿→结论、待办负责人截止、风险与待确认问题", "builtin", 0, "chat", "{input}"),
 ("resume_opt", "office", "AI简历优化", "Resume Optimizer",
  "简历评分、岗位关键词匹配、弱表述改写示范", "builtin", 0, "chat", "{input}"),
 ("customer_service", "office", "AI客服话术", "Customer Service Scripts",
  "按场景生成安抚版/规则版话术，查忌讳说法", "builtin", 0, "chat", "{input}"),
 ("topic_ideas", "create", "AI选题助手", "Topic Ideas",
  "12个角度选题+钩子+一周排期，不联网追热点", "builtin", 0, "chat", "{input}"),
 ("reading_notes", "office", "AI读书笔记", "Reading Notes",
  "书摘→要点、金句、思考题、Anki记忆卡片", "builtin", 0, "chat", "{input}"),
 ("bookkeeping", "office", "AI记账", "Bookkeeping",
  "一句话记账、分类汇总、重复提醒、CSV账本", "builtin", 0, "", "{input}"),
 ("novel_continue", "create", "AI小说续写", "Novel Continuation",
  "按前文文风续写，有模型出正文、无模型给节拍骨架", "builtin", 0, "chat", "{input}"),
 ("murder_mystery", "create", "AI剧本杀", "Murder Mystery",
  "生成角色秘密、时间线、线索卡与主持人手册", "builtin", 0, "chat", "{input}"),
 ("debate_practice", "create", "AI辩论陪练", "Debate Practice",
  "正反论点、攻防话术、陪练提问与论点评分", "builtin", 0, "chat", "{input}"),
 ("mistake_book", "office", "AI错题本", "Mistake Book",
  "错题分类、错因、间隔复习排期、Anki导出", "builtin", 0, "chat", "{input}"),
 ("vocab_cards", "office", "AI背单词", "Vocabulary Cards",
  "单词卡片、记忆法、自测填空、复习排期", "builtin", 0, "chat", "{input}"),
 ("patent_search", "office", "AI专利检索助手", "Patent Search Assistant",
  "助手类：检索式、IPC分类、查新清单、权利要求骨架", "builtin", 0, "chat", "{input}"),
 ("paper_assistant", "office", "AI论文助手", "Paper Assistant",
  "助手类：论文结构、引用与量化检查、提纲", "builtin", 0, "chat", "{input}"),
 ("experiment_design", "office", "AI实验设计助手", "Experiment Design Assistant",
  "助手类：析因设计表、样本量估算、实验规范清单", "builtin", 0, "chat", "{input}"),
 ("model3d", "image", "AI 3D建模助手", "3D Modeling Assistant",
  "助手类：生成OpenSCAD/Blender参数化建模脚本", "builtin", 0, "chat", "{input}"),
 ("robot_code", "office", "AI机器人编程助手", "Robot Coding Assistant",
  "助手类：Arduino/ROS2/MicroPython代码骨架与安全清单", "builtin", 0, "chat", "{input}"),
 ("chip_design", "office", "AI芯片设计助手", "Chip Design Assistant",
  "助手类：Verilog骨架与芯片设计流程，不冒充流片", "builtin", 0, "chat", "{input}"),
 ("quantum", "office", "AI量子计算助手", "Quantum Computing Assistant",
  "助手类：Qiskit模拟器代码骨架，不连接量子硬件", "builtin", 0, "chat", "{input}"),
 ("bci", "office", "AI脑机接口助手", "BCI Assistant",
  "助手类：EEG信号处理骨架与安全伦理清单，非医疗设备", "builtin", 0, "chat", "{input}"),
 ("autonomous_driving", "office", "AI自动驾驶助手", "Autonomous Driving Assistant",
  "助手类：系统架构与安全清单，不冒充可上路系统", "builtin", 0, "chat", "{input}"),
 ("new_materials", "office", "AI新材料助手", "New Materials Assistant",
  "助手类：配比矩阵、研发流程与安全清单", "builtin", 0, "chat", "{input}"),
]

TOOLS = [dict(id=t[0], category=t[1], name_zh=t[2], name_en=t[3], desc=t[4],
              engine=t[5], min_vram=t[6], model_task=t[7], template=t[8])
         for t in _TOOLS]
TOOL_BY_ID = {t["id"]: t for t in TOOLS}

# ------------------------------------------------------------ 分组入口
# 能力不删减：写作/学习/科技三类合并为分组入口，点开选子工具，
# 首页只显示入口，避免 62 个工具平铺繁琐。
GROUPS = {
 "writing_group": ["writing", "novel_continue", "video_script",
                   "title_tags", "murder_mystery"],
 "learning_group": ["mistake_book", "vocab_cards", "reading_notes",
                    "debate_practice"],
 "tech_group": ["patent_search", "paper_assistant",
                "experiment_design", "model3d", "robot_code",
                "chip_design", "quantum", "bci",
                "autonomous_driving", "new_materials"],
}
GROUP_OF = {member: gid for gid, members in GROUPS.items()
            for member in members}
_GROUP_DEFS = [
 ("writing_group", "create", "AI写作工坊", "AI Writing Studio",
  "写作/小说续写/短视频脚本/标题标签/剧本杀，点开选"),
 ("learning_group", "office", "AI学习助手", "AI Learning Assistant",
  "错题本/背单词/读书笔记/辩论陪练，点开选"),
 ("tech_group", "office", "AI科技前沿助手", "AI Frontier Assistant",
  "专利/论文/实验/3D/机器人/芯片/量子/脑机/驾驶/材料，点开选"),
]
for _gid, _cat, _zh, _en, _desc in _GROUP_DEFS:
    _tool = dict(id=_gid, category=_cat, name_zh=_zh, name_en=_en,
                 desc=_desc, engine="builtin", min_vram=0,
                 model_task="chat", template="{input}",
                 members=GROUPS[_gid])
    TOOLS.append(_tool)
    TOOL_BY_ID[_gid] = _tool
for _tool in TOOLS:
    _tool.setdefault("members", [])
    _tool["group"] = GROUP_OF.get(_tool["id"], "")
    _tool["hidden"] = _tool["id"] in GROUP_OF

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
