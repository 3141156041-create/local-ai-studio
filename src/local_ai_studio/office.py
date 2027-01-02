# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-aa82846e-f005999f
"""办公四件套：AI 发票助手 / AI 合同审查 / AI 会议助手 / AI 简历优化。

全部本地、零依赖、无模型也能跑；有本地大模型时 webui 叠加增强。
诚实边界：发票图片需本机 Tesseract OCR（没有就粘贴识别文字）；
合同审查是风险提示，不是法律意见。
"""
import csv
import io
import re
import shutil
import subprocess
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from xml.etree import ElementTree

_TEXT_SUFFIXES = {".txt", ".md", ".csv", ".tsv", ".srt", ".vtt", ".log",
                  ".json"}
_IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tiff"}


def read_document(path):
    """读本地文件为文本：txt/md/csv/srt/vtt/docx/pdf(需pdftotext)/
    图片(需Tesseract OCR)。读不了就明确报错，不假装。"""
    p = Path(str(path or "").strip())
    if not p.is_file():
        raise ValueError(f"文件不存在：{path}")
    suffix = p.suffix.lower()
    if suffix in _TEXT_SUFFIXES:
        return p.read_text(encoding="utf-8", errors="replace")
    if suffix == ".docx":
        try:
            with zipfile.ZipFile(p) as z:
                xml = z.read("word/document.xml")
        except Exception as exc:
            raise ValueError(f"docx 读取失败：{exc}")
        root = ElementTree.fromstring(xml)
        ns = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        out = []
        for para in root.iter("{%s}p" % ns):
            text = "".join(node.text or ""
                           for node in para.iter("{%s}t" % ns))
            if text.strip():
                out.append(text)
        return "\n".join(out)
    if suffix == ".pdf":
        exe = shutil.which("pdftotext")
        if not exe:
            raise ValueError("读 PDF 需要 pdftotext（poppler），"
                             "或把文字复制粘贴到输入框")
        r = subprocess.run([exe, "-layout", str(p), "-"],
                           capture_output=True, timeout=120)
        return r.stdout.decode("utf-8", "replace")
    if suffix in _IMAGE_SUFFIXES:
        exe = shutil.which("tesseract")
        if not exe:
            raise ValueError("图片识别需要安装 Tesseract OCR 并加入 PATH，"
                             "或先用手机扫描后把文字粘贴到输入框")
        r = subprocess.run([exe, str(p), "stdout", "-l", "chi_sim+eng"],
                           capture_output=True, timeout=180)
        text = r.stdout.decode("utf-8", "replace").strip()
        if not text:
            raise ValueError("图片里没识别到文字，请换清晰图片或粘贴文字")
        return text
    raise ValueError(f"不支持的文件类型 {suffix}，请用 txt/md/csv/docx/"
                     "srt/vtt，或直接粘贴文字")


def lines(text):
    return [ln.strip() for ln in str(text or "").splitlines() if ln.strip()]


def sentences(text):
    raw = re.split(r"(?<=[。！？!?；;])\s*|\n+", str(text or ""))
    return [s.strip(" -*·") for s in raw if len(s.strip()) >= 4]


def _money(s):
    return float(str(s).replace(",", "").replace("¥", "")
                 .replace("￥", "").strip())


