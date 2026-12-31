# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-aa82846e-f005999f
"""简约桌面窗口：本机服务 + 应用模式窗口，关窗自动退出，不闪退。"""
import gzip
import json
import os
import shutil
import subprocess
import sys
import threading
import time
import urllib.parse
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from . import ai_edit, editor as editor_engine, painter, trust
from . import engines
from .app_html import HTML
from .catalog import TOOL_BY_ID, TOOLS, best_model
from .evolve import Evolve
from .hardware import detect
from .i18n import DEFAULT_LANG, UI, normalize_lang

TITLE = "Local AI Studio"
_ICON_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">'
    '<rect width="1024" height="1024" rx="228" fill="#0a84ff"/>'
    '<g fill="#fff"><path d="M400 330 L700 512 L400 694 Z"/>'
    '<circle cx="760" cy="300" r="46"/><circle cx="290" cy="760" r="34"/>'
    '</g></svg>')
_hw = None
_evolve = None
_engines = None
_engines_at = 0.0
_last_ping = time.time()
_render_jobs = {}
_MEDIA_TYPES = {".mp4": "video/mp4", ".mov": "video/quicktime",
                ".webm": "video/webm", ".mkv": "video/x-matroska",
                ".mp3": "audio/mpeg", ".wav": "audio/wav",
                ".m4a": "audio/mp4", ".jpg": "image/jpeg",
                ".jpeg": "image/jpeg", ".png": "image/png",
                ".webp": "image/webp", ".gif": "image/gif"}


def start_render(project):
    job_id = str(int(time.time() * 1000))
    job = {"progress": 0.0, "done": False, "out": "", "error": ""}
    _render_jobs[job_id] = job

    def work():
        try:
            job["out"] = editor_engine.render(
                project, on_progress=lambda p: job.update(progress=p))
        except Exception as exc:
            job["error"] = str(exc)
        job["done"] = True

    threading.Thread(target=work, daemon=True).start()
    return job_id


def evolve():
    global _evolve
    if _evolve is None:
        _evolve = Evolve()
    return _evolve


def hardware(refresh=False):
    global _hw
    if _hw is None or refresh:
        _hw = detect()
    return _hw


def render_html(lang=DEFAULT_LANG):
    return (HTML.replace("__UI_JSON__",
                         json.dumps(UI, ensure_ascii=False).replace(
                             "</", "<\\/"))
            .replace("__ICON_URI__", urllib.parse.quote(_ICON_SVG, safe=""))
            .replace("__DEFAULT_LANG__", normalize_lang(lang)))


def cached_engines(refresh=False):
    """引擎检测缓存 20 秒：切页/反馈不再反复探活卡顿。"""
    global _engines, _engines_at
    if refresh or _engines is None or time.time() - _engines_at > 20:
        _engines = engines.detect_engines()
        _engines_at = time.time()
    return _engines


def status(refresh=False):
    hw = hardware(refresh)
    eng = cached_engines(refresh)
    tools = []
    for tool in TOOLS:
        st, note = engines.tool_status(tool, hw, eng)
        rec = best_model(hw, tool["model_task"], eng["ollama_models"]) \
            if tool["model_task"] else None
        tools.append({**tool, "status": st, "note": note,
                      "recommended_model": rec})
    ev = evolve()
    return {
        "hardware": {"os": hw.os_name, "cpu": hw.cpu,
                     "cpu_cores": hw.cpu_cores, "ram_gb": hw.ram_gb,
                     "gpu": hw.gpu, "vram_gb": hw.effective_vram,
                     "disk_free_gb": hw.disk_free_gb, "model": hw.model,
                     "detected": hw.detected},
        "engines": eng, "tools": tools, "evolve": ev.level(),
        "memories": ev.data["memories"][-20:],
    }


