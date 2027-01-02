# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-aa82846e-f005999f
"""生活四件套：AI 客服话术 / AI 选题助手 / AI 读书笔记 / AI 记账。

全部本地、零依赖；选题不联网追热点，记账数据只在本机。
"""
import csv
import io
import re
from collections import Counter, defaultdict
from datetime import date, timedelta

from .office import lines, sentences

# --------------------------------------------------------------- AI 客服话术
_SERVICE_SCENES = [
    ("退款退货", ("退款", "退货", "退钱", "不想要了"),
     "您好，非常抱歉给您带来不便。您申请的退款我们已经收到，"
     "会按原支付方式退回，到账时间以银行/平台通知为准，"
     "我这边帮您加急跟进，有进展第一时间告诉您。",
     "退款按规则处理：商品完好可退，运费承担方以页面说明为准；"
     "我先帮您登记，审核结果会短信通知您。"),
    ("发货延迟", ("发货", "快递", "物流", "还没到", "延迟", "催"),
     "您好，让您久等了真的很抱歉。我刚帮您查了物流，包裹已经在路上，"
     "我会盯着进度，有异常马上联系您，也帮您向仓库催优先处理。",
     "物流时效受承运商影响，我已帮您催件；超过承诺时效可按规则申请补偿。"),
    ("质量问题", ("坏了", "质量", "破损", "故障", "不能用", "瑕疵"),
     "您好，收到这样的商品确实很影响心情，先向您道歉。"
     "麻烦您拍一张问题位置的照片发我，我立刻帮您安排换货或退款，"
     "来回运费由我们承担。",
     "请提供照片/视频核实问题，核实后按质保规则换新或维修。"),
    ("价格争议", ("太贵", "降价", "优惠", "便宜", "差价", "活动"),
     "您好，理解您对价格的在意。当前活动价已经是这一期最低，"
     "我帮您看看有没有可用的优惠券或赠品，能争取的都帮您争取。",
     "价格以页面标价为准，活动期间下单享受活动价，差价按保价规则处理。"),
    ("投诉情绪", ("投诉", "差评", "生气", "垃圾", "骗人", "态度"),
     "您好，您说得对，这次体验确实没做好，我先向您道歉。"
     "您把问题交给我，我全程跟进到底，处理结果不满意您可以随时找我。",
     "您的反馈已登记并升级处理，我们会在承诺时限内给您答复。"),
]
_SERVICE_FORBIDDEN = ("不知道", "没办法", "不关我事", "你自己看",
                      "爱买不买", "就这样", "催什么催", "别问了")


def service_scripts(text):
    text = str(text or "").strip()
    if not text:
        raise ValueError("请描述客户问题，或粘贴客户原话/你的话术草稿")
    scene, polite, firm = "通用咨询", None, None
    for name, keys, p, f in _SERVICE_SCENES:
        if any(k in text for k in keys):
            scene, polite, firm = name, p, f
            break
    if polite is None:
        polite = ("您好，感谢您的咨询。您的问题我已经记下了，"
                  "正在帮您核实，稍后给您准确答复；期间有补充随时告诉我。")
        firm = "您好，已收到您的问题，我们核实后在承诺时限内回复您。"
    forbidden = [w for w in _SERVICE_FORBIDDEN if w in text]
    return {"scene": scene, "polite": polite, "firm": firm,
            "forbidden": forbidden,
            "closing": "还有其他需要我帮忙的吗？祝您生活愉快，"
                       "后续有问题随时找我。"}


def format_service(report, lang="zh-CN"):
    out = [f"客服话术｜场景：{report['scene']}", "",
           "【安抚版】", report["polite"], "",
           "【规则版】", report["firm"], "",
           "【收尾】", report["closing"]]
    if report["forbidden"]:
        out.append("\n⚠ 你的草稿里有忌讳说法：" +
                   "、".join(report["forbidden"]) +
                   "，建议换成上面的表达。")
    out.append("\n说明：本地话术库按场景生成；有本地大模型时"
               "会结合客户原话再定制一版。")
    return "\n".join(out)


# --------------------------------------------------------------- AI 选题助手
_TOPIC_ANGLES = [
    ("避坑", "{n}新手最容易踩的5个坑，第3个最费钱"),
    ("清单", "做{n}前先备齐这份清单，少走半年弯路"),
    ("对比", "{n}两种做法实测对比，结果和想的不一样"),
    ("复盘", "我做{n}失败了3次，复盘出这条规律"),
    ("教程", "手把手教你{n}：从0到能用只要三步"),
    ("省钱", "{n}不用花大钱，免费方案实测够用"),
    ("误区", "关于{n}，90%的人都理解错了"),
    ("案例", "一个真实案例看懂{n}怎么落地"),
    ("趋势", "2027年{n}的新变化，现在布局还来得及"),
    ("问答", "粉丝问爆的{n}问题，一次答完"),
    ("挑战", "连续7天实测{n}，数据全公开"),
    ("工具", "我私藏的{n}工具清单，全是免费的"),
]


