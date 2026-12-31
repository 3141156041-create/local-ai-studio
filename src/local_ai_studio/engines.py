# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-aa82846e-f005999f
"""引擎层：Ollama 大模型 / ffmpeg 剪辑 / ComfyUI / 字幕 / 漫剧成片。

零依赖。检测不到的引擎如实报告并给安装引导，绝不假装能跑。
"""
import json
import os
import re
import shutil
import subprocess
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

OLLAMA_API = "http://127.0.0.1:11434"
COMFY_API = "http://127.0.0.1:8188"
SD_API = "http://127.0.0.1:7860"


def _get_json(url, timeout=2):
    try:
        with urllib.request.urlopen(url, timeout=timeout) as r:
            return json.loads(r.read().decode("utf-8", "replace"))
    except Exception:
        return None


def _post_json(url, payload, timeout=600):
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def output_dir():
    d = Path.home() / "Downloads" / "LocalAIStudio"
    d.mkdir(parents=True, exist_ok=True)
    return d


# --------------------------------------------------------------- 引擎检测
def detect_engines():
    # 三路本机探活并行：引擎没装时不再串行等满每个超时
    with ThreadPoolExecutor(max_workers=3) as pool:
        f_tags = pool.submit(_get_json, OLLAMA_API + "/api/tags")
        f_comfy = pool.submit(_get_json, COMFY_API + "/system_stats", 1.5)
        f_sd = pool.submit(_get_json, SD_API + "/sdapi/v1/options", 1.5)
        tags, comfy, sd = f_tags.result(), f_comfy.result(), f_sd.result()
    ollama_models = []
    if tags:
        ollama_models = [m.get("name", "") for m in tags.get("models", [])]
    return {
        "ollama": bool(tags) or bool(shutil.which("ollama")),
        "ollama_running": bool(tags),
        "ollama_models": ollama_models,
        "ffmpeg": bool(shutil.which("ffmpeg")),
        "comfyui": bool(comfy),
        "sdwebui": bool(sd),
        "whisper": bool(shutil.which("whisper")
                        or shutil.which("whisper-cli")
                        or shutil.which("faster-whisper")),
        "piper": bool(shutil.which("piper")),
        "tesseract": bool(shutil.which("tesseract")),
        "rembg": bool(shutil.which("rembg")),
        "espeak": bool(shutil.which("espeak-ng") or shutil.which("espeak")
                       or shutil.which("say")),
    }


ENGINE_GUIDE = {
    "ollama": "安装 Ollama（ollama.com）后在本地大模型软件里一键下载模型",
    "ffmpeg": "安装 ffmpeg：Windows 用 winget install Gyan.FFmpeg，"
              "macOS 用 brew install ffmpeg",
    "comfy": "安装 ComfyUI 并启动（默认 127.0.0.1:8188），再下载绘画/视频模型",
    "whisper": "安装 Whisper：pip install -U openai-whisper",
    "tts": "安装 Piper 离线配音，或使用系统自带语音",
    "ocr": "安装 Tesseract OCR 并加入 PATH",
    "rembg": "安装 rembg：pip install rembg[cli]",
    "upscale": "安装 Real-ESRGAN 并把可执行文件加入 PATH",
}


def tool_status(tool, hw, engines):
    """ready / need_model / need_engine / slow / too_heavy + 说明"""
    engine = tool["engine"]
    vram = hw.effective_vram if hw else 0
    if tool["min_vram"] and vram and vram < tool["min_vram"] * 0.6:
        return "too_heavy", f"建议显存 ≥{tool['min_vram']}GB，本机 {vram}GB"
    if engine in ("llm", "llm_vision", "comic", "evolve"):
        if not engines["ollama_running"]:
            return "need_engine", ENGINE_GUIDE["ollama"]
        if not engines["ollama_models"]:
            return "need_model", "还没下载大模型，先下载推荐模型"
        return "ready", ""
    if engine == "ffmpeg":
        return ("ready", "") if engines["ffmpeg"] else \
            ("need_engine", ENGINE_GUIDE["ffmpeg"])
    if engine in ("comfy", "comfy_video"):
        if engines["comfyui"] or engines["sdwebui"]:
            return "ready", ""
        return "need_engine", ENGINE_GUIDE["comfy"]
    if engine == "whisper":
        return ("ready", "") if engines["whisper"] else \
            ("need_engine", ENGINE_GUIDE["whisper"])
    if engine == "tts":
        return ("ready", "") if (engines["piper"] or engines["espeak"]) else \
            ("need_engine", ENGINE_GUIDE["tts"])
    if engine == "ocr":
        return ("ready", "") if engines["tesseract"] else \
            ("need_engine", ENGINE_GUIDE["ocr"])
    if engine == "rembg":
        return ("ready", "") if engines["rembg"] else \
            ("need_engine", ENGINE_GUIDE["rembg"])
    if engine == "upscale":
        return ("ready", "") if shutil.which("realesrgan-ncnn-vulkan") else \
            ("need_engine", ENGINE_GUIDE["upscale"])
    return "ready", ""  # builtin


