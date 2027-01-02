# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-aa82846e-f005999f
"""创作学习五件套：AI 小说续写 / AI 剧本杀 / AI 辩论陪练 /
AI 错题本 / AI 背单词。全部本地、零依赖；背单词不内置词典，
释义请随词表提供或装本地模型补全。
"""
import re
from collections import Counter
from datetime import date, timedelta

from .office import lines, sentences

# --------------------------------------------------------------- AI 小说续写
def novel_continue(text):
    text = str(text or "").strip()
    if len(text) < 50:
        raise ValueError("请粘贴小说前文；续写方向可加在「---方向---」之后")
    parts = re.split(r"\n\s*-{2,}\s*(?:方向|要求)\s*-{0,}\s*\n", text)
    story, direction = parts[0], parts[1] if len(parts) > 1 else ""
    names = Counter(re.findall(
        r"(?<=[。！？\n])([\u4e00-\u9fff]{2,3})(?=说|道|问|笑|看|走|站|想)",
        story))
    characters = [n for n, _ in names.most_common(6)]
    sents = sentences(story)
    avg_len = round(sum(len(s) for s in sents) / max(len(sents), 1))
    dialogue = sum(1 for s in sents if "“" in s or '"' in s)
    tail = story[-300:]
    beats = [
        f"承接：紧接上文结尾「…{tail[-40:]}」，先给一个动作/对话反应",
        "推进：抛出新信息或新冲突，逼主角做选择",
        "转折：中段反转一次（盟友变脸/底牌揭晓/代价浮现）",
        "高潮：主角用前文埋的伏笔破局，付出代价",
        "钩子：章末留悬念——新人物登场或更大的危机露头",
    ]
    if direction:
        beats.insert(1, f"按你的方向写：{direction.strip()[:80]}")
    opening = (f"{characters[0] if characters else '他'}没有立刻回答。"
               "风从破损的窗缝里灌进来，吹得桌上的纸页哗哗作响。"
               "——（无本地模型时为续写骨架，装模型后直接生成正文）")
    return {"characters": characters, "avg_sentence": avg_len,
            "dialogue_ratio": round(dialogue / max(len(sents), 1), 2),
            "beats": beats, "opening": opening, "direction": direction,
            "chars": len(story)}


def format_novel(report, lang="zh-CN"):
    out = [f"小说续写骨架（前文 {report['chars']} 字，"
           f"平均句长 {report['avg_sentence']} 字，"
           f"对话占比 {report['dialogue_ratio']:.0%}）"]
    if report["characters"]:
        out.append("识别人物：" + "、".join(report["characters"]))
    out.append("\n下一章节拍：")
    out += [f"{i}. {b}" for i, b in enumerate(report["beats"], 1)]
    out.append("\n开篇示范：\n" + report["opening"])
    out.append("\n说明：有本地大模型时直接按你的文风续写正文；"
               "无模型时给节拍骨架，不冒充成稿。")
    return "\n".join(out)


# --------------------------------------------------------------- AI 剧本杀
_MYSTERY_ROLES = [
    ("管家", "掌握宅邸所有钥匙，案发时声称在酒窖"),
    ("医生", "死者私人医生，知道一份被隐瞒的体检报告"),
    ("继承人", "遗嘱最大受益人，与死者昨夜大吵一架"),
    ("记者", "受邀来访，相机里有一张不该存在的照片"),
    ("厨师", "晚宴主厨，汤里多了一味没人点过的香料"),
    ("律师", "保管遗嘱原件，公文包拉链有被撬痕迹"),
    ("园丁", "深夜在花园出现，鞋底沾着书房的地毯纤维"),
    ("秘书", "最后见过死者的人，日程表被改过一行"),
]


def murder_mystery(text):
    text = str(text or "").strip() or "民国宅邸"
    m = re.search(r"(\d+)\s*人", text)
    players = min(max(int(m.group(1)) if m else 6, 4), 8)
    theme = re.split(r"[，,；;。\n]", text)[0].strip()[:24] or "民国宅邸"
    roles = _MYSTERY_ROLES[:players]
    killer = roles[players % len(roles)][0]
    timeline = [
        "19:00 晚宴开始，众人入席，死者宣布明早公布新遗嘱",
        "20:30 死者离席去书房，秘书送茶后离开",
        "21:10 停电三分钟，恢复后书房门反锁",
        "21:25 破门发现死者，茶杯倾倒，窗户半开",
        "22:00 警方封锁现场，众人开始自述不在场证明",
    ]
    clues = [
        "茶杯残液有苦杏仁味（毒物线索，指向接触茶水的人）",
        "书房地毯有湿脚印，鞋码与园丁不符（误导/真凶嫁祸）",
        "遗嘱原件与复印件金额不一致（动机线索）",
        "停电记录显示电闸是被人手动拉下（预谋证据）",
        "记者照片里窗外有人影，时间戳 21:05（关键时间线）",
    ]
    return {"theme": theme, "players": players, "roles": roles,
            "killer": killer, "timeline": timeline, "clues": clues}