# --------------------------------------------------------------- AI 发票助手
_INV_FIELDS = [
    ("code", r"发票代码\s*[:：]?\s*([0-9A-Za-z]{10,12})"),
    ("number", r"发票号码\s*[:：]?\s*([0-9A-Za-z]{8,20})"),
    ("date", r"开票日期\s*[:：]?\s*(\d{4}[-年/]\d{1,2}[-月/]\d{1,2})"),
    ("seller", r"(?:销售方|销方)(?:名称)?\s*[:：]\s*([^\n，,；;]{2,40})"),
    ("buyer", r"(?:购买方|购方)(?:名称)?\s*[:：]\s*([^\n，,；;]{2,40})"),
    ("seller_tax_id", r"(?:销售方|销方)[^\n]{0,20}?(?:税号|纳税人识别号)"
                      r"\s*[:：]?\s*([0-9A-Z]{15,20})"),
    ("buyer_tax_id", r"(?:购买方|购方)[^\n]{0,20}?(?:税号|纳税人识别号)"
                     r"\s*[:：]?\s*([0-9A-Z]{15,20})"),
]
_INV_CATEGORIES = [
    ("餐饮", ("餐", "食品", "饭店", "咖啡", "奶茶")),
    ("交通", ("打车", "出租", "滴滴", "加油", "停车", "机票", "火车",
              "地铁", "高速", "运输")),
    ("住宿", ("酒店", "宾馆", "住宿", "民宿")),
    ("办公", ("办公", "打印", "文具", "纸", "墨盒", "快递")),
    ("通讯", ("话费", "宽带", "流量", "通讯")),
    ("软件服务", ("软件", "云服务", "会员", "订阅", "技术服务")),
    ("商品", ("商品", "货物", "设备", "电脑", "手机")),
]


def _parse_invoice(text):
    inv = {}
    for key, pat in _INV_FIELDS:
        m = re.search(pat, text)
        inv[key] = m.group(1).strip() if m else ""
    if inv["date"]:
        inv["date"] = re.sub(r"[年月/]", "-", inv["date"]).rstrip("-")
        parts = inv["date"].split("-")
        if len(parts) == 3:
            inv["date"] = (f"{int(parts[0]):04d}-{int(parts[1]):02d}-"
                           f"{int(parts[2]):02d}")

    def amount(*labels):
        for label in labels:
            m = re.search(label + r"[^\d¥￥-]{0,12}[¥￥]?\s*"
                          r"(-?[\d,]+\.\d{2})", text)
            if m:
                return _money(m.group(1))
        return None

    inv["total"] = amount(r"价税合计", r"合计金额", r"总金额", r"实付")
    inv["amount"] = amount(r"不含税金额", r"金额合计", r"(?<!价税)金额")
    inv["tax"] = amount(r"税额合计", r"合计税额", r"税额")
    rate = re.search(r"税率\s*[:：]?\s*(\d+(?:\.\d+)?)\s*%", text)
    inv["tax_rate"] = float(rate.group(1)) if rate else None
    items = []
    for ln in lines(text):
        m = re.match(r"^[*·\-]?\s*([^\d:：]{2,30}?)\s+"
                     r"(\d+(?:\.\d+)?)\s*[×xX*]\s*([\d,]+\.\d{2})"
                     r"(?:\s*=\s*([\d,]+\.\d{2}))?", ln)
        if m:
            qty, price = float(m.group(2)), _money(m.group(3))
            items.append({"name": m.group(1).strip(), "qty": qty,
                          "price": price,
                          "subtotal": _money(m.group(4)) if m.group(4)
                          else round(qty * price, 2)})
    inv["items"] = items
    blob = text + " ".join(i["name"] for i in items)
    inv["category"] = next((c for c, keys in _INV_CATEGORIES
                            if any(k in blob for k in keys)), "其他")
    issues = []
    for key, label in (("number", "发票号码"), ("date", "开票日期"),
                       ("seller", "销售方"), ("total", "价税合计")):
        if not inv.get(key):
            issues.append(f"缺{label}，报销前补齐或核对原件")
    if (inv["amount"] is not None and inv["tax"] is not None
            and inv["total"] is not None
            and abs(inv["amount"] + inv["tax"] - inv["total"]) > 0.02):
        issues.append(f"金额对不上：不含税 {inv['amount']:.2f} + 税额 "
                      f"{inv['tax']:.2f} ≠ 合计 {inv['total']:.2f}")
    if (inv["amount"] and inv["tax_rate"] is not None
            and inv["tax"] is not None
            and abs(inv["amount"] * inv["tax_rate"] / 100
                    - inv["tax"]) > 0.05):
        issues.append("税额与税率推算不一致，请核对")
    inv["issues"] = issues
    return inv