# --------------------------------------------------------------- 大模型
def pick_installed_model(installed, task="chat"):
    if not installed:
        return ""
    prefs = {"code": ["coder"], "vision": ["vl", "llava", "gemma3"],
             "chat": ["qwen", "llama", "gemma", "deepseek"]}
    for key in prefs.get(task, prefs["chat"]):
        for m in installed:
            if key in m.lower() and "embed" not in m.lower():
                return m
    for m in installed:
        if "embed" not in m.lower():
            return m
    return installed[0]


def llm_generate(prompt, model="", system="", timeout=600):
    if not model:
        engines = detect_engines()
        model = pick_installed_model(engines["ollama_models"])
    if not model:
        raise RuntimeError("没有可用的本地大模型，请先下载推荐模型")
    payload = {"model": model, "prompt": prompt, "stream": False}
    if system:
        payload["system"] = system
    data = _post_json(OLLAMA_API + "/api/generate", payload, timeout=timeout)
    return (data.get("response") or "").strip(), model


def ollama_pull(tag):
    """一键下载模型（阻塞到完成，返回状态文本）。"""
    data = _post_json(OLLAMA_API + "/api/pull",
                      {"name": tag, "stream": False}, timeout=3600)
    return data.get("status", "done")


# --------------------------------------------------------------- 字幕
def srt_from_script(text, chars_per_sec=4.5, max_line=18):
    """口播稿→SRT：按句切分、按字数估时长。"""
    sentences = [s.strip() for s in re.split(r"(?<=[。！？!?；;\n])", str(text))
                 if s.strip()]
    if not sentences:
        return ""
    out, t = [], 0.0
    for i, s in enumerate(sentences, start=1):
        dur = max(1.2, len(s) / chars_per_sec)
        lines = [s[j:j + max_line] for j in range(0, len(s), max_line)]
        out.append(f"{i}\n{_srt_time(t)} --> {_srt_time(t + dur)}\n"
                   + "\n".join(lines) + "\n")
        t += dur
    return "\n".join(out)


def _srt_time(sec):
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


# --------------------------------------------------------------- ffmpeg 剪辑
def _ffmpeg(args, timeout=1800):
    exe = shutil.which("ffmpeg")
    if not exe:
        raise RuntimeError(ENGINE_GUIDE["ffmpeg"])
    kw = {}
    if os.name == "nt":
        kw["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    r = subprocess.run([exe, "-y", "-hide_banner", "-loglevel", "error"]
                       + args, stdin=subprocess.DEVNULL,
                       capture_output=True, timeout=timeout, **kw)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.decode("utf-8", "replace")[-500:]
                           or "ffmpeg 执行失败")
    return args[-1]


def _out(name):
    return str(output_dir() / name)