def topic_ideas(text):
    text = str(text or "").strip()
    if not text:
        raise ValueError("请填写领域/账号定位，例如：本地AI工具，"
                         "面向普通上班族，短视频")
    niche = re.split(r"[，,；;。\n]", text)[0].strip()[:30] or text[:30]
    platform = next((p for p in ("短视频", "小红书", "公众号", "B站",
                                 "抖音", "知乎", "头条") if p in text),
                    "全平台")
    ideas = []
    for i, (angle, tpl) in enumerate(_TOPIC_ANGLES):
        ideas.append({"angle": angle, "title": tpl.format(n=niche),
                      "hook": f"前3秒：先抛结论——{angle}这件事，"
                              f"做{niche}的人都该知道",
                      "format": ("竖屏口播+实测画面" if platform in
                                 ("短视频", "抖音") else
                                 "图文清单+实拍图" if platform == "小红书"
                                 else "长文/视频均可"),
                      "score": 92 - i * 2})
    calendar = [ideas[i % len(ideas)]["title"] for i in range(7)]
    return {"niche": niche, "platform": platform, "ideas": ideas,
            "calendar": calendar}


def format_topics(report, lang="zh-CN"):
    out = [f"选题助手｜{report['niche']}（{report['platform']}）", ""]
    for i, idea in enumerate(report["ideas"], 1):
        out.append(f"{i}. [{idea['angle']}·{idea['score']}分] "
                   f"{idea['title']}")
        out.append(f"   钩子：{idea['hook']}｜形式：{idea['format']}")
    out.append("\n一周排期：")
    out += [f"周{d}：{t}" for d, t in zip("一二三四五六日",
                                          report["calendar"])]
    out.append("\n说明：本地按角度库生成，不联网追热点；"
               "有本地大模型时会结合你的定位再扩一批。")
    return "\n".join(out)


# --------------------------------------------------------------- AI 读书笔记
def reading_notes(text):
    text = str(text or "").strip()
    if len(text) < 80:
        raise ValueError("请粘贴书摘/章节原文（或填文本文件路径）")
    sents = [s for s in sentences(text) if len(s) >= 12]
    freq = Counter(re.findall(r"[\u4e00-\u9fff]{2,4}", text))
    stop = {"我们", "他们", "这个", "那个", "就是", "没有", "一个",
            "什么", "这样", "时候", "因为", "所以", "但是", "如果"}
    keywords = [w for w, _ in freq.most_common(40) if w not in stop][:10]

    def sent_score(s):
        return sum(freq[w] for w in keywords if w in s) + len(s) / 50

    ranked = sorted(sents, key=sent_score, reverse=True)
    summary = [s for s in sents if s in ranked[:5]][:5]
    quotes = sorted(sents, key=lambda s: -abs(len(s) - 45))[:3]
    cards = [{"front": f"「{k}」在这段里指什么？",
              "back": next((s for s in sents if k in s), "")[:100]}
             for k in keywords[:6]]
    questions = [f"作者为什么强调「{k}」？对你有什么启发？"
                 for k in keywords[:3]]
    return {"keywords": keywords, "summary": summary, "quotes": quotes,
            "cards": cards, "questions": questions, "chars": len(text)}


def format_reading(report, lang="zh-CN", saved=""):
    out = [f"# 读书笔记（原文 {report['chars']} 字）", "",
           "关键词：" + "、".join(report["keywords"]),
           "\n## 要点摘要"]
    out += [f"- {s}" for s in report["summary"]]
    out.append("\n## 金句摘录")
    out += [f"> {q}" for q in report["quotes"]]
    out.append("\n## 思考题")
    out += [f"- {q}" for q in report["questions"]]
    out.append("\n## 记忆卡片（可导入 Anki）")
    out += [f"- Q：{c['front']}\n  A：{c['back']}"
            for c in report["cards"]]
    if saved:
        out.append(f"\n卡片 TSV 已保存：{saved}")
    out.append("\n说明：本地抽取式摘要；有本地大模型时叠加理解式解读。")
    return "\n".join(out)


# --------------------------------------------------------------- AI 记账
_LEDGER_CATEGORIES = [
    ("餐饮", ("饭", "餐", "咖啡", "奶茶", "外卖", "菜", "零食")),
    ("交通", ("打车", "地铁", "公交", "加油", "停车", "机票", "火车")),
    ("购物", ("买", "购物", "衣服", "鞋", "淘宝", "京东", "拼多多")),
    ("居住", ("房租", "水电", "物业", "宽带")),
    ("娱乐", ("电影", "游戏", "会员", "旅游", "门票")),
    ("医疗", ("药", "医院", "体检", "挂号")),
    ("学习", ("书", "课程", "培训", "学费")),
    ("收入", ("工资", "奖金", "报销到账", "收入", "兼职", "红包")),
]