def parse_invoices(text):
    """一张或多张发票（多张用 --- 分隔）→ 台账 + 报销汇总。"""
    chunks = [c.strip() for c in re.split(r"\n\s*-{3,}\s*\n",
                                          str(text or "")) if c.strip()]
    if not chunks:
        raise ValueError("请粘贴发票文字（或在下方填发票图片/文本路径）")
    invoices = [_parse_invoice(c) for c in chunks]
    seen, dupes = {}, []
    for inv in invoices:
        key = inv["number"]
        if inv["number"] and key in seen:
            dupes.append(inv["number"])
            inv["issues"].append("与另一张发票号码重复，疑似重复报销")
        seen[key] = inv
    by_cat, by_month = defaultdict(float), defaultdict(float)
    for inv in invoices:
        if inv["total"] is not None:
            by_cat[inv["category"]] += inv["total"]
            by_month[inv["date"][:7] or "未知月份"] += inv["total"]
    return {"invoices": invoices, "duplicates": dupes,
            "total": round(sum(i["total"] or 0 for i in invoices), 2),
            "by_category": dict(by_cat), "by_month": dict(by_month)}


def invoices_csv(report):
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["开票日期", "发票代码", "发票号码", "销售方", "购买方",
                "类别", "不含税金额", "税额", "价税合计", "问题"])
    for inv in report["invoices"]:
        w.writerow([inv["date"], inv["code"], inv["number"],
                    inv["seller"], inv["buyer"], inv["category"],
                    inv["amount"] if inv["amount"] is not None else "",
                    inv["tax"] if inv["tax"] is not None else "",
                    inv["total"] if inv["total"] is not None else "",
                    "；".join(inv["issues"])])
    return buf.getvalue()


def format_invoices(report, lang="zh-CN", saved=""):
    zh = lang == "zh-CN"
    out = [f"发票台账：{len(report['invoices'])} 张，"
           f"合计 ¥{report['total']:.2f}" if zh else
           f"Invoices: {len(report['invoices'])}, "
           f"total ¥{report['total']:.2f}", ""]
    for i, inv in enumerate(report["invoices"], 1):
        head = (f"{i}. {inv['date'] or '日期?'}｜"
                f"{inv['seller'] or '销售方?'}｜{inv['category']}｜")
        out.append(head + (f"¥{inv['total']:.2f}"
                           if inv["total"] is not None else "金额?"))
        detail = []
        if inv["number"]:
            detail.append(f"号码 {inv['number']}")
        if inv["amount"] is not None:
            detail.append(f"不含税 ¥{inv['amount']:.2f}")
        if inv["tax"] is not None:
            detail.append(f"税额 ¥{inv['tax']:.2f}"
                          + (f"（{inv['tax_rate']:g}%）"
                             if inv["tax_rate"] is not None else ""))
        if inv["items"]:
            detail.append("明细：" + "、".join(
                f"{it['name']}×{it['qty']:g}" for it in inv["items"]))
        if detail:
            out.append("   " + "｜".join(detail))
        out += [f"   ⚠ {x}" for x in inv["issues"]]
    if report["by_category"]:
        out.append("\n按类别：" + "、".join(
            f"{k} ¥{v:.2f}" for k, v in sorted(
                report["by_category"].items(), key=lambda x: -x[1])))
    if report["by_month"]:
        out.append("按月份：" + "、".join(
            f"{k} ¥{v:.2f}" for k, v in sorted(report["by_month"].items())))
    if saved:
        out.append(f"\n台账 CSV 已保存：{saved}")
    out.append("\n说明：本地解析粘贴/OCR 文字，多张发票用 --- 分隔；"
               "图片识别需本机 Tesseract。金额请与原件核对后再报销。")
    return "\n".join(out)


