# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-aa82846e-f005999f
"""可信三件套：AI 答案核查 / AI 内容标识 / 适不适合我。

全部本地、零依赖、无模型也能跑；有本地大模型时答案核查可再叠加
模型复核（见 webui）。诚实边界：核查做的是引用与数字的内部一致性
检查，不联网验证来源真伪；内容标识是可见标识 + 旁车元数据记录，
不是经认证的 C2PA 凭证；适配判断按目录模型规格与本机硬件估算。
"""
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

from .catalog import MODELS, recommend_models

# ------------------------------------------------------------ AI 答案核查
_URL_RE = re.compile(r"https?://[^\s）)】\]\"'<>]+")
_DOI_RE = re.compile(r"\b10\.\d{4,9}/[^\s）)】\]\"'<>]+")
_CITE_RE = re.compile(r"\[(\d{1,3})\]")
_NUM_RE = re.compile(r"\d+(?:\.\d+)?\s*(?:%|％|亿|万|千|倍|元|美元|GB|MB|"
                     r"公里|米|人|个|年|月|日|岁|分|秒|小时)?")
_ABSOLUTES = ("必然", "一定", "绝对", "毫无疑问", "所有人都", "从来没有",
              "永远", "唯一", "100%", "百分之百", "保证", "肯定是")
_HEDGES = ("可能", "大约", "约", "估计", "据", "研究显示", "报道称")
_SOURCE_SEP = re.compile(r"\n\s*-{2,}\s*(?:来源|参考资料|sources?)\s*-{0,}\s*\n",
                         re.I)


def split_answer_sources(text):
    """输入可含「---来源---」分隔：上半答案，下半来源原文。"""
    parts = _SOURCE_SEP.split(str(text or ""), maxsplit=1)
    if len(parts) == 2:
        return parts[0].strip(), parts[1].strip()
    return str(text or "").strip(), ""


def _sentences(text):
    raw = re.split(r"(?<=[。！？!?；;])\s*|\n+", text)
    return [s.strip(" -*·") for s in raw if len(s.strip()) >= 6]


def _numbers(text):
    return {m.group(0).replace(" ", "") for m in _NUM_RE.finditer(text)
            if any(ch.isdigit() for ch in m.group(0))}


def check_answer(text, sources=""):
    """核查 AI 回答：引用、数字出处、绝对化表述。返回结构化报告。"""
    answer, inline_sources = split_answer_sources(text)
    sources = (sources or inline_sources or "").strip()
    if not answer:
        raise ValueError("请粘贴要核查的 AI 回答")
    urls = _URL_RE.findall(answer)
    dois = _DOI_RE.findall(answer)
    cites = sorted({int(n) for n in _CITE_RE.findall(answer)})
    # 参考条目：来源区或答案末尾的 [n] 开头行
    ref_text = sources + "\n" + answer
    refs = sorted({int(n) for n in
                   re.findall(r"(?m)^\s*\[(\d{1,3})\]", ref_text)})
    claims, issues = [], []
    src_numbers = _numbers(sources)
    for sent in _sentences(answer):
        if re.match(r"\[\d+\]", sent):
            continue
        nums = _numbers(sent)
        cited = bool(_CITE_RE.search(sent) or _URL_RE.search(sent)
                     or _DOI_RE.search(sent))
        flags = []
        if nums and not cited:
            if sources and nums <= src_numbers:
                flags.append("数字能在来源中找到，但句内未标注引用")
            elif sources:
                flags.append("数字在提供的来源中找不到出处")
            else:
                flags.append("含数字/日期但无引用出处")
        if any(w in sent for w in _ABSOLUTES):
            flags.append("绝对化表述，需谨慎")
        if len(sent) > 40 and not cited and not any(
                w in sent for w in _HEDGES) and nums:
            flags.append("确定语气陈述事实却无依据标注")
        if flags:
            claims.append({"claim": sent[:120], "flags": flags,
                           "numbers": sorted(nums)})
    if cites and not refs:
        issues.append(f"正文有引用标记 {cites}，但没有对应的参考条目")
    missing = [n for n in cites if refs and n not in refs]
    if missing:
        issues.append(f"引用标记 {missing} 在参考条目中不存在")
    unused = [n for n in refs if n not in cites]
    if unused:
        issues.append(f"参考条目 {unused} 从未被正文引用")
    bad_urls = [u for u in urls if "." not in u.split("//", 1)[-1]
                or len(u) < 12]
    if bad_urls:
        issues.append(f"疑似无效链接：{bad_urls}")
    if not urls and not dois and not cites:
        issues.append("全文没有任何引用（链接/DOI/[编号]），无法追溯出处")
    score = 100
    score -= min(48, 12 * len(claims))
    score -= min(36, 12 * len(issues))
    if sources:
        score = min(100, score + 5)
    score = max(0, score)
    verdict = "可信" if score >= 80 else "需核查" if score >= 55 else "高风险"
    return {"score": score, "verdict": verdict, "claims": claims,
            "issues": issues, "urls": urls, "dois": dois, "cites": cites,
            "refs": refs, "has_sources": bool(sources),
            "sentences": len(_sentences(answer))}


