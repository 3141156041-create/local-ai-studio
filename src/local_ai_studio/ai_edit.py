# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-aa82846e-f005999f
"""剪辑 × AI 联动：自动粗剪 / AI字幕 / AI配音 / AI漫剧一键成片。

自动剪辑用 ffmpeg 静音检测+场景检测做确定性粗剪（去停顿、按镜头
切分、自动转场调色）；字幕走 Whisper 或口播稿；配音走系统离线
语音（Windows SAPI / macOS say / Piper / eSpeak）；漫剧用本地大模型
出分镜（无模型时规则拆句），生成竖屏分镜卡+字幕+配音直接进时间线。
引擎缺失时如实报错给引导，不假装。
"""
import copy
import os
import re
import shutil
import subprocess
import textwrap
import uuid
from pathlib import Path

from . import editor, engines


def _uid():
    return "c" + uuid.uuid4().hex[:8]


def detect_silences(src, noise_db=-35, min_dur=0.45):
    """返回 [(start,end)] 静音段。"""
    r = editor._run([editor._exe("ffmpeg"), "-i", str(src), "-af",
                     f"silencedetect=noise={noise_db}dB:d={min_dur}",
                     "-f", "null", "-"], timeout=600)
    text = r.stderr.decode("utf-8", "replace")
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", text)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", text)]
    pairs = list(zip(starts, ends))
    if len(starts) > len(ends):
        pairs.append((starts[-1], editor.probe(src)["duration"]))
    return pairs


def detect_scenes(src, threshold=0.35):
    """返回场景切换时间点列表。"""
    r = editor._run([editor._exe("ffmpeg"), "-i", str(src), "-vf",
                     f"select='gt(scene,{threshold})',metadata=print",
                     "-f", "null", "-"], timeout=600)
    text = r.stderr.decode("utf-8", "replace")
    return [float(x) for x in re.findall(r"pts_time:([\d.]+)", text)]


def _keep_segments(clip, silences, scenes, pad=0.08):
    lo, hi = float(clip["in"]), float(clip["out"])
    cuts = {lo, hi}
    for s, e in silences:
        if e > lo and s < hi:
            cuts.add(min(hi, max(lo, s + pad)))
            cuts.add(min(hi, max(lo, e - pad)))
    for t in scenes:
        if lo + 0.4 < t < hi - 0.4:
            cuts.add(t)
    points = sorted(cuts)
    segments = []
    for a, b in zip(points, points[1:]):
        if b - a < 0.25:
            continue
        mid = (a + b) / 2
        if any(s + pad <= mid <= e - pad for s, e in silences):
            continue
        segments.append((round(a, 3), round(b, 3)))
    return segments or [(lo, hi)]


def auto_edit(project, remove_silence=True, scene_split=True,
              transition="fade", grade="vivid"):
    """AI 自动粗剪主轨：去静音停顿、按镜头切分、加转场与调色。"""
    project = copy.deepcopy(project)
    main = project["tracks"].get("main", [])
    if not main:
        raise ValueError("主轨为空，先添加素材或载入示例工程")
    new_main, removed, cuts = [], 0.0, 0
    for clip in main:
        info = editor.probe(clip["src"])
        silences = detect_silences(clip["src"]) \
            if remove_silence and info["has_audio"] else []
        scenes = detect_scenes(clip["src"]) \
            if scene_split and info["has_video"] and not info["is_image"] \
            else []
        segments = _keep_segments(clip, silences, scenes)
        removed += max(0.0, (float(clip["out"]) - float(clip["in"]))
                       - sum(b - a for a, b in segments))
        cuts += max(0, len(segments) - 1)
        for a, b in segments:
            piece = copy.deepcopy(clip)
            piece.update(id=_uid(), **{"in": a, "out": b})
            if piece.get("grade", "none") == "none":
                piece["grade"] = grade
            piece["transition"] = {"type": transition, "duration": 0.35} \
                if new_main else {"type": "none", "duration": 0.5}
            new_main.append(piece)
    project["tracks"]["main"] = new_main
    msg = (f"AI自动剪辑完成：切成 {len(new_main)} 个镜头"
           f"（新增 {cuts} 个切点），去掉静音停顿约 {removed:.1f} 秒，"
           f"已加{transition}转场与{grade}调色。")
    return project, msg