# --------------------------------------------------------------- AI 合同审查
_CONTRACT_RULES = [
    ("高", "自动续约", r"自动续[约期]|到期自动延",
     "到期自动续约且可能继续扣费，确认续约条件与退出方式"),
    ("高", "单方变更", r"有权单方(面)?(变更|修改|调整)|无需.*同意.*(变更|修改)",
     "对方可单方改条款，要求变更须书面确认"),
    ("高", "单方解除", r"有权随时(解除|终止)|单方解除",
     "对方可随时解除，确认你方是否同等权利与补偿"),
    ("高", "高额违约金", r"违约金[^。；\n]{0,20}?(\d+(?:\.\d+)?)\s*%",
     "违约金比例偏高时谈判下调，并设上限"),
    ("高", "无限责任", r"承担全部(损失|责任)|一切损失|无限责任",
     "责任无上限，要求限定为直接损失并设赔偿上限"),
    ("高", "竞业限制", r"竞业|不得从事同类|两年内不得",
     "竞业限制影响离职后工作，确认范围、期限与补偿"),
    ("中", "知识产权全归对方", r"(知识产权|著作权|成果).{0,12}(归|属于)甲方",
     "成果全归甲方，确认你方保留的权利与署名"),
    ("中", "保密期限长", r"保密[^。；\n]{0,16}(永久|长期|\d+\s*年)",
     "保密期限过长，确认起算点与例外情形"),
    ("中", "付款周期长", r"(验收|交付)后\s*(\d+)\s*(个工作日|天).{0,8}(付款|支付)",
     "付款周期长，争取缩短并加逾期利息"),
    ("中", "先票后款/垫资", r"先开票|垫资|预付全部",
     "先开票或垫资占用现金流，确认回款保障"),
    ("中", "异地仲裁", r"提交(.{2,12}?)(仲裁委员会|人民法院)",
     "争议地可能对你不利，争取本地或被告所在地"),
    ("中", "格式条款免责", r"不承担任何责任|概不负责|免责",
     "对方全面免责，逐项确认是否公平"),
    ("低", "口头约定无效", r"口头(约定|承诺).{0,8}(无效|不具)",
     "口头承诺不算数，重要事项写进合同或附件"),
    ("低", "空白待填", r"_{3,}|（\s*）|【\s*】",
     "有空白未填，签前逐处补齐或划掉"),
]
_CONTRACT_ESSENTIAL = [
    ("标的/服务内容", r"服务内容|标的|交付物|工作范围"),
    ("金额与付款", r"金额|价款|费用|付款|支付"),
    ("期限", r"期限|有效期|起止|自.{0,12}至"),
    ("违约责任", r"违约"),
    ("解除/终止", r"解除|终止"),
    ("争议解决", r"仲裁|诉讼|人民法院|管辖"),
    ("保密", r"保密"),
    ("签署/盖章", r"签字|盖章|签署"),
]


def review_contract(text):
    text = str(text or "").strip()
    if len(text) < 30:
        raise ValueError("请粘贴合同全文（或在下方填合同文件路径）")
    clauses = sentences(text)
    risks = []
    for level, name, pat, advice in _CONTRACT_RULES:
        for clause in clauses:
            m = re.search(pat, clause)
            if not m:
                continue
            lv = level
            if name == "高额违约金" and float(m.group(1)) < 20:
                lv = "中"
            if name == "付款周期长" and int(m.group(2)) <= 30:
                continue
            risks.append({"level": lv, "name": name,
                          "clause": clause[:160], "advice": advice})
            break
    missing = [name for name, pat in _CONTRACT_ESSENTIAL
               if not re.search(pat, text)]
    parties = re.findall(r"(?:甲方|乙方|丙方)\s*[:：]\s*([^\n，,；;（(]{2,40})",
                         text)
    amounts = sorted(set(re.findall(
        r"(?:人民币|¥|￥)\s*([\d,]+(?:\.\d+)?)\s*(万元|元)?", text)))
    dates = sorted(set(re.findall(r"\d{4}[-年/]\d{1,2}[-月/]\d{1,2}日?",
                                  text)))
    score = 100 - sum({"高": 18, "中": 9, "低": 4}[r["level"]]
                      for r in risks) - 6 * len(missing)
    score = max(0, score)
    verdict = ("可签·留意提示" if score >= 80 else
               "先谈判再签" if score >= 55 else "高风险·慎签")
    return {"score": score, "verdict": verdict, "risks": risks,
            "missing": missing, "parties": parties[:4],
            "amounts": amounts[:8], "dates": dates[:8],
            "clauses": len(clauses), "chars": len(text)}