def format_check(report, lang="zh-CN"):
    zh = lang == "zh-CN"
    lines = []
    if zh:
        lines.append(f"核查结论：{report['verdict']}（{report['score']}/100）")
        lines.append(f"共 {report['sentences']} 句，引用链接 "
                     f"{len(report['urls'])} 个、DOI {len(report['dois'])} 个、"
                     f"编号引用 {report['cites'] or '无'}"
                     + ("，已提供来源原文对照" if report["has_sources"]
                        else "，未提供来源原文"))
    else:
        lines.append(f"Verdict: {report['verdict']} ({report['score']}/100)")
        lines.append(f"{report['sentences']} sentences, "
                     f"{len(report['urls'])} links, {len(report['dois'])} DOIs")
    if report["issues"]:
        lines.append("\n" + ("问题：" if zh else "Issues:"))
        lines += [f"· {i}" for i in report["issues"]]
    if report["claims"]:
        lines.append("\n" + ("需核查的说法：" if zh else "Claims to verify:"))
        for c in report["claims"]:
            lines.append(f"· {c['claim']}")
            lines += [f"  - {f}" for f in c["flags"]]
    if not report["issues"] and not report["claims"]:
        lines.append("\n" + ("未发现引用或数字出处问题。" if zh
                             else "No citation or number issues found."))
    lines.append("\n" + (
        "说明：这是本地一致性检查，不联网验证来源真伪；重要结论请点开"
        "原始链接复核。粘贴时在回答后加「---来源---」并附来源原文，"
        "可对照数字出处。" if zh else
        "Note: local consistency check only; open original links to verify."))
    return "\n".join(lines)


# ------------------------------------------------------------ AI 内容标识
_LABEL_FIELDS = ("标题", "作者", "模型", "平台", "title", "author",
                 "model", "platform")


def parse_label_input(text):
    """输入可写「标题：x / 模型：y / 作者：z」，其余为正文。"""
    meta, body = {}, []
    for line in str(text or "").splitlines():
        m = re.match(r"^\s*([A-Za-z\u4e00-\u9fff]{2,8})\s*[:：]\s*(.+)$", line)
        if m and m.group(1) in _LABEL_FIELDS and len(body) == 0:
            key = {"标题": "title", "作者": "author", "模型": "model",
                   "平台": "platform"}.get(m.group(1), m.group(1))
            meta[key] = m.group(2).strip()
        else:
            body.append(line)
    return meta, "\n".join(body).strip()


def content_hash(data):
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def make_label(text="", file_path="", out_dir=None, now=None):
    """生成 AI 内容标识包：可见标识文案 + 元数据记录 + 带标识副本。

    返回 dict：label 文案、record 元数据、saved 保存的文件路径列表。
    """
    meta, body = parse_label_input(text)
    file_path = (file_path or "").strip()
    digest, subject = "", body
    if file_path:
        p = Path(file_path)
        if not p.is_file():
            raise ValueError(f"文件不存在：{file_path}")
        digest = content_hash(p.read_bytes())
        subject = subject or p.name
        meta.setdefault("title", p.stem)
        meta["file"] = p.name
    elif body:
        digest = content_hash(body)
    if not subject:
        raise ValueError("请填写内容，或填写要标识的文件路径")
    stamp = (now or datetime.now(timezone.utc)).strftime(
        "%Y-%m-%dT%H:%M:%SZ")
    title = meta.get("title", "未命名作品")
    model = meta.get("model", "本地大模型")
    author = meta.get("author", "")
    visible = f"本内容由 AI 生成{('（模型：' + model + '）') if model else ''}"
    caption = (f"【AI生成】{title}｜{visible}"
               + (f"｜作者：{author}" if author else "")
               + f"｜标识编号 {digest[:12]}")
    record = {
        "schema": "local-ai-studio/ai-label/1",
        "ai_generated": True,
        "label": visible,
        "title": title, "author": author, "model": model,
        "platform": meta.get("platform", ""),
        "file": meta.get("file", ""),
        "sha256": digest, "created_at": stamp,
        "tool": "Local AI Studio 本地AI工具箱",
        "note": "可见标识 + 旁车元数据记录，非经认证的 C2PA 凭证；"
                "发布时请同时勾选平台的 AI 生成声明。",
    }
    saved = []
    if out_dir is not None:
        out = Path(out_dir)
        out.mkdir(parents=True, exist_ok=True)
        base = re.sub(r"[^\w\u4e00-\u9fff-]+", "-", title).strip("-") or "ai"
        sidecar = out / f"{base}.ai-label.json"
        sidecar.write_text(json.dumps(record, ensure_ascii=False, indent=1),
                           encoding="utf-8")
        saved.append(str(sidecar))
        sheet = out / f"{base}.ai-label.txt"
        sheet.write_text(caption + "\n" + visible + "\n水印文字：AI生成\n"
                         + json.dumps(record, ensure_ascii=False, indent=1),
                         encoding="utf-8")
        saved.append(str(sheet))
        if body and not file_path:
            labeled = out / f"{base}-已标识.md"
            labeled.write_text(f"> {visible}\n\n{body}\n\n---\n{caption}\n",
                               encoding="utf-8")
            saved.append(str(labeled))
    return {"visible": visible, "caption": caption, "watermark": "AI生成",
            "record": record, "saved": saved}


