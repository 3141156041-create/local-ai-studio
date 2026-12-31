# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-aa82846e-f005999f
"""专业绘画引擎：图层工程合成、修图滤镜、AI 生成（ComfyUI / SD WebUI）。

零依赖：图层合成与修图走本机 ffmpeg；AI 生成走本机 ComfyUI
(127.0.0.1:8188) 或 Stable Diffusion WebUI (127.0.0.1:7860) 的官方 API，
检测不到引擎如实报错并给安装引导，绝不假装能跑。
示例工程用内置栅格器生成（纯标准库 PNG 编码），无引擎也能体验图层。
"""
import base64
import json
import math
import os
import shutil
import struct
import subprocess
import tempfile
import time
import urllib.parse
import urllib.request
import uuid
import zlib
from pathlib import Path

from . import engines
from .engines import ENGINE_GUIDE, output_dir

BRUSHES = ["brush", "pencil", "marker", "watercolor", "airbrush", "spray",
           "eraser", "clone", "smudge", "blur_brush", "fill", "eyedropper",
           "line", "rect", "ellipse", "text", "move", "select"]
BLEND_MODES = ["normal", "multiply", "screen", "overlay", "darken",
               "lighten", "soft-light", "hard-light", "difference",
               "color-dodge", "color-burn", "hue", "saturation", "color",
               "luminosity"]
# 前端 canvas globalCompositeOperation 与 ffmpeg blend 的共同子集映射
_FFMPEG_BLEND = {"multiply": "multiply", "screen": "screen",
                 "overlay": "overlay", "darken": "darken",
                 "lighten": "lighten", "soft-light": "softlight",
                 "hard-light": "hardlight", "difference": "difference",
                 "color-dodge": "dodge", "color-burn": "burn"}
FILTERS = ["adjust", "blur", "sharpen", "grayscale", "sepia", "invert",
           "posterize", "pixelate", "vignette", "denoise", "auto",
           "temperature", "hue", "edges", "emboss", "oil"]
STYLES = {
    "none": ("", ""),
    "anime": (", anime style, clean lineart, vibrant colors, detailed",
              "blurry, deformed, extra fingers, lowres"),
    "photo": (", photorealistic, 85mm lens, natural light, ultra detailed",
               "cartoon, painting, deformed, blurry"),
    "ink": (", chinese ink painting, rice paper texture, elegant brushwork",
            "photo, 3d render, neon"),
    "oil": (", oil painting, visible brushstrokes, canvas texture",
            "photo, flat, digital"),
    "watercolor": (", watercolor painting, soft edges, paper texture",
                   "photo, harsh lines"),
    "cyberpunk": (", cyberpunk, neon lights, rain, cinematic",
                  "daylight, plain, blurry"),
    "pixel": (", pixel art, 16-bit game sprite, crisp pixels",
              "smooth, photo, blurry"),
    "comic": (", comic book panel, bold outlines, halftone shading",
              "photo, blurry, deformed"),
    "3d": (", 3d render, octane render, soft studio lighting, detailed",
           "flat, sketch, blurry"),
}
CANVAS_PRESETS = {"1024×1024": (1024, 1024), "1920×1080 横屏": (1920, 1080),
                  "1080×1920 竖屏": (1080, 1920), "1080×1350 小红书": (1080, 1350),
                  "2048×2048 高清": (2048, 2048), "800×600": (800, 600)}


# --------------------------------------------------------------- 基础工具
def _ffmpeg():
    path = shutil.which("ffmpeg")
    if not path:
        raise RuntimeError(ENGINE_GUIDE["ffmpeg"])
    return path


def _run(args, timeout=300):
    kw = {}
    if os.name == "nt":
        kw["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    r = subprocess.run(args, stdin=subprocess.DEVNULL, capture_output=True,
                       timeout=timeout, **kw)
    if r.returncode != 0:
        tail = r.stderr.decode("utf-8", "replace").strip().splitlines()
        raise RuntimeError("ffmpeg 处理失败：" + (tail[-1] if tail else "未知"))
    return r