def media_op(op, src, params=None):
    """剪辑操作，返回输出文件路径。src 可为多文件（合并/轮播用 | 分隔）。"""
    p = params or {}
    stem = Path(str(src).split("|")[0]).stem or "output"
    if op == "trim":
        out = _out(f"{stem}-clip.mp4")
        args = ["-ss", str(p.get("start", 0)), "-i", src]
        if p.get("end"):
            args += ["-to", str(p["end"])]
        return _ffmpeg(args + ["-c", "copy", out])
    if op == "merge":
        files = [f.strip() for f in str(src).split("|") if f.strip()]
        lst = output_dir() / "merge-list.txt"
        lst.write_text("\n".join(
            "file '%s'" % f.replace("'", "'\\''") for f in files),
            encoding="utf-8")
        return _ffmpeg(["-f", "concat", "-safe", "0", "-i", str(lst),
                        "-c", "copy", _out(f"{stem}-merged.mp4")])
    if op == "compress":
        return _ffmpeg(["-i", src, "-vcodec", "libx264",
                        "-crf", str(p.get("crf", 28)), "-preset", "medium",
                        "-acodec", "aac", _out(f"{stem}-small.mp4")])
    if op == "vertical":
        return _ffmpeg(["-i", src, "-vf",
                        "scale=1080:1920:force_original_aspect_ratio=increase,"
                        "crop=1080:1920", "-c:a", "copy",
                        _out(f"{stem}-vertical.mp4")])
    if op == "gif":
        return _ffmpeg(["-ss", str(p.get("start", 0)), "-t",
                        str(p.get("duration", 5)), "-i", src, "-vf",
                        "fps=12,scale=480:-1:flags=lanczos",
                        _out(f"{stem}.gif")])
    if op == "speed":
        rate = float(p.get("rate", 1.5))
        return _ffmpeg(["-i", src, "-filter:v", f"setpts={1/rate:.3f}*PTS",
                        "-filter:a", f"atempo={min(max(rate, 0.5), 2.0)}",
                        _out(f"{stem}-x{rate}.mp4")])
    if op == "extract_audio":
        return _ffmpeg(["-i", src, "-vn", "-acodec", "libmp3lame",
                        "-q:a", "2", _out(f"{stem}.mp3")])
    if op == "denoise":
        return _ffmpeg(["-i", src, "-af", "afftdn=nf=-25",
                        _out(f"{stem}-clean.wav")])
    if op == "cover":
        return _ffmpeg(["-ss", str(p.get("at", 1)), "-i", src,
                        "-frames:v", "1", _out(f"{stem}-cover.jpg")])
    if op == "burn_subtitle":
        srt = str(p.get("srt", "")).replace("\\", "/").replace(":", "\\:")
        return _ffmpeg(["-i", src, "-vf", f"subtitles='{srt}'",
                        "-c:a", "copy", _out(f"{stem}-subtitled.mp4")])
    if op == "slideshow":
        return slideshow([f.strip() for f in str(src).split("|") if f.strip()],
                         seconds=float(p.get("seconds", 3)),
                         vertical=bool(p.get("vertical", True)))
    raise ValueError(f"未知操作 {op}")


def slideshow(images, seconds=3, vertical=True, audio=""):
    """图片轮播成片（漫剧/图文视频基础引擎，无需显卡）。"""
    if not images:
        raise ValueError("没有图片")
    w, h = (1080, 1920) if vertical else (1920, 1080)
    args = []
    for img in images:
        args += ["-loop", "1", "-t", str(seconds), "-i", img]
    filt = []
    for i in range(len(images)):
        filt.append(f"[{i}:v]scale={w}:{h}:force_original_aspect_ratio="
                    f"decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,"
                    f"setsar=1,fps=30[v{i}]")
    filt.append("".join(f"[v{i}]" for i in range(len(images)))
                + f"concat=n={len(images)}:v=1:a=0[out]")
    args += ["-filter_complex", ";".join(filt), "-map", "[out]"]
    if audio:
        args += ["-i", audio, "-map", f"{len(images)}:a", "-shortest"]
    args += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
             _out("slideshow.mp4")]
    return _ffmpeg(args)


# --------------------------------------------------------------- AI 漫剧
COMIC_PROMPT = """你是一名AI漫剧编剧。把以下故事改编成一集竖屏漫剧分镜，
输出严格按此格式，每格一行：
第1格|画面描述（人物、动作、场景、表情）|台词或旁白|画面提示词（英文）
共8-12格，节奏紧凑，第一格有钩子，最后一格留悬念。人物外貌前后一致，
在每格画面提示词里重复主角外貌特征。
故事：{input}"""


def parse_storyboard(text):
    panels = []
    for line in str(text).splitlines():
        line = line.strip().lstrip("-*0123456789.、 ")
        parts = [p.strip() for p in line.split("|")]
        if len(parts) >= 3 and ("格" in parts[0] or panels or len(parts) >= 4):
            if len(parts) >= 4:
                panels.append({"scene": parts[1], "line": parts[2],
                               "prompt": parts[3]})
            else:
                panels.append({"scene": parts[0], "line": parts[1],
                               "prompt": parts[2]})
    return panels


def comic_srt(panels, seconds_per_panel=3):
    out = []
    for i, p in enumerate(panels, start=1):
        start = (i - 1) * seconds_per_panel
        out.append(f"{i}\n{_srt_time(start)} --> "
                   f"{_srt_time(start + seconds_per_panel)}\n{p['line']}\n")
    return "\n".join(out)