def verify_label(record, text="", file_path=""):
    """校验标识记录与内容哈希是否一致。"""
    if file_path:
        p = Path(file_path)
        if not p.is_file():
            raise ValueError(f"文件不存在：{file_path}")
        digest = content_hash(p.read_bytes())
    else:
        _, body = parse_label_input(text)
        digest = content_hash(body or text)
    return digest == record.get("sha256", "")


def format_label(result, lang="zh-CN"):
    zh = lang == "zh-CN"
    r = result["record"]
    lines = [("AI 内容标识已生成" if zh else "AI content label created"),
             "", ("发布文案（复制到标题/简介）：" if zh else "Caption:"),
             result["caption"], "",
             ("画面水印文字：" if zh else "Watermark text: ")
             + result["watermark"],
             ("内容指纹 SHA-256：" if zh else "SHA-256: ") + r["sha256"],
             ("生成时间：" if zh else "Created: ") + r["created_at"]]
    if result["saved"]:
        lines.append(("\n已保存：" if zh else "\nSaved:"))
        lines += [f"· {p}" for p in result["saved"]]
    lines.append("\n" + r["note"] if zh else
                 "\nVisible label + sidecar record, not a certified C2PA "
                 "credential; also tick the platform's AI declaration.")
    return "\n".join(lines)


# ------------------------------------------------------------ 适不适合我
_TASK_KEYWORDS = [
    ("video", ("视频", "video", "wan", "ltx", "文生视频")),
    ("image", ("绘画", "画图", "flux", "sdxl", "sd1.5", "stable diffusion",
               "文生图", "image")),
    ("vision", ("看图", "视觉", "vision", "vl", "llava")),
    ("code", ("代码", "编程", "coder", "code")),
    ("stt", ("语音转文字", "whisper", "字幕识别")),
    ("tts", ("配音", "tts", "cosyvoice", "piper")),
    ("chat", ("聊天", "写作", "问答", "chat", "小说", "文案")),
]


def _guess_task(text):
    low = text.lower()
    for task, keys in _TASK_KEYWORDS:
        if any(k in low for k in keys):
            return task
    return "chat"


def _parse_number(text, patterns):
    for pat in patterns:
        m = re.search(pat, text, re.I)
        if m:
            return float(m.group(1))
    return None


def _match_model(text):
    """在目录模型中按名称匹配（忽略空格/大小写/括号说明）。"""
    low = re.sub(r"\s+", "", text.lower())
    best = None
    for task, models in MODELS.items():
        for tag, params, need_vram, need_ram, note in models:
            base = tag.split(" ")[0].lower()
            keys = {base, base.replace(":", "-"), base.replace(":", " "),
                    base.split(":")[0]}
            for key in keys:
                k = re.sub(r"\s+", "", key)
                if len(k) >= 4 and k in low:
                    # 优先更具体的匹配（如带参数量的完整 tag）
                    if best is None or len(k) > best[0]:
                        best = (len(k), task, tag, params, need_vram,
                                need_ram, note)
    return best[1:] if best else None