def decode_data_url(data):
    """data:image/...;base64,xxxx -> bytes；也接受纯 base64。"""
    text = str(data or "")
    if "," in text and text.strip().lower().startswith("data:"):
        text = text.split(",", 1)[1]
    return base64.b64decode(text)


def encode_data_url(raw, mime="image/png"):
    return f"data:{mime};base64," + base64.b64encode(raw).decode()


def _clamp(v, lo, hi, default):
    try:
        return max(lo, min(hi, float(v)))
    except (TypeError, ValueError):
        return default


# --------------------------------------------------------------- 工程校验
def validate_project(project):
    errors = []
    if not isinstance(project, dict):
        return ["工程格式不对"]
    w = int(_clamp(project.get("width"), 16, 8192, 0))
    h = int(_clamp(project.get("height"), 16, 8192, 0))
    if not w or not h:
        errors.append("画布尺寸不对（16~8192）")
    layers = project.get("layers")
    if not isinstance(layers, list) or not layers:
        errors.append("至少要有一个图层")
        return errors
    if len(layers) > 64:
        errors.append("图层最多 64 个")
    for i, layer in enumerate(layers):
        if not isinstance(layer, dict):
            errors.append(f"第 {i + 1} 个图层格式不对")
            continue
        if layer.get("blend", "normal") not in BLEND_MODES:
            errors.append(f"图层「{layer.get('name', i)}」混合模式不支持")
        data = layer.get("data") or ""
        if data and not str(data).startswith("data:image/"):
            errors.append(f"图层「{layer.get('name', i)}」数据不是图片")
    return errors


def flatten_project(project, out_path=None):
    """图层工程 -> 合成 PNG（尊重可见/不透明度/混合模式/偏移缩放）。"""
    errors = validate_project(project)
    if errors:
        raise ValueError("；".join(errors))
    w = int(project["width"])
    h = int(project["height"])
    layers = [l for l in project["layers"] if l.get("visible", True)]
    if not layers:
        raise ValueError("没有可见图层")
    out = Path(out_path) if out_path else \
        output_dir() / f"painting-{int(time.time())}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        inputs, filters = [], []
        for i, layer in enumerate(layers):
            data = layer.get("data") or ""
            if data:
                p = Path(tmp) / f"layer{i}.png"
                p.write_bytes(decode_data_url(data))
            else:
                p = None
            inputs.append((layer, p))
        args = [_ffmpeg(), "-y", "-loglevel", "error",
                "-f", "lavfi", "-i",
                f"color=c=black@0:s={w}x{h},format=rgba"]
        for layer, p in inputs:
            if p:
                args += ["-i", str(p)]
            else:
                color = str(layer.get("fill") or "#ffffff").lstrip("#")[:6]
                args += ["-f", "lavfi", "-i",
                         f"color=c=0x{color}:s={w}x{h},format=rgba"]
        cur = "0:v"
        for i, (layer, _p) in enumerate(inputs, start=1):
            opacity = _clamp(layer.get("opacity", 1), 0, 1, 1)
            scale = _clamp(layer.get("scale", 1), 0.05, 8, 1)
            x = int(_clamp(layer.get("x", 0), -w, w, 0))
            y = int(_clamp(layer.get("y", 0), -h, h, 0))
            lw, lh = max(1, round(w * scale)), max(1, round(h * scale))
            filters.append(
                f"[{i}:v]scale={lw}:{lh}:flags=lanczos,format=rgba,"
                f"colorchannelmixer=aa={opacity:.3f}[l{i}]")
            blend = _FFMPEG_BLEND.get(layer.get("blend", "normal"))
            if blend and i > 1 or blend and x == 0 and y == 0 and scale == 1:
                # blend 需要同尺寸：先把图层铺到画布大小再混合
                filters.append(
                    f"color=c=black@0:s={w}x{h},format=rgba[pad{i}];"
                    f"[pad{i}][l{i}]overlay={x}:{y}:format=auto[pl{i}];"
                    f"[{cur}][pl{i}]blend=all_mode={blend}:all_opacity=1"
                    f"[c{i}]")
            else:
                filters.append(f"[{cur}][l{i}]overlay={x}:{y}:format=auto[c{i}]")
            cur = f"c{i}"
        args += ["-filter_complex", ";".join(filters),
                 "-map", f"[{cur}]", "-frames:v", "1", str(out)]
        _run(args)
    return str(out)