def ai_subtitle(project, script=""):
    """AI字幕：有口播稿按稿生成；否则用 Whisper 识别主轨首片段。"""
    project = copy.deepcopy(project)
    out = engines.output_dir() / "ai-subtitles.srt"
    if script.strip():
        out.write_text(engines.srt_from_script(script), encoding="utf-8")
        how = "按口播稿生成"
    else:
        main = project["tracks"].get("main", [])
        if not main:
            raise ValueError("先添加素材，或在 AI 输入框填口播稿")
        exe = shutil.which("whisper") or shutil.which("faster-whisper")
        if not exe:
            raise RuntimeError(engines.ENGINE_GUIDE["whisper"] +
                               "；或在 AI 输入框填口播稿生成字幕")
        r = editor._run([exe, main[0]["src"], "--output_dir",
                         str(engines.output_dir()), "--output_format", "srt"],
                        timeout=3600)
        made = engines.output_dir() / (Path(main[0]["src"]).stem + ".srt")
        if r.returncode != 0 or not made.exists():
            raise RuntimeError("Whisper 识别失败")
        out = made
        how = "Whisper 语音识别生成"
    subs = project.get("subtitles") or {}
    subs.update(path=str(out))
    project["subtitles"] = subs
    return project, f"AI字幕已{how}并挂到字幕轨：{out}"


def synthesize_voice(text, out_path=None):
    """离线配音：Windows SAPI / macOS say / Piper / eSpeak。"""
    text = str(text).strip()
    if not text:
        raise ValueError("先在 AI 输入框填配音文案")
    out = Path(out_path) if out_path else \
        engines.output_dir() / "ai-voice.wav"
    if os.name == "nt":
        script = (
            "Add-Type -AssemblyName System.Speech;"
            "$s=New-Object System.Speech.Synthesis.SpeechSynthesizer;"
            f"$s.SetOutputToWaveFile('{out}');"
            "$s.Speak([Console]::In.ReadToEnd());$s.Dispose()")
        r = subprocess.run(["powershell", "-NoProfile", "-Command", script],
                           input=text.encode("utf-8"),
                           capture_output=True, timeout=600)
        if r.returncode == 0 and out.exists():
            return str(out)
    if shutil.which("say"):
        r = editor._run(["say", "-o", str(out), text], timeout=600)
        if r.returncode == 0 and out.exists():
            return str(out)
    exe = shutil.which("espeak-ng") or shutil.which("espeak")
    if exe:
        r = editor._run([exe, "-v", "zh", "-w", str(out), text], timeout=600)
        if r.returncode == 0 and out.exists():
            return str(out)
    raise RuntimeError(engines.ENGINE_GUIDE["tts"])


def ai_voice(project, text):
    project = copy.deepcopy(project)
    path = synthesize_voice(text)
    dur = editor.probe(path)["duration"]
    start = max([float(c.get("start", 0)) + editor.clip_duration(c)
                 for c in project["tracks"].get("voice", [])] or [0])
    project["tracks"].setdefault("voice", []).append(
        {"id": _uid(), "src": path, "start": start, "in": 0, "out": dur,
         "volume": 1, "fade_in": 0.1, "fade_out": 0.2})
    return project, f"AI配音已生成并加入配音轨（{dur:.1f} 秒）：{path}"


_PALETTE = ["0x1d3557", "0x6d28d9", "0x9d0208", "0x065f46", "0xb45309",
            "0x0f4c5c", "0x7f1d1d", "0x374151"]