def format_mystery(report, lang="zh-CN"):
    out = [f"剧本杀骨架｜{report['theme']}｜{report['players']} 人本",
           "\n## 角色（每人一份秘密）"]
    out += [f"- {name}：{secret}" for name, secret in report["roles"]]
    out.append("\n## 时间线")
    out += [f"- {t}" for t in report["timeline"]]
    out.append("\n## 线索卡")
    out += [f"- {c}" for c in report["clues"]]
    out.append(f"\n## 主持人手册（勿剧透）\n真凶：{report['killer']}。"
               "作案手法：停电三分钟内用备用钥匙进书房，"
               "在茶中下毒后从窗户翻出并嫁祸园丁。"
               "复盘时按时间线逐条回收线索。")
    out.append("\n说明：本地生成可玩骨架；有本地大模型时扩写"
               "每人完整剧本与三轮搜证。")
    return "\n".join(out)


# --------------------------------------------------------------- AI 辩论陪练
def debate_practice(text):
    text = str(text or "").strip()
    if not text:
        raise ValueError("请填写辩题；你的论点可加在「---我的论点---」之后")
    parts = re.split(r"\n\s*-{2,}\s*(?:我的论点|论点)\s*-{0,}\s*\n", text)
    topic, mine = parts[0].strip(), parts[1] if len(parts) > 1 else ""
    pro = [f"从效率看：支持「{topic}」能减少重复劳动，把时间留给"
           "更有价值的事",
           "从公平看：规则统一对所有人一致，减少暗箱与特权",
           "从长期看：短期阵痛换长期收益，历史案例可佐证"]
    con = [f"从成本看：反对「{topic}」——落地成本被低估，"
           "执行中会变形",
           "从个体看：一刀切忽视差异，弱势一方受损最重",
           "从风险看：最坏情况无人兜底，收益却不确定"]
    rebuttals = ["对方说效率，你问：效率的收益归谁？数据在哪？",
                 "对方举个例，你问：个例能否推广？样本量多少？",
                 "对方谈长期，你问：短期受损的人怎么办？补偿机制呢？"]
    questions = [f"「{topic}」的定义边界在哪？极端情况还成立吗？",
                 "如果只能保留一个论点，你选哪个？为什么？",
                 "对方最强的论点是什么？你如何正面回应？"]
    score, feedback = None, []
    if mine:
        score = 60
        if re.search(r"\d|数据|研究|案例|例如", mine):
            score += 15
        else:
            feedback.append("缺数据/案例支撑，补一个具体例子")
        if any(k in mine for k in ("因为", "所以", "因此", "导致")):
            score += 10
        else:
            feedback.append("因果链不明显，用「因为…所以…」串起来")
        if any(k in mine for k in ("对方", "反方", "有人说")):
            score += 10
        else:
            feedback.append("没预判对方反驳，提前埋一句回应")
        if len(mine) < 80:
            feedback.append("论点太短，展开到 200 字左右更有说服力")
            score -= 5
        score = max(0, min(100, score))
    return {"topic": topic, "pro": pro, "con": con,
            "rebuttals": rebuttals, "questions": questions,
            "score": score, "feedback": feedback}


def format_debate(report, lang="zh-CN"):
    out = [f"辩论陪练｜辩题：{report['topic']}", "\n## 正方论点"]
    out += [f"- {x}" for x in report["pro"]]
    out.append("\n## 反方论点")
    out += [f"- {x}" for x in report["con"]]
    out.append("\n## 攻防话术")
    out += [f"- {x}" for x in report["rebuttals"]]
    out.append("\n## 陪练提问（先自己答，再看论点）")
    out += [f"{i}. {q}" for i, q in enumerate(report["questions"], 1)]
    if report["score"] is not None:
        out.append(f"\n## 你的论点评分：{report['score']}/100")
        out += [f"- {f}" for f in report["feedback"]] or \
            ["- 结构完整，可以上场了"]
    out.append("\n说明：本地陪练框架；有本地大模型时可真人对辩多轮。")
    return "\n".join(out)


# --------------------------------------------------------------- AI 错题本
_MISTAKE_SUBJECTS = [
    ("数学", ("方程", "函数", "几何", "概率", "导数", "三角", "数列")),
    ("语文", ("文言文", "阅读理解", "作文", "古诗", "成语")),
    ("英语", ("语法", "时态", "单词", "阅读", "完形", "从句")),
    ("物理", ("力学", "电路", "光学", "能量", "速度", "压强")),
    ("化学", ("方程式", "氧化", "酸碱", "元素", "溶液")),
    ("生物", ("细胞", "遗传", "光合", "生态")),
    ("历史", ("朝代", "战争", "改革", "条约")),
    ("地理", ("气候", "地形", "经纬", "洋流")),
]