def parse_ledger(text, today=None):
    today = today or date.today()
    entries, bad = [], []
    for ln in lines(text):
        if re.match(r"^(日期|date)[,，\t]", ln, re.I):
            continue
        m = re.search(r"([+-]?[\d,]+(?:\.\d+)?)\s*(元|块)?\s*$", ln)
        if not m:
            m = re.search(r"(?:¥|￥)\s*([+-]?[\d,]+(?:\.\d+)?)", ln)
        if not m:
            bad.append(ln)
            continue
        amount = float(m.group(1).replace(",", ""))
        desc = (ln[:m.start()] + ln[m.end():]).strip(" ，,、:：")
        day = today
        dm = re.search(r"(\d{4})[-/](\d{1,2})[-/](\d{1,2})", ln)
        if dm:
            day = date(int(dm.group(1)), int(dm.group(2)),
                       int(dm.group(3)))
            desc = desc.replace(dm.group(0), "").strip(" ，,")
        elif "昨天" in ln:
            day = today - timedelta(days=1)
        elif "前天" in ln:
            day = today - timedelta(days=2)
        desc = re.sub(r"^(今天|昨天|前天)\s*", "", desc)
        category = next((c for c, keys in _LEDGER_CATEGORIES
                         if any(k in desc for k in keys)), "其他")
        income = category == "收入" or amount > 0 and any(
            k in desc for k in ("工资", "奖金", "收入", "到账"))
        if amount < 0:
            income = False
        entries.append({"date": day.isoformat(),
                        "desc": desc or category,
                        "category": category,
                        "amount": abs(amount),
                        "type": "收入" if income else "支出"})
    if not entries:
        raise ValueError("没识别到账目，每行一笔，例如：午饭 35 / "
                         "2027-01-01 打车 28 / 工资 8000")
    by_cat, by_month = defaultdict(float), defaultdict(float)
    for e in entries:
        if e["type"] == "支出":
            by_cat[e["category"]] += e["amount"]
            by_month[e["date"][:7]] += e["amount"]
    seen, dupes = Counter(), []
    for e in entries:
        key = (e["date"], e["desc"], e["amount"])
        seen[key] += 1
        if seen[key] == 2:
            dupes.append(f"{e['date']} {e['desc']} ¥{e['amount']:.2f}")
    income_total = sum(e["amount"] for e in entries
                       if e["type"] == "收入")
    expense_total = sum(e["amount"] for e in entries
                        if e["type"] == "支出")
    return {"entries": entries, "bad": bad, "duplicates": dupes,
            "income": round(income_total, 2),
            "expense": round(expense_total, 2),
            "balance": round(income_total - expense_total, 2),
            "by_category": dict(by_cat), "by_month": dict(by_month)}


def ledger_csv(report):
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["日期", "说明", "类别", "类型", "金额"])
    for e in report["entries"]:
        w.writerow([e["date"], e["desc"], e["category"], e["type"],
                    f"{e['amount']:.2f}"])
    return buf.getvalue()


def format_ledger(report, lang="zh-CN", saved=""):
    out = [f"记账：{len(report['entries'])} 笔｜收入 "
           f"¥{report['income']:.2f}｜支出 ¥{report['expense']:.2f}"
           f"｜结余 ¥{report['balance']:.2f}", ""]
    for e in report["entries"]:
        sign = "+" if e["type"] == "收入" else "-"
        out.append(f"{e['date']} {e['desc']}（{e['category']}）"
                   f" {sign}¥{e['amount']:.2f}")
    if report["by_category"]:
        out.append("\n支出按类别：" + "、".join(
            f"{k} ¥{v:.2f}" for k, v in sorted(
                report["by_category"].items(), key=lambda x: -x[1])))
    if report["by_month"]:
        out.append("支出按月份：" + "、".join(
            f"{k} ¥{v:.2f}" for k, v in sorted(report["by_month"].items())))
    if report["duplicates"]:
        out.append("\n⚠ 疑似重复记账：" + "；".join(report["duplicates"]))
    if report["bad"]:
        out.append("⚠ 没识别的行：" + "；".join(report["bad"][:5]))
    if saved:
        out.append(f"\n账本 CSV 已保存：{saved}")
    out.append("\n说明：每行一笔，支持「昨天午饭35」「2027-01-01 打车28」"
               "「工资8000」；数据只在本机。")
    return "\n".join(out)