def _panel_card(panel, index, out_dir):
    text = "\n".join(textwrap.wrap(panel["scene"], 16)[:4]) + "\n\n" + \
        "\n".join(textwrap.wrap(panel["line"], 16)[:3])
    txt = out_dir / f"panel{index}.txt"
    txt.write_text(text, encoding="utf-8")
    img = out_dir / f"panel{index}.png"
    font = editor._font_file()
    font_opt = f"fontfile='{editor._esc_path(font)}':" if font else ""
    r = editor._run([editor._exe("ffmpeg"), "-y", "-loglevel", "error",
                     "-f", "lavfi", "-i",
                     f"color=c={_PALETTE[index % len(_PALETTE)]}:"
                     "size=1080x1920", "-vf",
                     f"drawtext={font_opt}textfile='{editor._esc_path(txt)}':"
                     "fontsize=52:fontcolor=white:line_spacing=18:"
                     "x=(w-text_w)/2:y=(h-text_h)/2",
                     "-frames:v", "1", str(img)], timeout=120)
    if r.returncode != 0:
        raise RuntimeError("分镜卡生成失败")
    return str(img)


def ai_comic(project, story, seconds_per_panel=3.0):
    """AI漫剧一键成片：分镜→竖屏分镜卡→字幕→配音→时间线工程。"""
    story = str(story).strip()
    if not story:
        raise ValueError("先在 AI 输入框填漫剧故事")
    eng = engines.detect_engines()
    if eng["ollama_models"]:
        text, model = engines.llm_generate(
            engines.COMIC_PROMPT.format(input=story),
            model=engines.pick_installed_model(eng["ollama_models"]))
        panels = engines.parse_storyboard(text)
        how = f"本地大模型 {model} 出分镜"
    else:
        panels = []
        sentences = [s.strip() for s in
                     re.split(r"(?<=[。！？!?；;\n])", story) if s.strip()]
        for s in sentences[:12]:
            panels.append({"scene": s, "line": s, "prompt": s})
        how = "未装大模型，按故事拆句成分镜（装模型后自动扩写画面）"
    if not panels:
        raise RuntimeError("分镜生成失败，换个故事再试")
    out_dir = engines.output_dir() / "comic"
    out_dir.mkdir(parents=True, exist_ok=True)
    main, texts = [], []
    for i, panel in enumerate(panels):
        img = _panel_card(panel, i, out_dir)
        main.append({"id": _uid(), "src": img, "start": i * seconds_per_panel,
                     "in": 0, "out": seconds_per_panel, "grade": "vivid",
                     "transition": {"type": "fade", "duration": 0.4}
                     if i else {"type": "none", "duration": 0.5}})
        texts.append({"id": _uid(), "text": panel["line"][:36],
                      "start": i * seconds_per_panel + 0.2,
                      "duration": seconds_per_panel - 0.4, "size": 46,
                      "color": "#ffffff", "bg": "#000000",
                      "x": 0.5, "y": 0.88})
    srt = out_dir / "comic.srt"
    srt.write_text(engines.comic_srt(panels, seconds_per_panel),
                   encoding="utf-8")
    new_project = {
        "name": "AI漫剧", "width": 1080, "height": 1920, "fps": 30,
        "tracks": {"main": main, "overlay": [], "text": texts,
                   "music": copy.deepcopy(
                       (project or {}).get("tracks", {}).get("music", [])),
                   "voice": []},
        "subtitles": {"path": str(srt), "size": 18, "color": "#ffffff",
                      "outline": 2, "margin_v": 120},
        "master": {"loudnorm": True, "volume": 1},
        "export": {"crf": 20, "codec": "h264", "preset": "medium"},
    }
    note = ""
    try:
        narration = "。".join(p["line"] for p in panels)
        voice_path = synthesize_voice(narration, out_dir / "narration.wav")
        dur = editor.probe(voice_path)["duration"]
        new_project["tracks"]["voice"].append(
            {"id": _uid(), "src": voice_path, "start": 0, "in": 0,
             "out": dur, "volume": 1})
        note = "，已配旁白"
    except Exception as exc:
        note = f"（配音未生成：{exc}）"
    msg = (f"AI漫剧一键成片就绪：{how}，共 {len(panels)} 格竖屏分镜"
           f"+字幕{note}，正在自动导出…")
    return new_project, msg