def mistake_book(text, today=None):
    today = today or date.today()
    chunks = [c.strip() for c in re.split(r"\n\s*-{3,}\s*\n|\n{2,}",
                                          str(text or "")) if c.strip()]
    if not chunks:
        raise ValueError("每道错题一段（空行分隔），写清题目/我的答案/"
                         "正确答案/知识点")
    items = []
    for chunk in chunks:
        def field(*labels):
            for label in labels:
                m = re.search(label + r"\s*[:：]\s*([^\n]+)", chunk)
                if m:
                    return m.group(1).strip()
            return ""

        question = field("题目", "题干", "问题") or chunk.splitlines()[0]
        subject = next((s for s, keys in _MISTAKE_SUBJECTS
                        if any(k in chunk for k in keys)), "综合")
        items.append({
            "question": question[:120],
            "my_answer": field("我的答案", "错答", "我选"),
            "correct": field("正确答案", "正解", "答案"),
            "knowledge": field("知识点", "考点") or subject,
            "subject": subject,
            "reason": field("错因", "原因") or
            "待分析：概念不清/粗心/审题失误三选一"})
    schedule = [(today + timedelta(days=d)).isoformat()
                for d in (1, 3, 7, 15, 30)]
    by_subject = Counter(i["subject"] for i in items)
    return {"items": items, "schedule": schedule,
            "by_subject": dict(by_subject)}


def mistakes_tsv(report):
    rows = []
    for i in report["items"]:
        front = i["question"] + (f"（我曾错答：{i['my_answer']}）"
                                 if i["my_answer"] else "")
        back = (f"正确答案：{i['correct'] or '见解析'}｜知识点："
                f"{i['knowledge']}｜错因：{i['reason']}")
        rows.append(f"{front}\t{back}\t{i['subject']}")
    return "\n".join(rows) + "\n"


def format_mistakes(report, lang="zh-CN", saved=""):
    out = [f"错题本：{len(report['items'])} 题｜"
           + "、".join(f"{k}{v}题" for k, v in
                       report["by_subject"].items()), ""]
    for i, item in enumerate(report["items"], 1):
        out.append(f"{i}. [{item['subject']}·{item['knowledge']}] "
                   f"{item['question']}")
        if item["my_answer"] or item["correct"]:
            out.append(f"   我答：{item['my_answer'] or '?'} → "
                       f"正确：{item['correct'] or '?'}")
        out.append(f"   错因：{item['reason']}")
    out.append("\n复习排期（间隔重复）：" +
               " → ".join(report["schedule"]))
    if saved:
        out.append(f"Anki 卡片 TSV 已保存：{saved}")
    out.append("\n说明：按 1/3/7/15/30 天复习；有本地大模型时"
               "可生成同类变式题。")
    return "\n".join(out)


# --------------------------------------------------------------- AI 背单词
def vocab_cards(text, today=None):
    today = today or date.today()
    words = []
    for ln in lines(text):
        m = re.match(r"^([A-Za-z][A-Za-z\-']{1,30})\s*"
                     r"(?:[:：=,，\t]\s*(.+))?$", ln)
        if not m:
            continue
        word, meaning = m.group(1), (m.group(2) or "").strip()
        phonetic = ""
        pm = re.search(r"/([^/]{2,30})/", meaning)
        if pm:
            phonetic = "/" + pm.group(1) + "/"
            meaning = meaning.replace(pm.group(0), "").strip(" ，,")
        words.append({"word": word, "meaning": meaning,
                      "phonetic": phonetic})
    if not words:
        raise ValueError("每行一个单词，可带释义：apple 苹果 / "
                         "abandon: 放弃")
    for w in words:
        stem = w["word"][:4]
        w["mnemonic"] = (f"把 {w['word']} 拆成 {stem}- + "
                         f"{w['word'][4:] or '词尾'}，联想一个画面"
                         + (f"记住「{w['meaning']}」" if w["meaning"]
                            else "（补上释义后联想更牢）"))
        w["cloze"] = (f"Please use the word ____ in a sentence "
                      f"about {w['meaning'] or 'daily life'}.")
    missing = [w["word"] for w in words if not w["meaning"]]
    schedule = [(today + timedelta(days=d)).isoformat()
                for d in (0, 1, 3, 7, 15, 30)]
    return {"words": words, "missing_meaning": missing,
            "schedule": schedule}


def vocab_tsv(report):
    rows = []
    for w in report["words"]:
        front = w["word"] + (f" {w['phonetic']}" if w["phonetic"] else "")
        back = (w["meaning"] or "（待补释义）") + "｜" + w["mnemonic"]
        rows.append(f"{front}\t{back}\tvocab")
    return "\n".join(rows) + "\n"


def format_vocab(report, lang="zh-CN", saved=""):
    out = [f"背单词：{len(report['words'])} 个", ""]
    for w in report["words"]:
        out.append(f"- {w['word']}"
                   + (f" {w['phonetic']}" if w["phonetic"] else "")
                   + f"：{w['meaning'] or '（待补释义）'}")
        out.append(f"  记忆法：{w['mnemonic']}")
        out.append(f"  自测：{w['cloze']}")
    out.append("\n复习排期：" + " → ".join(report["schedule"]))
    if report["missing_meaning"]:
        out.append("⚠ 缺释义：" + "、".join(report["missing_meaning"])
                   + "（不内置词典，请随词表补释义或装本地模型补全）")
    if saved:
        out.append(f"Anki 卡片 TSV 已保存：{saved}")
    return "\n".join(out)