def format_contract(report, lang="zh-CN"):
    zh = lang == "zh-CN"
    out = [f"合同审查：{report['verdict']}（{report['score']}/100）"
           if zh else f"Contract: {report['verdict']} "
                      f"({report['score']}/100)",
           f"全文 {report['chars']} 字 / {report['clauses']} 条"
           + (f"｜当事人：{'、'.join(report['parties'])}"
              if report["parties"] else "")
           + (f"｜日期：{'、'.join(report['dates'][:4])}"
              if report["dates"] else "")]
    if report["amounts"]:
        out.append("金额：" + "、".join(f"¥{a}{u}"
                                        for a, u in report["amounts"]))
    order = {"高": 0, "中": 1, "低": 2}
    for r in sorted(report["risks"], key=lambda x: order[x["level"]]):
        out.append(f"\n[{r['level']}风险] {r['name']}")
        out.append(f"  原文：{r['clause']}")
        out.append(f"  建议：{r['advice']}")
    if report["missing"]:
        out.append("\n缺失的常规条款：" + "、".join(report["missing"])
                   + "（签前确认是否需要补）")
    if not report["risks"] and not report["missing"]:
        out.append("\n未发现常见风险条款与缺失项。")
    out.append("\n说明：本地规则筛查，只提示常见坑，不是法律意见；"
               "金额大或不确定时请律师复核。")
    return "\n".join(out)


# --------------------------------------------------------------- AI 会议助手
_SPEAKER_RE = re.compile(
    r"^\s*(?:\[?\d{1,2}:\d{2}(?::\d{2})?\]?\s*)?"
    r"([\u4e00-\u9fffA-Za-z]{1,12})\s*[:：]\s*(.+)$")
_ACTION_KEYS = ("负责", "跟进", "完成", "提交", "整理", "联系", "确认",
                "推进", "落实", "准备", "发送", "更新", "修复")
_DECISION_KEYS = ("决定", "确定", "同意", "通过", "就这么定", "定下来",
                  "采用", "上线", "延期", "取消")
_DEADLINE_RE = re.compile(
    r"((?:本周|下周|本月|下月|明天|后天|今天)?\s*"
    r"(?:周[一二三四五六日天]|\d{1,2}月\d{1,2}[日号]|\d{4}-\d{2}-\d{2})"
    r"(?:前|之前|以内)?)")


def _clean_transcript(text):
    text = re.sub(r"(?m)^\d+\s*$", "", str(text or ""))
    text = re.sub(r"(?m)^\d{2}:\d{2}:\d{2}[.,]\d{3}\s*-->.*$", "", text)
    text = re.sub(r"(?m)^WEBVTT.*$", "", text)
    return text