def fit_check(text, hw):
    """判断某 AI 工具/模型适不适合本机与预算。hw 需 ram_gb/effective_vram。"""
    text = str(text or "").strip()
    if not text:
        raise ValueError("请填写工具或模型名称，例如 qwen2.5:14b")
    ram = float(getattr(hw, "ram_gb", 0) or 0)
    vram = float(getattr(hw, "effective_vram", 0) or 0)
    disk = float(getattr(hw, "disk_free_gb", 0) or 0)
    budget = _parse_number(text, [r"预算\s*[:：]?\s*(\d+(?:\.\d+)?)",
                                  r"budget\s*[:：]?\s*(\d+(?:\.\d+)?)"])
    price = _parse_number(text, [r"(?:月费|价格|售价|订阅)\s*[:：]?\s*"
                                 r"(\d+(?:\.\d+)?)",
                                 r"(\d+(?:\.\d+)?)\s*元\s*/\s*月"])
    matched = _match_model(text)
    reasons, score = [], 100
    if matched:
        task, tag, params, need_vram, need_ram, note = matched
        name, disk_need = tag, round(params * 0.65, 1) if params else 0
    else:
        task = _guess_task(text)
        name = text.splitlines()[0][:40]
        need_vram = _parse_number(text, [r"显存\s*(?:需要|需|≥|>=)?\s*"
                                         r"(\d+(?:\.\d+)?)\s*GB",
                                         r"vram\s*(\d+(?:\.\d+)?)\s*GB"]) or 0
        need_ram = _parse_number(text, [r"内存\s*(?:需要|需|≥|>=)?\s*"
                                        r"(\d+(?:\.\d+)?)\s*GB",
                                        r"ram\s*(\d+(?:\.\d+)?)\s*GB"]) or 0
        disk_need = _parse_number(text, [r"(?:硬盘|磁盘|空间)\s*"
                                         r"(?:需要|需|≥|>=)?\s*"
                                         r"(\d+(?:\.\d+)?)\s*GB"]) or 0
        note = "按你填写的规格估算" if (need_vram or need_ram) else \
            "目录中无此模型且未填写规格，仅按用途推荐替代"
        if not (need_vram or need_ram):
            score -= 25
    if need_vram:
        if vram >= need_vram:
            reasons.append(f"显存够：本机 {vram:g}GB ≥ 需要 {need_vram:g}GB")
        elif ram >= max(need_ram, need_vram * 1.5):
            reasons.append(f"显存不足（本机 {vram:g}GB < {need_vram:g}GB），"
                           "可用内存跑但较慢")
            score -= 30
        else:
            reasons.append(f"显存和内存都不够：需要显存 {need_vram:g}GB，"
                           f"本机显存 {vram:g}GB / 内存 {ram:g}GB")
            score -= 55
    if need_ram:
        if ram >= need_ram:
            reasons.append(f"内存够：本机 {ram:g}GB ≥ 需要 {need_ram:g}GB")
        else:
            reasons.append(f"内存不足：本机 {ram:g}GB < 需要 {need_ram:g}GB")
            score -= 35
    if disk_need and disk:
        if disk >= disk_need:
            reasons.append(f"磁盘够：可用 {disk:g}GB，约需 {disk_need:g}GB")
        else:
            reasons.append(f"磁盘不足：可用 {disk:g}GB，约需 {disk_need:g}GB")
            score -= 25
    if budget is not None and price is not None:
        if price <= budget:
            reasons.append(f"价格在预算内：{price:g} ≤ 预算 {budget:g}")
        else:
            reasons.append(f"超预算：{price:g} > 预算 {budget:g}")
            score -= 30
    elif price:
        reasons.append(f"价格 {price:g}（未填预算，不判断值不值）")
    score = max(0, min(100, score))
    verdict = "适合" if score >= 80 else "勉强能用" if score >= 50 else "不适合"
    alternatives = [m for m in recommend_models(hw, task)
                    if m["tier"] in ("smooth", "slow")][:3]
    return {"name": name, "task": task, "score": score, "verdict": verdict,
            "reasons": reasons, "note": note, "need_vram": need_vram,
            "need_ram": need_ram, "disk_need": disk_need,
            "budget": budget, "price": price,
            "hardware": {"ram_gb": ram, "vram_gb": vram, "disk_free_gb": disk},
            "alternatives": alternatives}


def format_fit(result, lang="zh-CN"):
    zh = lang == "zh-CN"
    h = result["hardware"]
    lines = [(f"适不适合我：{result['verdict']}（{result['score']}/100）"
              if zh else f"Fit: {result['verdict']} ({result['score']}/100)"),
             f"{result['name']}｜{result['note']}",
             (f"本机：内存 {h['ram_gb']:g}GB · 显存 {h['vram_gb']:g}GB · "
              f"磁盘可用 {h['disk_free_gb']:g}GB" if zh else
              f"This PC: RAM {h['ram_gb']:g}GB · VRAM {h['vram_gb']:g}GB")]
    lines += [f"· {r}" for r in result["reasons"]]
    if result["alternatives"]:
        lines.append("\n" + ("更适合你电脑的选择：" if zh
                             else "Better fits for your PC:"))
        tier_zh = {"smooth": "流畅", "slow": "能跑·较慢"}
        for m in result["alternatives"]:
            lines.append(f"· {m['tag']}（{tier_zh.get(m['tier'], m['tier'])}"
                         f"，显存≥{m['need_vram']:g}GB / "
                         f"内存≥{m['need_ram']:g}GB）{m['note']}")
    lines.append("\n" + ("说明：按目录规格与本机硬件估算，实际速度还受"
                          "量化版本与散热影响。" if zh else
                          "Estimate from catalog specs and your hardware."))
    return "\n".join(lines)