# --------------------------------------------------------------- 修图滤镜
def _filter_chain(name, p):
    if name == "adjust":
        b = _clamp(p.get("brightness", 0), -0.6, 0.6, 0)
        c = _clamp(p.get("contrast", 1), 0.4, 2, 1)
        s = _clamp(p.get("saturation", 1), 0, 3, 1)
        g = _clamp(p.get("gamma", 1), 0.4, 2.5, 1)
        return (f"eq=brightness={b}:contrast={c}:saturation={s}:gamma={g}")
    if name == "blur":
        return f"gblur=sigma={_clamp(p.get('amount', 4), 0.5, 40, 4)}"
    if name == "sharpen":
        a = _clamp(p.get("amount", 1.2), 0.2, 4, 1.2)
        return f"unsharp=5:5:{a}:5:5:0"
    if name == "grayscale":
        return "hue=s=0,eq=contrast=1.05"
    if name == "sepia":
        return ("colorchannelmixer=.393:.769:.189:0:.349:.686:.168:0:"
                ".272:.534:.131")
    if name == "invert":
        return "negate"
    if name == "posterize":
        levels = int(_clamp(p.get("levels", 5), 2, 16, 5))
        step = 255 // (levels - 1)
        return f"lutrgb=r='trunc(val/{step})*{step}':" \
               f"g='trunc(val/{step})*{step}':b='trunc(val/{step})*{step}'"
    if name == "pixelate":
        size = int(_clamp(p.get("size", 12), 2, 80, 12))
        return (f"scale=iw/{size}:ih/{size}:flags=neighbor,"
                f"scale=iw*{size}:ih*{size}:flags=neighbor")
    if name == "vignette":
        return f"vignette=angle={_clamp(p.get('amount', 0.7), 0.1, 1.5, 0.7)}"
    if name == "denoise":
        a = _clamp(p.get("amount", 6), 1, 20, 6)
        return f"hqdn3d={a}:{a}:{a * 1.5}:{a * 1.5}"
    if name == "auto":
        return "normalize,eq=saturation=1.12:contrast=1.05,unsharp=5:5:0.6"
    if name == "temperature":
        k = int(_clamp(p.get("kelvin", 6500), 2500, 12000, 6500))
        return f"colortemperature=temperature={k}"
    if name == "hue":
        deg = _clamp(p.get("degrees", 30), -180, 180, 30)
        sat = _clamp(p.get("saturation", 1), 0, 3, 1)
        return f"hue=h={deg}:s={sat}"
    if name == "edges":
        return "edgedetect=low=0.1:high=0.4,negate"
    if name == "emboss":
        return ("convolution='-2 -1 0 -1 1 1 0 1 2:-2 -1 0 -1 1 1 0 1 2:"
                "-2 -1 0 -1 1 1 0 1 2:-2 -1 0 -1 1 1 0 1 2',hue=s=0")
    if name == "oil":
        return "gblur=sigma=1.2,eq=saturation=1.25:contrast=1.08,unsharp=3:3:0.8"
    raise ValueError(f"未知滤镜：{name}")