def meeting_minutes(text):
    text = _clean_transcript(text).strip()
    if len(text) < 20:
        raise ValueError("请粘贴会议录音文稿/字幕（或填 srt/vtt/txt 路径）")
    turns, speakers = [], Counter()
    for ln in lines(text):
        m = _SPEAKER_RE.match(ln)
        if m and len(m.group(1)) <= 8:
            turns.append((m.group(1), m.group(2)))
            speakers[m.group(1)] += len(m.group(2))
        else:
            turns.append(("", ln))
    decisions, actions, questions, risks = [], [], [], []
    for speaker, content in turns:
        for sent in sentences(content):
            if any(k in sent for k in _DECISION_KEYS):
                decisions.append(sent)
            if any(k in sent for k in _ACTION_KEYS) and (
                    speaker or re.search(
                        r"[\u4e00-\u9fff]{2,4}(负责|跟进|来)", sent)):
                owner_m = re.search(
                    r"([\u4e00-\u9fffA-Za-z]{2,6}?)(?:负责|跟进|来做|来)",
                    sent)
                deadline = _DEADLINE_RE.search(sent)
                actions.append({
                    "task": sent,
                    "owner": owner_m.group(1) if owner_m else speaker,
                    "deadline": deadline.group(1).strip()
                    if deadline else ""})
            if "？" in sent or "?" in sent or sent.endswith("吗"):
                questions.append(sent)
            if any(k in sent for k in ("风险", "担心", "来不及", "延期",
                                       "卡住", "问题是", "缺人",
                                       "预算不够")):
                risks.append(sent)

    def dedupe(items, key=lambda x: x):
        seen, out = set(), []
        for it in items:
            k = key(it)
            if k not in seen:
                seen.add(k)
                out.append(it)
        return out

    freq = Counter(re.findall(r"[\u4e00-\u9fff]{2,4}", text))
    stop = {"我们", "这个", "那个", "就是", "然后", "可以", "需要",
            "大家", "一下", "已经", "现在", "应该", "觉得", "时候"}
    topics = [w for w, _ in freq.most_common(30) if w not in stop][:8]
    return {"speakers": [s for s, _ in speakers.most_common()],
            "turns": len(turns), "topics": topics,
            "decisions": dedupe(decisions)[:10],
            "actions": dedupe(actions, lambda a: a["task"])[:15],
            "questions": dedupe(questions)[:8],
            "risks": dedupe(risks)[:8]}


def format_meeting(report, lang="zh-CN", saved=""):
    zh = lang == "zh-CN"
    out = ["# 会议纪要" if zh else "# Meeting Minutes", ""]
    if report["speakers"]:
        out.append("参会发言：" + "、".join(report["speakers"]))
    if report["topics"]:
        out.append("议题关键词：" + "、".join(report["topics"]))
    out.append(f"\n## 结论（{len(report['decisions'])}）")
    out += [f"- {d}" for d in report["decisions"]] or \
        ["- （未识别到明确结论）"]
    out.append(f"\n## 待办（{len(report['actions'])}）")
    for a in report["actions"]:
        out.append(f"- [ ] {a['task']}"
                   + (f"（负责人：{a['owner']}）" if a["owner"] else "")
                   + (f"（截止：{a['deadline']}）" if a["deadline"]
                      else ""))
    if not report["actions"]:
        out.append("- （未识别到待办，请人工补充负责人与截止）")
    if report["risks"]:
        out.append("\n## 风险与卡点")
        out += [f"- {r}" for r in report["risks"]]
    if report["questions"]:
        out.append("\n## 待确认问题")
        out += [f"- {q}" for q in report["questions"]]
    if saved:
        out.append(f"\n纪要已保存：{saved}")
    out.append("\n说明：本地从文稿抽取结论/待办/风险；录音先用"
               "「语音转文字」转成文稿再粘贴进来。")
    return "\n".join(out)


# --------------------------------------------------------------- AI 简历优化
_RESUME_SECTIONS = [
    ("联系方式", r"1[3-9]\d{9}|[\w.+-]+@[\w-]+\.[\w.]+"),
    ("工作经历", r"工作经历|工作经验|任职|实习经历"),
    ("项目经历", r"项目经历|项目经验|代表项目"),
    ("教育背景", r"教育背景|毕业|本科|硕士|博士|大专"),
    ("技能", r"技能|熟练|精通|掌握"),
    ("自我评价", r"自我评价|个人优势|职业目标"),
]
_WEAK_WORDS = ("负责", "参与", "协助", "熟悉", "了解", "各种", "等等",
               "相关工作", "吃苦耐劳", "性格开朗")


