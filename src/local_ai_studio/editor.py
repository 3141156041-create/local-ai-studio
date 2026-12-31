# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-aa82846e-f005999f
"""专业剪辑引擎：多轨时间线 -> ffmpeg filter_complex 一次渲染成片。

轨道：main 主视频轨（片段间转场）/ overlay 画中画轨 / text 文字轨 /
      music 音乐轨 / voice 配音轨；外加 SRT 字幕轨与母带响度。
每片段可调：裁剪、变速、音量、透明度、位置缩放、调色预设+
亮度/对比度/饱和度、淡入淡出、转场类型与时长。
零依赖，只用本机 ffmpeg/ffprobe；检测不到如实报错。
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from .engines import ENGINE_GUIDE, output_dir

TRANSITIONS = [
    "fade", "fadeblack", "fadewhite", "dissolve", "wipeleft", "wiperight",
    "wipeup", "wipedown", "slideleft", "slideright", "slideup", "slidedown",
    "smoothleft", "smoothright", "smoothup", "smoothdown", "circleopen",
    "circleclose", "horzopen", "horzclose", "vertopen", "vertclose",
    "diagtl", "diagtr", "diagbl", "diagbr", "pixelize", "radial",
]
GRADES = {
    "none": "",
    "vivid": "eq=saturation=1.35:contrast=1.08",
    "film": "curves=preset=medium_contrast,eq=saturation=0.92",
    "warm": "colorbalance=rs=0.12:gs=0.04:bs=-0.12,eq=saturation=1.08",
    "cool": "colorbalance=rs=-0.10:bs=0.14,eq=saturation=1.05",
    "mono": "hue=s=0,eq=contrast=1.12",
    "vintage": "curves=preset=vintage,eq=saturation=0.75:brightness=0.03",
    "teal_orange": "colorbalance=rs=0.10:bs=-0.06:rh=-0.08:bh=0.12,"
                   "eq=saturation=1.18:contrast=1.06",
    "bright": "eq=brightness=0.06:contrast=1.05:saturation=1.12",
    "night": "eq=brightness=-0.05:contrast=1.15:saturation=0.9",
}
ASPECTS = {"16:9": (1920, 1080), "9:16": (1080, 1920), "1:1": (1080, 1080),
           "4:5": (1080, 1350), "21:9": (2560, 1080)}
TRACKS = ("main", "overlay", "text", "music", "voice")
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif"}


def _exe(name):
    path = shutil.which(name)
    if not path:
        raise RuntimeError(ENGINE_GUIDE["ffmpeg"])
    return path


def _run(args, timeout=120):
    kw = {}
    if os.name == "nt":
        kw["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    return subprocess.run(args, stdin=subprocess.DEVNULL,
                          capture_output=True, timeout=timeout, **kw)


def probe(src):
    """媒体信息：时长/宽高/帧率/有无音轨。"""
    r = _run([_exe("ffprobe"), "-v", "error", "-show_format",
              "-show_streams", "-of", "json", str(src)])
    if r.returncode != 0:
        raise RuntimeError(f"无法读取媒体：{src}")
    data = json.loads(r.stdout.decode("utf-8", "replace"))
    v = next((s for s in data.get("streams", [])
              if s.get("codec_type") == "video"), {})
    a = next((s for s in data.get("streams", [])
              if s.get("codec_type") == "audio"), {})
    fps = 0.0
    rate = v.get("avg_frame_rate") or v.get("r_frame_rate") or "0/1"
    try:
        num, den = rate.split("/")
        fps = round(int(num) / max(int(den), 1), 2)
    except Exception:
        pass
    dur = float(data.get("format", {}).get("duration") or
                v.get("duration") or a.get("duration") or 0)
    return {"src": str(src), "duration": round(dur, 3),
            "width": int(v.get("width") or 0),
            "height": int(v.get("height") or 0), "fps": fps,
            "has_video": bool(v), "has_audio": bool(a),
            "is_image": Path(str(src)).suffix.lower() in IMAGE_EXT}


def clip_duration(clip):
    if "duration" in clip and clip.get("text") is not None:
        return max(0.1, float(clip["duration"]))
    span = float(clip.get("out", 0)) - float(clip.get("in", 0))
    return max(0.1, span / max(0.1, float(clip.get("speed", 1))))


def project_duration(project):
    main = project.get("tracks", {}).get("main", [])
    total = 0.0
    for i, clip in enumerate(main):
        total += clip_duration(clip)
        if i:
            total -= _transition_dur(clip, main[i - 1])
    ends = [float(c.get("start", 0)) + clip_duration(c)
            for name in ("overlay", "text", "music", "voice")
            for c in project.get("tracks", {}).get(name, [])]
    return round(max([total] + ends), 3)


def _transition_dur(clip, prev):
    tr = clip.get("transition") or {}
    if tr.get("type", "none") in ("", "none"):
        return 0.0
    return max(0.0, min(float(tr.get("duration", 0.5)),
                        clip_duration(clip) - 0.05,
                        clip_duration(prev) - 0.05))


def validate(project):
    errors = []
    tracks = project.get("tracks", {})
    if not tracks.get("main"):
        errors.append("主视频轨为空，先添加片段")
    for name in TRACKS:
        for clip in tracks.get(name, []):
            if name != "text" and not Path(str(clip.get("src", ""))).exists():
                errors.append(f"{name} 轨文件不存在：{clip.get('src')}")
            if name != "text" and float(clip.get("out", 0)) <= \
                    float(clip.get("in", 0)):
                errors.append(f"片段出点必须大于入点：{clip.get('src')}")
            tr = (clip.get("transition") or {}).get("type", "none")
            if tr not in ("", "none") and tr not in TRANSITIONS:
                errors.append(f"未知转场：{tr}")
            if clip.get("grade", "none") not in GRADES:
                errors.append(f"未知调色预设：{clip.get('grade')}")
    return errors


def _font_file():
    cands = [
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
        "C:/Windows/Fonts/msyh.ttc", "C:/Windows/Fonts/msyh.ttf",
        "/System/Library/Fonts/PingFang.ttc",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ]
    for c in cands:
        if Path(c).exists():
            return c
    for root in ("/usr/share/fonts",):
        for p in Path(root).rglob("*Sans*Regular*.ttf"):
            return str(p)
    return ""


def _esc_path(path):
    return str(path).replace("\\", "/").replace(":", "\\:").replace("'", "\\'")


def _atempo(rate):
    parts = []
    while rate > 2.0:
        parts.append("atempo=2.0")
        rate /= 2.0
    while rate < 0.5:
        parts.append("atempo=0.5")
        rate *= 2.0
    parts.append(f"atempo={rate:.4f}")
    return ",".join(parts)


def _color_chain(clip):
    chain = []
    grade = GRADES.get(clip.get("grade", "none"), "")
    if grade:
        chain.append(grade)
    b = float(clip.get("brightness", 0))
    c = float(clip.get("contrast", 1))
    s = float(clip.get("saturation", 1))
    if b or c != 1 or s != 1:
        chain.append(f"eq=brightness={b:.3f}:contrast={c:.3f}:"
                     f"saturation={s:.3f}")
    return chain


def build_command(project, out_path, tmpdir):
    """组装 ffmpeg 命令，返回 (args, total_seconds)。"""
    errors = validate(project)
    if errors:
        raise ValueError("；".join(errors))
    w = int(project.get("width", 1920))
    h = int(project.get("height", 1080))
    fps = int(project.get("fps", 30))
    tracks = project["tracks"]
    main = tracks["main"]
    inputs, graph = [], []
    index = {}

    def add_input(clip, kind):
        src = str(clip["src"])
        span = float(clip["out"]) - float(clip["in"])
        args = []
        if Path(src).suffix.lower() in IMAGE_EXT:
            args += ["-loop", "1", "-t", f"{span:.3f}"]
        else:
            if float(clip.get("in", 0)) > 0:
                args += ["-ss", f"{float(clip['in']):.3f}"]
            args += ["-t", f"{span:.3f}"]
            if kind == "audio" and clip.get("loop"):
                args = ["-stream_loop", "-1"] + args
        args += ["-i", src]
        idx = len(index)
        index[(kind, id(clip))] = idx
        inputs.extend(args)
        return idx

    # 主轨画面+声音
    for i, clip in enumerate(main):
        idx = add_input(clip, "main")
        info = probe(clip["src"])
        dur = clip_duration(clip)
        speed = max(0.1, float(clip.get("speed", 1)))
        chain = [f"setpts=(PTS-STARTPTS)/{speed:.4f}", f"fps={fps}",
                 f"scale={w}:{h}:force_original_aspect_ratio=decrease",
                 f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2", "setsar=1",
                 "format=yuv420p"] + _color_chain(clip)
        if float(clip.get("fade_in", 0)) > 0:
            chain.append(f"fade=t=in:st=0:d={float(clip['fade_in']):.2f}")
        if float(clip.get("fade_out", 0)) > 0:
            st = max(0, dur - float(clip["fade_out"]))
            chain.append(f"fade=t=out:st={st:.2f}:"
                         f"d={float(clip['fade_out']):.2f}")
        chain.append("setpts=PTS-STARTPTS")
        graph.append(f"[{idx}:v]" + ",".join(chain) + f"[v{i}]")
        if info["has_audio"] and not clip.get("mute"):
            achain = ["asetpts=PTS-STARTPTS", _atempo(speed),
                      f"volume={float(clip.get('volume', 1)):.3f}",
                      "aresample=48000",
                      "aformat=sample_fmts=fltp:channel_layouts=stereo"]
            if float(clip.get("fade_in", 0)) > 0:
                achain.append(f"afade=t=in:st=0:d={float(clip['fade_in']):.2f}")
            if float(clip.get("fade_out", 0)) > 0:
                st = max(0, dur - float(clip["fade_out"]))
                achain.append(f"afade=t=out:st={st:.2f}:"
                              f"d={float(clip['fade_out']):.2f}")
            graph.append(f"[{idx}:a]" + ",".join(achain) + f"[a{i}]")
        else:
            graph.append(f"aevalsrc=0:s=48000:d={dur:.3f},"
                         "aformat=sample_fmts=fltp:channel_layouts=stereo"
                         f"[a{i}]")

    # 主轨转场拼接
    total = clip_duration(main[0])
    cur_v, cur_a = "v0", "a0"
    for i in range(1, len(main)):
        clip = main[i]
        tr = clip.get("transition") or {}
        tdur = _transition_dur(clip, main[i - 1])
        if tdur > 0:
            offset = total - tdur
            graph.append(f"[{cur_v}][v{i}]xfade=transition={tr['type']}:"
                         f"duration={tdur:.3f}:offset={offset:.3f}[vx{i}]")
            graph.append(f"[{cur_a}][a{i}]acrossfade=d={tdur:.3f}:"
                         f"c1=tri:c2=tri[ax{i}]")
            total += clip_duration(clip) - tdur
        else:
            graph.append(f"[{cur_v}][v{i}]concat=n=2:v=1:a=0[vx{i}]")
            graph.append(f"[{cur_a}][a{i}]concat=n=2:v=0:a=1[ax{i}]")
            total += clip_duration(clip)
        cur_v, cur_a = f"vx{i}", f"ax{i}"

    # 画中画轨
    for j, clip in enumerate(tracks.get("overlay", [])):
        idx = add_input(clip, "overlay")
        start = float(clip.get("start", 0))
        dur = clip_duration(clip)
        speed = max(0.1, float(clip.get("speed", 1)))
        ow = max(64, int(w * float(clip.get("scale", 0.32))) // 2 * 2)
        chain = [f"setpts=(PTS-STARTPTS)/{speed:.4f}", f"fps={fps}",
                 f"scale={ow}:-2", "format=yuva420p"] + _color_chain(clip)
        opacity = float(clip.get("opacity", 1))
        if opacity < 1:
            chain.append(f"colorchannelmixer=aa={opacity:.3f}")
        chain.append(f"setpts=PTS-STARTPTS+{start:.3f}/TB")
        graph.append(f"[{idx}:v]" + ",".join(chain) + f"[ov{j}]")
        x = int(w * float(clip.get("x", 0.66)))
        y = int(h * float(clip.get("y", 0.06)))
        graph.append(f"[{cur_v}][ov{j}]overlay=x={x}:y={y}:"
                     f"enable='between(t,{start:.3f},{start + dur:.3f})':"
                     f"eof_action=pass[vov{j}]")
        cur_v = f"vov{j}"

    # 文字轨
    font = _font_file()
    for j, clip in enumerate(tracks.get("text", [])):
        text_file = Path(tmpdir) / f"text{j}.txt"
        text_file.write_text(str(clip.get("text", "")), encoding="utf-8")
        start = float(clip.get("start", 0))
        end = start + clip_duration(clip)
        size = int(clip.get("size", 54))
        color = str(clip.get("color", "white")).replace("#", "0x")
        bg = str(clip.get("bg", "black")).replace("#", "0x")
        fx = float(clip.get("x", 0.5))
        fy = float(clip.get("y", 0.85))
        font_opt = f"fontfile='{_esc_path(font)}':" if font else ""
        graph.append(
            f"[{cur_v}]drawtext={font_opt}textfile='{_esc_path(text_file)}':"
            f"fontsize={size}:fontcolor={color}:box=1:boxcolor={bg}@0.45:"
            f"boxborderw=14:x=(w-text_w)*{fx:.3f}:y=(h-text_h)*{fy:.3f}:"
            f"enable='between(t,{start:.3f},{end:.3f})'[vt{j}]")
        cur_v = f"vt{j}"

    # 字幕轨
    subs = project.get("subtitles") or {}
    if subs.get("path"):
        color = str(subs.get("color", "FFFFFF")).lstrip("#")
        style = (f"FontSize={int(subs.get('size', 20))},"
                 f"PrimaryColour=&H00{color[4:6]}{color[2:4]}{color[0:2]},"
                 f"Outline={int(subs.get('outline', 2))},"
                 f"MarginV={int(subs.get('margin_v', 36))},Alignment=2")
        graph.append(f"[{cur_v}]subtitles='{_esc_path(subs['path'])}':"
                     f"force_style='{style}'[vsub]")
        cur_v = "vsub"

    # 音乐/配音轨混音
    audio_labels = [cur_a]
    for name in ("music", "voice"):
        for j, clip in enumerate(tracks.get(name, [])):
            idx = add_input(clip, name)
            start = float(clip.get("start", 0))
            dur = clip_duration(clip)
            chain = ["asetpts=PTS-STARTPTS",
                     f"volume={float(clip.get('volume', 0.6)):.3f}",
                     "aresample=48000",
                     "aformat=sample_fmts=fltp:channel_layouts=stereo"]
            if float(clip.get("fade_in", 0)) > 0:
                chain.append(f"afade=t=in:st=0:d={float(clip['fade_in']):.2f}")
            if float(clip.get("fade_out", 0)) > 0:
                st = max(0, dur - float(clip["fade_out"]))
                chain.append(f"afade=t=out:st={st:.2f}:"
                             f"d={float(clip['fade_out']):.2f}")
            if start > 0:
                ms = int(start * 1000)
                chain.append(f"adelay={ms}|{ms}")
            label = f"{name}{j}"
            graph.append(f"[{idx}:a]" + ",".join(chain) + f"[{label}]")
            audio_labels.append(label)
    if len(audio_labels) > 1:
        graph.append("".join(f"[{x}]" for x in audio_labels) +
                     f"amix=inputs={len(audio_labels)}:duration=first:"
                     "dropout_transition=0:normalize=0[amix]")
        cur_a = "amix"

    # 母带
    master = project.get("master") or {}
    mchain = [f"atrim=0:{total:.3f}", "asetpts=PTS-STARTPTS"]
    if master.get("loudnorm", True):
        mchain.append("loudnorm=I=-14:TP=-1.5:LRA=11")
    mchain.append(f"volume={float(master.get('volume', 1)):.3f}")
    mchain.append("alimiter=limit=0.95")
    graph.append(f"[{cur_a}]" + ",".join(mchain) + "[aout]")
    graph.append(f"[{cur_v}]trim=0:{total:.3f},setpts=PTS-STARTPTS[vout]")

    export = project.get("export") or {}
    codec = "libx265" if export.get("codec") == "h265" else "libx264"
    args = [_exe("ffmpeg"), "-y", "-hide_banner", "-loglevel", "error",
            "-progress", "pipe:1", "-nostats"] + inputs + [
            "-filter_complex", ";".join(graph),
            "-map", "[vout]", "-map", "[aout]",
            "-c:v", codec, "-preset", str(export.get("preset", "medium")),
            "-crf", str(int(export.get("crf", 20))),
            "-pix_fmt", "yuv420p", "-r", str(fps),
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
            "-movflags", "+faststart", "-t", f"{total:.3f}", str(out_path)]
    return args, total


def render(project, out_path=None, on_progress=None):
    """渲染成片，on_progress(0-1)。返回输出路径。"""
    out = Path(out_path) if out_path else \
        output_dir() / f"{project.get('name') or 'edited'}.mp4"
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="las-edit-") as tmp:
        args, total = build_command(project, out, tmp)
        kw = {}
        if os.name == "nt":
            kw["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        proc = subprocess.Popen(args, stdin=subprocess.DEVNULL,
                                stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, text=True, **kw)
        tail = []
        for line in proc.stdout:
            if line.startswith("out_time_ms=") and on_progress and total:
                try:
                    done = int(line.split("=", 1)[1]) / 1_000_000
                    on_progress(min(0.99, done / total))
                except ValueError:
                    pass
        err = proc.stderr.read()
        proc.stdout.close()
        proc.stderr.close()
        proc.wait()
        if proc.returncode != 0:
            raise RuntimeError((err or "ffmpeg 渲染失败")[-800:])
    if on_progress:
        on_progress(1.0)
    return str(out)


def _cache_file(src, tag, ext):
    d = output_dir() / ".thumbs"
    d.mkdir(parents=True, exist_ok=True)
    key = hashlib.md5(f"{src}|{tag}".encode()).hexdigest()[:16]
    return d / f"{key}{ext}"


def thumbnail(src, at=0.5, width=320):
    out = _cache_file(src, f"thumb{at}-{width}", ".jpg")
    if not out.exists():
        if Path(str(src)).suffix.lower() in IMAGE_EXT:
            args = ["-i", str(src)]
        else:
            args = ["-ss", str(at), "-i", str(src)]
        r = _run([_exe("ffmpeg"), "-y", "-loglevel", "error"] + args +
                 ["-frames:v", "1", "-vf", f"scale={width}:-2", str(out)])
        if r.returncode != 0:
            raise RuntimeError("缩略图生成失败")
    return str(out)


def waveform(src, width=900, height=90):
    out = _cache_file(src, f"wave{width}x{height}", ".png")
    if not out.exists():
        r = _run([_exe("ffmpeg"), "-y", "-loglevel", "error", "-i", str(src),
                  "-filter_complex",
                  f"aformat=channel_layouts=mono,showwavespic="
                  f"s={width}x{height}:colors=0x0071e3",
                  "-frames:v", "1", str(out)])
        if r.returncode != 0:
            raise RuntimeError("波形生成失败（文件可能没有音轨）")
    return str(out)


def demo_project():
    """生成示例素材+工程，供一键体验专业剪辑。"""
    d = output_dir() / "demo"
    d.mkdir(parents=True, exist_ok=True)
    specs = [
        ("clip1.mp4", "testsrc2=size=1280x720:rate=30:duration=4",
         "sine=frequency=440:duration=4"),
        ("clip2.mp4", "gradients=size=1280x720:rate=30:duration=4:"
         "c0=0x0a84ff:c1=0xbf5af2:c2=0xff9f0a:c3=0x30d158",
         "sine=frequency=660:duration=4"),
        ("clip3.mp4", "mandelbrot=size=1280x720:rate=30", None),
    ]
    paths = {}
    for name, vsrc, asrc in specs:
        p = d / name
        if not p.exists():
            args = [_exe("ffmpeg"), "-y", "-loglevel", "error",
                    "-f", "lavfi", "-i", vsrc]
            if asrc:
                args += ["-f", "lavfi", "-i", asrc, "-shortest"]
            args += ["-t", "4", "-c:v", "libx264", "-pix_fmt", "yuv420p"]
            if asrc:
                args += ["-c:a", "aac"]
            r = _run(args + [str(p)], timeout=180)
            if r.returncode != 0:
                raise RuntimeError(r.stderr.decode("utf-8", "replace")[-400:])
        paths[name] = str(p)
    music = d / "music.wav"
    if not music.exists():
        _run([_exe("ffmpeg"), "-y", "-loglevel", "error", "-f", "lavfi",
              "-i", "sine=frequency=262:duration=12", "-af",
              "volume=0.4,tremolo=f=2:d=0.6", str(music)])
    srt = d / "demo.srt"
    srt.write_text("1\n00:00:00,300 --> 00:00:03,500\n欢迎使用专业剪辑\n\n"
                   "2\n00:00:04,200 --> 00:00:07,500\n多轨时间线 · 转场 · 调色\n\n"
                   "3\n00:00:08,200 --> 00:00:11,500\n字幕与音乐一键混音导出\n",
                   encoding="utf-8")
    return {
        "name": "示例工程", "width": 1920, "height": 1080, "fps": 30,
        "tracks": {
            "main": [
                {"id": "m1", "src": paths["clip1.mp4"], "start": 0,
                 "in": 0, "out": 4, "grade": "vivid", "volume": 0.7},
                {"id": "m2", "src": paths["clip2.mp4"], "start": 3.4,
                 "in": 0, "out": 4, "grade": "film", "volume": 0.7,
                 "transition": {"type": "smoothleft", "duration": 0.6}},
                {"id": "m3", "src": paths["clip3.mp4"], "start": 6.8,
                 "in": 0, "out": 4, "grade": "teal_orange",
                 "transition": {"type": "circleopen", "duration": 0.6}},
            ],
            "overlay": [
                {"id": "o1", "src": paths["clip2.mp4"], "start": 1,
                 "in": 0, "out": 3, "scale": 0.3, "x": 0.68, "y": 0.05,
                 "opacity": 0.92},
            ],
            "text": [
                {"id": "t1", "text": "专业剪辑", "start": 0.3, "duration": 3,
                 "size": 72, "color": "#ffffff", "bg": "#000000",
                 "x": 0.5, "y": 0.12},
                {"id": "t2", "text": "LOCAL AI STUDIO", "start": 7.5,
                 "duration": 3.5, "size": 44, "color": "#ffd60a",
                 "bg": "#000000", "x": 0.5, "y": 0.85},
            ],
            "music": [
                {"id": "mu1", "src": str(music), "start": 0, "in": 0,
                 "out": 11, "volume": 0.35, "fade_in": 0.8, "fade_out": 1.5},
            ],
            "voice": [],
        },
        "subtitles": {"path": str(srt), "size": 20, "color": "#ffffff",
                      "outline": 2, "margin_v": 36},
        "master": {"loudnorm": True, "volume": 1},
        "export": {"crf": 20, "codec": "h264", "preset": "medium"},
    }