def apply_filter(image_data, name, params=None):
    """对一张图（dataURL）施加修图滤镜，返回新 dataURL。"""
    if name not in FILTERS:
        raise ValueError(f"未知滤镜：{name}")
    chain = _filter_chain(name, params or {})
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "in.png"
        dst = Path(tmp) / "out.png"
        src.write_bytes(decode_data_url(image_data))
        _run([_ffmpeg(), "-y", "-loglevel", "error", "-i", str(src),
              "-vf", chain + ",format=rgba", "-frames:v", "1", str(dst)])
        return encode_data_url(dst.read_bytes())


def resize_image(image_data, scale=2.0, width=0, height=0):
    """放大/缩放（Lanczos 高质量插值；AI 超分需 Real-ESRGAN 引擎）。"""
    scale = _clamp(scale, 0.1, 8, 2)
    if width and height:
        vf = f"scale={int(width)}:{int(height)}:flags=lanczos"
    else:
        vf = f"scale=iw*{scale}:ih*{scale}:flags=lanczos"
    with tempfile.TemporaryDirectory() as tmp:
        src, dst = Path(tmp) / "in.png", Path(tmp) / "out.png"
        src.write_bytes(decode_data_url(image_data))
        _run([_ffmpeg(), "-y", "-loglevel", "error", "-i", str(src),
              "-vf", vf + ",format=rgba", "-frames:v", "1", str(dst)])
        return encode_data_url(dst.read_bytes())


# --------------------------------------------------------------- AI 生成
def _styled(prompt, negative, style):
    suffix, extra_neg = STYLES.get(style or "none", ("", ""))
    full = (prompt or "").strip() + suffix
    neg = ", ".join(x for x in [(negative or "").strip(), extra_neg] if x)
    return full, neg


def _sd_generate(mode, prompt, negative, width, height, steps, cfg, seed,
                 denoise, init_image, mask):
    base = engines.SD_API
    payload = {"prompt": prompt, "negative_prompt": negative,
               "width": width, "height": height, "steps": steps,
               "cfg_scale": cfg, "seed": seed, "batch_size": 1}
    if mode == "txt2img":
        data = engines._post_json(base + "/sdapi/v1/txt2img", payload,
                                  timeout=1800)
    else:
        payload.update({"init_images": [decode_data_url(init_image) and
                                        init_image.split(",", 1)[-1]],
                        "denoising_strength": denoise,
                        "resize_mode": 1})
        if mode == "inpaint":
            if not mask:
                raise ValueError("局部重绘需要先涂抹蒙版区域")
            payload.update({"mask": mask.split(",", 1)[-1],
                            "inpainting_fill": 1, "inpaint_full_res": True})
        data = engines._post_json(base + "/sdapi/v1/img2img", payload,
                                  timeout=1800)
    images = data.get("images") or []
    if not images:
        raise RuntimeError("SD WebUI 没有返回图片，请检查模型是否已加载")
    return encode_data_url(base64.b64decode(images[0])), "Stable Diffusion WebUI"