def run_tool(tool_id, user_input, file_path="", lang=DEFAULT_LANG):
    tool = TOOL_BY_ID.get(tool_id)
    if not tool:
        raise ValueError("未知工具")
    ev = evolve()
    ev.record_history(tool_id, user_input or file_path)
    eng = cached_engines()
    hw = hardware()

    if tool_id == "subtitle" and user_input.strip():
        srt = engines.srt_from_script(user_input)
        out = engines.output_dir() / "subtitles.srt"
        out.write_text(srt, encoding="utf-8")
        return {"result": srt + f"\n已保存：{out}", "model": ""}

    if tool_id == "pro_painter":
        return {"result": "请点左侧「专业绘画」进入图层画布：笔刷、图层、"
                          "AI 生成（文生图/图生图/局部重绘）与修图都在里面。",
                "model": "builtin"}
    if tool_id == "pro_editor":
        return {"result": "请点左侧「专业剪辑」进入多轨时间线编辑器："
                          "拖拽片段、转场、调色、字幕、音乐混音后一键导出。",
                "model": "ffmpeg"}

    if tool_id == "cite_guard":
        sources = ""
        if file_path.strip() and Path(file_path.strip()).is_file():
            sources = Path(file_path.strip()).read_text(
                encoding="utf-8", errors="replace")
        report = trust.check_answer(user_input, sources)
        text = trust.format_check(report, lang)
        hits = ev.search_knowledge(user_input[:200])
        if hits:
            text += "\n\n本地知识库相关条目：\n" + "\n".join(
                f"· {h['title']}：{h['text'][:80]}" for h in hits[:3])
        model = engines.pick_installed_model(eng["ollama_models"])
        if model:
            try:
                review, used = engines.llm_generate(
                    "你是事实核查员。指出以下AI回答中可能编造、"
                    "无出处或自相矛盾之处，没有就直说；不要编造新事实：\n"
                    + user_input[:4000], model=model)
                return {"result": text + "\n\n本地大模型复核：\n" + review,
                        "model": used}
            except Exception:
                pass
        return {"result": text, "model": "builtin"}
    if tool_id == "ai_label":
        result = trust.make_label(user_input, file_path,
                                  engines.output_dir())
        return {"result": trust.format_label(result, lang),
                "model": "builtin"}
    if tool_id == "fit_check":
        result = trust.fit_check(user_input, hw)
        return {"result": trust.format_fit(result, lang),
                "model": "builtin"}

    if tool["engine"] == "ffmpeg":
        op = {"trim": "trim", "merge": "merge", "compress": "compress",
              "vertical": "vertical", "gif": "gif", "speed": "speed",
              "extract_audio": "extract_audio", "denoise": "denoise",
              "cover": "cover", "burn_subtitle": "burn_subtitle",
              "slideshow": "slideshow"}[tool_id]
        src = file_path.strip() or user_input.strip()
        if not src:
            raise ValueError("请填写文件路径")
        params = {}
        if tool_id == "burn_subtitle":
            params["srt"] = user_input.strip()
        out = engines.media_op(op, src, params)
        return {"result": f"完成：{out}", "model": "ffmpeg"}

    if tool["engine"] in ("comfy", "comfy_video"):
        if not (eng["comfyui"] or eng["sdwebui"]):
            raise RuntimeError(engines.ENGINE_GUIDE["comfy"])
        raise RuntimeError("已检测到绘画引擎，请在引擎界面选择模型生成；"
                           "本工具箱已为你准备好提示词（用「绘画提示词」）")

    if tool["engine"] in ("whisper", "ocr", "rembg", "upscale", "tts"):
        st, note = engines.tool_status(tool, hw, eng)
        if st != "ready":
            raise RuntimeError(note)
        return {"result": _run_external(tool_id, user_input, file_path),
                "model": tool["engine"]}

    # 大模型类（含漫剧/进化/文档问答）
    if tool_id == "comic_drama":
        prompt = engines.COMIC_PROMPT.format(input=user_input)
    elif tool_id == "prompt_opt":
        optimized = ev.optimize_prompt(user_input, tool_id)
        if eng["ollama_models"]:
            text, model = engines.llm_generate(
                "把以下提示词再优化一版，只输出优化后的提示词：\n" + optimized,
                model=engines.pick_installed_model(eng["ollama_models"]))
            return {"result": text, "model": model}
        return {"result": optimized, "model": "规则引擎（装模型后更强）"}
    elif tool_id == "doc_qa":
        prompt = ("根据知识库内容回答问题，没有依据就直说不知道。\n问题："
                  + user_input)
    else:
        prompt = tool["template"].format(input=user_input)

    context = ev.build_context(user_input)
    if context:
        prompt = context + "\n\n" + prompt
    model = engines.pick_installed_model(eng["ollama_models"],
                                         tool["model_task"] or "chat")
    text, used = engines.llm_generate(prompt, model=model)
    if tool_id == "comic_drama":
        panels = engines.parse_storyboard(text)
        if panels:
            srt = engines.comic_srt(panels)
            out = engines.output_dir() / "comic-subtitles.srt"
            out.write_text(srt, encoding="utf-8")
            text += (f"\n\n—— 已解析 {len(panels)} 格分镜，字幕保存到 {out}。"
                     "把每格画面提示词拿去「AI绘画」出图，再用「图片成片」"
                     "合成竖屏漫剧。")
    return {"result": text, "model": used}