def optimize_resume(text):
    text = str(text or "").strip()
    if len(text) < 50:
        raise ValueError("请粘贴简历全文；岗位要求可加在「---岗位---」之后")
    parts = re.split(r"\n\s*-{2,}\s*(?:岗位|JD|职位要求)\s*-{0,}\s*\n",
                     text, flags=re.I)
    resume, jd = parts[0], parts[1] if len(parts) > 1 else ""
    present = [name for name, pat in _RESUME_SECTIONS
               if re.search(pat, resume)]
    missing = [name for name, _ in _RESUME_SECTIONS if name not in present]
    bullets = [ln.lstrip("-·*• ") for ln in lines(resume) if len(ln) >= 4]
    quantified = [b for b in bullets if re.search(r"\d", b)]
    weak = [b for b in bullets if any(w in b for w in _WEAK_WORDS)
            and not re.search(r"\d", b)]
    jd_keys = []
    if jd:
        words = Counter(re.findall(r"[A-Za-z][A-Za-z0-9+#.]{1,20}|"
                                   r"[\u4e00-\u9fff]{2,6}", jd))
        stop = {"岗位", "要求", "负责", "工作", "经验", "优先", "熟悉",
                "具备", "能力", "相关", "以上", "学历"}
        jd_keys = [w for w, _ in words.most_common(40)
                   if w not in stop][:15]
    matched = [k for k in jd_keys if k.lower() in resume.lower()]
    unmatched = [k for k in jd_keys if k not in matched]
    score = 100 - 9 * len(missing) - min(24, 4 * len(weak))
    if bullets and len(quantified) / len(bullets) < 0.3:
        score -= 15
    if jd_keys:
        score -= round(20 * len(unmatched) / len(jd_keys))
    score = max(0, min(100, score))
    rewrites = []
    for b in weak[:5]:
        rewrites.append({
            "before": b[:80],
            "after": re.sub(r"^(负责|参与|协助)", "主导", b[:60])
                     + "，带来【量化结果：提升X% / 节省X小时 / 覆盖X人】"})
    return {"score": score, "present": present, "missing": missing,
            "bullets": len(bullets), "quantified": len(quantified),
            "weak": weak[:8], "rewrites": rewrites,
            "jd_keys": jd_keys, "matched": matched,
            "unmatched": unmatched, "chars": len(resume)}


def format_resume(report, lang="zh-CN"):
    out = [f"简历优化：{report['score']}/100"
           f"（{report['chars']} 字，要点 {report['bullets']} 条，"
           f"含量化数字 {report['quantified']} 条）"]
    out.append("已有板块：" + ("、".join(report["present"]) or "无"))
    if report["missing"]:
        out.append("缺失板块：" + "、".join(report["missing"]))
    if report["jd_keys"]:
        pct = round(100 * len(report["matched"]) / len(report["jd_keys"]))
        out.append(f"\n岗位关键词匹配 {pct}%：命中 "
                   + ("、".join(report["matched"]) or "无"))
        if report["unmatched"]:
            out.append("未命中（有经历就补进简历，没有别硬编）："
                       + "、".join(report["unmatched"]))
    if report["rewrites"]:
        out.append("\n弱表述改写示范（把【】换成你的真实数字）：")
        for r in report["rewrites"]:
            out.append(f"· 原：{r['before']}")
            out.append(f"  改：{r['after']}")
    out.append("\n通用建议：每条经历用「动作+方法+量化结果」；"
               "技能按岗位要求排序；一页纸优先，文件名用"
               "「姓名-岗位-电话.pdf」。")
    out.append("说明：本地规则检查；有本地大模型时会叠加逐段改写。")
    return "\n".join(out)