def _comfy_upload(name, raw):
    boundary = "----localaistudio" + uuid.uuid4().hex
    body = (f"--{boundary}\r\nContent-Disposition: form-data; "
            f"name=\"image\"; filename=\"{name}\"\r\n"
            "Content-Type: image/png\r\n\r\n").encode() + raw + \
           f"\r\n--{boundary}--\r\n".encode()
    req = urllib.request.Request(
        engines.COMFY_API + "/upload/image", data=body,
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8", "replace"))["name"]


def _comfy_checkpoint():
    info = engines._get_json(engines.COMFY_API + "/object_info/"
                             "CheckpointLoaderSimple", timeout=5)
    try:
        names = info["CheckpointLoaderSimple"]["input"]["required"][
            "ckpt_name"][0]
    except Exception:
        names = []
    if not names:
        raise RuntimeError("ComfyUI 里还没有绘画模型（checkpoint），"
                           "请把模型放进 ComfyUI/models/checkpoints 后重启")
    return names[0]


def _comfy_generate(mode, prompt, negative, width, height, steps, cfg, seed,
                    denoise, init_image, mask):
    ckpt = _comfy_checkpoint()
    wf = {
        "1": {"class_type": "CheckpointLoaderSimple",
              "inputs": {"ckpt_name": ckpt}},
        "2": {"class_type": "CLIPTextEncode",
              "inputs": {"text": prompt, "clip": ["1", 1]}},
        "3": {"class_type": "CLIPTextEncode",
              "inputs": {"text": negative, "clip": ["1", 1]}},
        "6": {"class_type": "KSampler",
              "inputs": {"seed": seed if seed >= 0 else int(time.time()),
                         "steps": steps, "cfg": cfg,
                         "sampler_name": "euler", "scheduler": "normal",
                         "denoise": 1.0, "model": ["1", 0],
                         "positive": ["2", 0], "negative": ["3", 0]}},
        "7": {"class_type": "VAEDecode",
              "inputs": {"samples": ["6", 0], "vae": ["1", 2]}},
        "8": {"class_type": "SaveImage",
              "inputs": {"filename_prefix": "local-ai-studio",
                         "images": ["7", 0]}},
    }
    if mode == "txt2img":
        wf["4"] = {"class_type": "EmptyLatentImage",
                   "inputs": {"width": width, "height": height,
                              "batch_size": 1}}
        wf["6"]["inputs"]["latent_image"] = ["4", 0]
    else:
        if not init_image:
            raise ValueError("图生图/局部重绘需要先有画布内容")
        name = _comfy_upload("init.png", decode_data_url(init_image))
        wf["4"] = {"class_type": "LoadImage", "inputs": {"image": name}}
        wf["6"]["inputs"]["denoise"] = denoise
        if mode == "inpaint":
            if not mask:
                raise ValueError("局部重绘需要先涂抹蒙版区域")
            mname = _comfy_upload("mask.png", decode_data_url(mask))
            wf["9"] = {"class_type": "LoadImageMask",
                       "inputs": {"image": mname, "channel": "red"}}
            wf["5"] = {"class_type": "VAEEncodeForInpaint",
                       "inputs": {"pixels": ["4", 0], "vae": ["1", 2],
                                  "mask": ["9", 0], "grow_mask_by": 6}}
        else:
            wf["5"] = {"class_type": "VAEEncode",
                       "inputs": {"pixels": ["4", 0], "vae": ["1", 2]}}
        wf["6"]["inputs"]["latent_image"] = ["5", 0]
    queued = engines._post_json(engines.COMFY_API + "/prompt",
                                {"prompt": wf, "client_id": uuid.uuid4().hex},
                                timeout=60)
    prompt_id = queued.get("prompt_id")
    if not prompt_id:
        raise RuntimeError(f"ComfyUI 拒绝了任务：{queued}")
    deadline = time.time() + 1800
    while time.time() < deadline:
        history = engines._get_json(
            engines.COMFY_API + f"/history/{prompt_id}", timeout=5)
        entry = (history or {}).get(prompt_id)
        if entry and entry.get("outputs"):
            for node in entry["outputs"].values():
                for img in node.get("images", []):
                    q = urllib.parse.urlencode(
                        {"filename": img["filename"],
                         "subfolder": img.get("subfolder", ""),
                         "type": img.get("type", "output")})
                    with urllib.request.urlopen(
                            engines.COMFY_API + "/view?" + q,
                            timeout=60) as r:
                        return encode_data_url(r.read()), f"ComfyUI · {ckpt}"
        time.sleep(2)
    raise RuntimeError("ComfyUI 生成超时，请到 ComfyUI 界面查看队列")


def ai_generate(prompt, mode="txt2img", negative="", style="none",
                width=1024, height=1024, steps=25, cfg=7.0, seed=-1,
                denoise=0.65, init_image="", mask=""):
    """AI 生成：文生图 / 图生图 / 局部重绘。无引擎如实报错。"""
    if mode not in ("txt2img", "img2img", "inpaint"):
        raise ValueError(f"未知生成模式：{mode}")
    if not (prompt or "").strip():
        raise ValueError("请先写画面描述")
    full, neg = _styled(prompt, negative, style)
    width = int(_clamp(width, 256, 4096, 1024)) // 8 * 8
    height = int(_clamp(height, 256, 4096, 1024)) // 8 * 8
    steps = int(_clamp(steps, 1, 100, 25))
    cfg = _clamp(cfg, 1, 20, 7)
    denoise = _clamp(denoise, 0.05, 1, 0.65)
    seed = int(seed) if str(seed).lstrip("-").isdigit() else -1
    eng = engines.detect_engines()
    if eng["sdwebui"]:
        return _sd_generate(mode, full, neg, width, height, steps, cfg,
                            seed, denoise, init_image, mask)
    if eng["comfyui"]:
        return _comfy_generate(mode, full, neg, width, height, steps, cfg,
                               seed, denoise, init_image, mask)
    raise RuntimeError(ENGINE_GUIDE["comfy"] +
                       "。装好后回到这里，描述画面即可生成到新图层；"
                       "也可以先用「绘画提示词」把提示词准备好。")


# --------------------------------------------------------------- 示例工程
class _Raster:
    """极简 RGBA 栅格器：给示例工程分层作画（纯标准库）。"""

    def __init__(self, w, h):
        self.w, self.h = w, h
        self.px = bytearray(w * h * 4)

    def _set(self, x, y, rgba):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 4
            sr, sg, sb, sa = rgba
            if sa >= 255:
                self.px[i:i + 4] = bytes(rgba)
            elif sa:
                a = sa / 255
                for k, v in enumerate((sr, sg, sb)):
                    self.px[i + k] = int(v * a + self.px[i + k] * (1 - a))
                self.px[i + 3] = max(self.px[i + 3], sa)

    def fill(self, rgba):
        for y in range(self.h):
            for x in range(self.w):
                self._set(x, y, rgba)

    def rect(self, x0, y0, x1, y1, rgba):
        for y in range(max(0, y0), min(self.h, y1)):
            for x in range(max(0, x0), min(self.w, x1)):
                self._set(x, y, rgba)

    def circle(self, cx, cy, r, rgba):
        for y in range(cy - r, cy + r + 1):
            dx = int(math.sqrt(max(0, r * r - (y - cy) ** 2)))
            for x in range(cx - dx, cx + dx + 1):
                self._set(x, y, rgba)

    def polygon(self, points, rgba):
        ys = [p[1] for p in points]
        for y in range(max(0, min(ys)), min(self.h, max(ys) + 1)):
            nodes = []
            for (x0, y0), (x1, y1) in zip(points, points[1:] + points[:1]):
                if y0 == y1:
                    continue
                if min(y0, y1) <= y < max(y0, y1):
                    nodes.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
            nodes.sort()
            for a, b in zip(nodes[::2], nodes[1::2]):
                for x in range(max(0, int(a)), min(self.w, int(b) + 1)):
                    self._set(x, y, rgba)

    def line(self, x0, y0, x1, y1, rgba, width=3):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(steps + 1):
            x = int(x0 + (x1 - x0) * i / steps)
            y = int(y0 + (y1 - y0) * i / steps)
            self.circle(x, y, width // 2, rgba)

    def png(self):
        raw = b"".join(b"\x00" + bytes(self.px[y * self.w * 4:
                                               (y + 1) * self.w * 4])
                       for y in range(self.h))

        def chunk(tag, data):
            return (struct.pack(">I", len(data)) + tag + data +
                    struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

        ihdr = struct.pack(">IIBBBBB", self.w, self.h, 8, 6, 0, 0, 0)
        return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) +
                chunk(b"IDAT", zlib.compress(raw, 6)) +
                chunk(b"IEND", b""))


def demo_project(width=1024, height=1024):
    """示例工程：落日山海，分 4 个图层，可直接改、加笔刷、AI 重绘。"""
    w, h = int(width), int(height)
    sx, sy = w / 1024, h / 1024

    def P(x, y):
        return int(x * sx), int(y * sy)

    sky = _Raster(w, h)
    for y in range(h):  # 天空由上到下渐变（画作本身，非界面）
        t = y / max(1, h)
        sky.rect(0, y, w, y + 1,
                 (int(255 - 60 * t), int(214 - 90 * t), int(170 - 40 * t), 255))
    cx, cy = P(700, 330)
    sky.circle(cx, cy, int(120 * sx), (255, 236, 190, 90))
    sky.circle(cx, cy, int(82 * sx), (255, 183, 77, 255))
    for bx, by, s in ((180, 200, 26), (280, 150, 18), (820, 160, 20)):
        x, y = P(bx, by)
        sky.line(x - int(s * sx), y, x, y - int(s * 0.5 * sy), (90, 70, 80, 255), 4)
        sky.line(x, y - int(s * 0.5 * sy), x + int(s * sx), y, (90, 70, 80, 255), 4)

    far = _Raster(w, h)
    far.polygon([P(0, 640), P(220, 380), P(430, 560), P(640, 350),
                 P(880, 580), P(1024, 460), P(1024, 1024), P(0, 1024)],
                (122, 106, 150, 235))
    for px, py in ((220, 380), (640, 350)):
        x, y = P(px, py)
        far.polygon([(x - int(46 * sx), y + int(70 * sy)), (x, y),
                     (x + int(46 * sx), y + int(70 * sy)),
                     (x + int(14 * sx), y + int(52 * sy)),
                     (x - int(10 * sx), y + int(66 * sy))],
                    (250, 248, 255, 255))

    sea = _Raster(w, h)
    sea.rect(0, P(0, 680)[1], w, h, (38, 92, 130, 255))
    for i in range(26):
        y = int((710 + i * 12) * sy)
        x = int(((i * 173) % 860 + 40) * sx)
        sea.line(x, y, x + int((60 + (i % 5) * 22) * sx), y,
                 (255, 205, 130, 150), 4)
    gx, gy = P(700, 700)
    for i in range(16):
        y = gy + int(i * 19 * sy)
        half = int((26 + i * 7) * sx)
        sea.line(gx - half, y, gx + half, y, (255, 190, 100, 120), 5)

    boat = _Raster(w, h)
    bx, by = P(360, 790)
    boat.polygon([(bx - int(120 * sx), by), (bx + int(120 * sx), by),
                  (bx + int(78 * sx), by + int(46 * sy)),
                  (bx - int(78 * sx), by + int(46 * sy))], (70, 44, 34, 255))
    boat.line(bx, by, bx, by - int(190 * sy), (60, 40, 30, 255), 7)
    boat.polygon([(bx + int(8 * sx), by - int(186 * sy)),
                  (bx + int(8 * sx), by - int(16 * sy)),
                  (bx + int(104 * sx), by - int(16 * sy))],
                 (252, 248, 240, 255))
    boat.polygon([(bx - int(8 * sx), by - int(170 * sy)),
                  (bx - int(8 * sx), by - int(16 * sy)),
                  (bx - int(82 * sx), by - int(16 * sy))],
                 (240, 120, 90, 255))
    for fx in (-70, -20, 40):
        x = bx + int(fx * sx)
        boat.line(x - int(34 * sx), by + int(66 * sy),
                  x + int(34 * sx), by + int(66 * sy),
                  (220, 240, 250, 170), 4)

    def layer(name, raster, opacity=1.0, blend="normal"):
        return {"name": name, "visible": True, "locked": False,
                "opacity": opacity, "blend": blend, "x": 0, "y": 0,
                "scale": 1, "data": encode_data_url(raster.png())}

    return {"name": "落日山海（示例）", "width": w, "height": h,
            "layers": [layer("天空与落日", sky), layer("远山", far),
                       layer("海面", sea), layer("小船", boat)]}