def _run_external(tool_id, user_input, file_path):
    src = (file_path or user_input).strip()
    if tool_id == "tts":
        out = engines.output_dir() / "voice.wav"
        if shutil.which("piper"):
            raise RuntimeError("已检测到 Piper，请在设置里选择语音模型后合成")
        if shutil.which("say"):
            subprocess.run(["say", "-o", str(out), user_input], check=True)
            return f"完成：{out}"
        exe = shutil.which("espeak-ng") or shutil.which("espeak")
        subprocess.run([exe, "-w", str(out), user_input], check=True)
        return f"完成：{out}"
    if not src or not Path(src).exists():
        raise ValueError("文件不存在，请填写正确路径")
    if tool_id == "ocr":
        r = subprocess.run(["tesseract", src, "stdout", "-l", "chi_sim+eng"],
                           capture_output=True, timeout=120)
        return r.stdout.decode("utf-8", "replace") or "未识别到文字"
    if tool_id == "rembg":
        out = str(engines.output_dir() / (Path(src).stem + "-nobg.png"))
        subprocess.run(["rembg", "i", src, out], check=True, timeout=600)
        return f"完成：{out}"
    if tool_id == "whisper":
        out_dir = engines.output_dir()
        exe = shutil.which("whisper") or shutil.which("faster-whisper")
        subprocess.run([exe, src, "--output_dir", str(out_dir),
                        "--output_format", "srt"], check=True, timeout=3600)
        return f"字幕已生成到 {out_dir}"
    raise RuntimeError("该引擎需在其自身界面运行")


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def _send(self, code, body, ctype="application/json; charset=utf-8"):
        data = body if isinstance(body, bytes) else body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        if len(data) > 4096 and "gzip" in self.headers.get(
                "Accept-Encoding", ""):
            data = gzip.compress(data, compresslevel=6)
            self.send_header("Content-Encoding", "gzip")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _send_file(self, file_path):
        p = Path(file_path)
        ctype = _MEDIA_TYPES.get(p.suffix.lower())
        if not ctype or not p.is_file():
            self._send(404, json.dumps({"error": "not found"}))
            return
        size = p.stat().st_size
        start, end = 0, size - 1
        rng = self.headers.get("Range", "")
        if rng.startswith("bytes="):
            lo, _, hi = rng[6:].partition("-")
            start = int(lo) if lo else 0
            end = int(hi) if hi else size - 1
            end = min(end, size - 1)
        self.send_response(206 if rng else 200)
        self.send_header("Content-Type", ctype)
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(end - start + 1))
        if rng:
            self.send_header("Content-Range",
                             f"bytes {start}-{end}/{size}")
        self.end_headers()
        with p.open("rb") as fh:
            fh.seek(start)
            remaining = end - start + 1
            while remaining > 0:
                chunk = fh.read(min(262144, remaining))
                if not chunk:
                    break
                self.wfile.write(chunk)
                remaining -= len(chunk)

    def do_GET(self):
        global _last_ping
        path = urllib.parse.urlparse(self.path)
        query = urllib.parse.parse_qs(path.query)
        try:
            if path.path == "/":
                self._send(200, render_html(), "text/html; charset=utf-8")
            elif path.path == "/api/ping":
                _last_ping = time.time()
                self._send(200, "{}")
            elif path.path == "/api/status":
                refresh = "refresh=1" in path.query
                self._send(200, json.dumps(status(refresh),
                                           ensure_ascii=False))
            elif path.path == "/api/media":
                self._send_file(query.get("path", [""])[0])
            elif path.path == "/api/thumb":
                self._send_file(editor_engine.thumbnail(
                    query.get("path", [""])[0],
                    float(query.get("at", ["0.5"])[0])))
            elif path.path == "/api/wave":
                self._send_file(editor_engine.waveform(
                    query.get("path", [""])[0]))
            elif path.path == "/api/editor/job":
                job = _render_jobs.get(query.get("id", [""])[0])
                if job is None:
                    self._send(404, json.dumps({"error": "job not found"}))
                else:
                    self._send(200, json.dumps(job, ensure_ascii=False))
            else:
                self._send(404, json.dumps({"error": "not found"}))
        except Exception as exc:
            self._send(400, json.dumps({"error": str(exc)},
                                       ensure_ascii=False))

    def do_POST(self):
        try:
            length = int(self.headers.get("Content-Length") or 0)
            body = json.loads(self.rfile.read(length) or b"{}")
            ev = evolve()
            if self.path == "/api/run":
                result = run_tool(body.get("tool", ""), body.get("input", ""),
                                  body.get("file", ""),
                                  body.get("lang", DEFAULT_LANG))
            elif self.path == "/api/optimize":
                result = {"prompt": ev.optimize_prompt(
                    body.get("prompt", ""), body.get("tool", ""))}
            elif self.path == "/api/feedback":
                ev.feedback(body.get("tool", ""), body.get("prompt", ""),
                            body.get("result", ""), body.get("rating", 1))
                result = {"ok": True, "evolve": ev.level()}
            elif self.path == "/api/remember":
                ev.remember(body.get("text", ""))
                result = {"ok": True, "evolve": ev.level()}
            elif self.path == "/api/knowledge":
                n = ev.add_knowledge(body.get("title", "笔记"),
                                     body.get("text", ""))
                result = {"ok": True, "chunks": n, "evolve": ev.level()}
            elif self.path == "/api/pull":
                result = {"status": engines.ollama_pull(body.get("tag", ""))}
            elif self.path == "/api/editor/probe":
                result = editor_engine.probe(body.get("path", ""))
            elif self.path == "/api/editor/demo":
                result = {"project": editor_engine.demo_project()}
            elif self.path == "/api/editor/validate":
                project = body.get("project") or {}
                result = {"errors": editor_engine.validate(project),
                          "duration": editor_engine.project_duration(project)}
            elif self.path in ("/api/editor/ai-auto",
                               "/api/editor/ai-subtitle",
                               "/api/editor/ai-voice",
                               "/api/editor/ai-comic"):
                project = body.get("project") or {}
                text = body.get("input", "")
                if self.path.endswith("ai-auto"):
                    project, msg = ai_edit.auto_edit(project)
                    result = {"project": project, "message": msg}
                elif self.path.endswith("ai-subtitle"):
                    project, msg = ai_edit.ai_subtitle(project, text)
                    result = {"project": project, "message": msg}
                elif self.path.endswith("ai-voice"):
                    project, msg = ai_edit.ai_voice(project, text)
                    result = {"project": project, "message": msg}
                else:
                    project, msg = ai_edit.ai_comic(project, text)
                    result = {"project": project, "message": msg,
                              "auto_export": True}
            elif self.path == "/api/painter/demo":
                result = {"project": painter.demo_project(
                    int(body.get("width") or 1024),
                    int(body.get("height") or 1024))}
            elif self.path == "/api/painter/validate":
                result = {"errors": painter.validate_project(
                    body.get("project") or {})}
            elif self.path == "/api/painter/flatten":
                out = painter.flatten_project(body.get("project") or {})
                result = {"out": out, "image": painter.encode_data_url(
                    Path(out).read_bytes())}
            elif self.path == "/api/painter/filter":
                result = {"image": painter.apply_filter(
                    body.get("image", ""), body.get("filter", ""),
                    body.get("params") or {})}
            elif self.path == "/api/painter/resize":
                result = {"image": painter.resize_image(
                    body.get("image", ""), body.get("scale", 2),
                    int(body.get("width") or 0),
                    int(body.get("height") or 0))}
            elif self.path == "/api/painter/ai":
                image, engine = painter.ai_generate(
                    body.get("prompt", ""), body.get("mode", "txt2img"),
                    body.get("negative", ""), body.get("style", "none"),
                    body.get("width", 1024), body.get("height", 1024),
                    body.get("steps", 25), body.get("cfg", 7),
                    body.get("seed", -1), body.get("denoise", 0.65),
                    body.get("init_image", ""), body.get("mask", ""))
                result = {"image": image, "engine": engine}
            elif self.path == "/api/editor/render":
                project = body.get("project") or {}
                errors = editor_engine.validate(project)
                if errors:
                    raise ValueError("；".join(errors))
                result = {"job": start_render(project)}
            else:
                self._send(404, json.dumps({"error": "not found"}))
                return
            self._send(200, json.dumps(result, ensure_ascii=False))
        except Exception as exc:
            self._send(400, json.dumps({"error": str(exc)},
                                       ensure_ascii=False))


class _Server(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def make_server(port=0):
    return _Server(("127.0.0.1", port), Handler)


def self_test():
    server = make_server(0)
    port = server.server_address[1]
    threading.Thread(target=server.serve_forever, daemon=True).start()
    import urllib.request
    with urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=5) as r:
        html = r.read().decode("utf-8")
    assert "Local AI Studio" in html and "__UI_JSON__" not in html
    with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/status",
                                timeout=30) as r:
        data = json.loads(r.read().decode("utf-8"))
    assert data["tools"] and data["evolve"]["level"] >= 1
    server.shutdown()
    print("self-test ok: store page + status served")
    return 0


def _open_window(url):
    try:
        import webview  # pywebview（可选）
        webview.create_window(TITLE, url, width=1180, height=780)
        webview.start()
        return True
    except Exception:
        pass
    for exe in ("msedge", "chrome", "google-chrome", "chromium",
                "chromium-browser"):
        path = shutil.which(exe)
        if path:
            subprocess.Popen([path, f"--app={url}",
                              "--window-size=1180,780"],
                             stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL)
            return False
    if sys.platform.startswith("win"):
        for cand in (r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                     r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
                     r"C:\Program Files\Google\Chrome\Application\chrome.exe"):
            if os.path.exists(cand):
                subprocess.Popen([cand, f"--app={url}",
                                  "--window-size=1180,780"])
                return False
    webbrowser.open(url)
    return False


def main():
    global _last_ping
    server = make_server(0)
    port = server.server_address[1]
    threading.Thread(target=server.serve_forever, daemon=True).start()
    _last_ping = time.time()
    native = _open_window(f"http://127.0.0.1:{port}/")
    if native:
        server.shutdown()
        return 0
    # 页面每4秒 ping；关窗后 ping 停止，进程自动退出不残留
    while time.time() - _last_ping < 25:
        time.sleep(1)
    server.shutdown()
    return 0
