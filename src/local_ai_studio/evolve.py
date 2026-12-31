# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-aa82846e-f005999f
"""进化系统：记忆、反馈学习、提示优化、知识积累——越用越聪明。

全部存本机 JSON（默认 ~/.local-ai-studio/evolve.json），不上传。
- 记忆：偏好/事实/风格，自动注入每次大模型调用
- 反馈学习：好用/不好用评分，统计每个工具与提示模板的胜率，
  自动把高胜率写法沉淀为「经验规则」注入后续提示
- 提示优化：按历史成功样本改写粗糙提示（无模型时用规则引擎）
- 知识积累：文档/笔记入库，TF 检索相关片段注入回答（本地 RAG）
- 进化等级：按记忆+知识+反馈量升级，给用户看得见的成长
"""
import json
import math
import os
import re
import time
from collections import Counter
from pathlib import Path


def data_dir():
    d = Path(os.environ.get("LOCAL_AI_STUDIO_HOME",
                            Path.home() / ".local-ai-studio"))
    d.mkdir(parents=True, exist_ok=True)
    return d


def _tokens(text):
    text = str(text or "").lower()
    words = re.findall(r"[a-z0-9]+", text)
    han = re.findall(r"[\u4e00-\u9fff]", text)
    grams = ["".join(han[i:i + 2]) for i in range(len(han) - 1)]
    return words + han + grams


class Evolve:
    def __init__(self, path=None):
        self.path = Path(path) if path else data_dir() / "evolve.json"
        self.data = {"memories": [], "knowledge": [], "feedback": [],
                     "history": [], "rules": [], "stats": {}}
        if self.path.exists():
            try:
                loaded = json.loads(self.path.read_text(encoding="utf-8"))
                if isinstance(loaded, dict):
                    self.data.update(loaded)
            except Exception:
                pass

    def save(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.data, ensure_ascii=False, indent=1),
                       encoding="utf-8")
        tmp.replace(self.path)

    # ---------------------------------------------------------- 记忆
    def remember(self, text, kind="preference"):
        text = str(text).strip()
        if not text:
            return None
        for m in self.data["memories"]:
            if m["text"] == text:
                m["uses"] = m.get("uses", 0) + 1
                self.save()
                return m
        item = {"text": text, "kind": kind, "ts": int(time.time()), "uses": 0}
        self.data["memories"].append(item)
        self.save()
        return item

    def forget(self, text):
        before = len(self.data["memories"])
        self.data["memories"] = [m for m in self.data["memories"]
                                  if m["text"] != text]
        self.save()
        return before - len(self.data["memories"])

    def relevant_memories(self, query, limit=5):
        q = Counter(_tokens(query))
        scored = []
        for m in self.data["memories"]:
            overlap = sum((Counter(_tokens(m["text"])) & q).values())
            scored.append((overlap, m.get("uses", 0), m))
        scored.sort(key=lambda x: (x[0], x[1]), reverse=True)
        picked = [m for s, _, m in scored if s > 0][:limit]
        if not picked:  # 无相关时带最近的偏好
            picked = self.data["memories"][-3:]
        return picked

    # ---------------------------------------------------------- 知识积累
    def add_knowledge(self, title, text, source="manual"):
        text = str(text).strip()
        if not text:
            return 0
        chunks = [text[i:i + 800] for i in range(0, len(text), 700)]
        for i, chunk in enumerate(chunks):
            self.data["knowledge"].append(
                {"title": title, "text": chunk, "source": source,
                 "part": i, "ts": int(time.time())})
        self.save()
        return len(chunks)

    def search_knowledge(self, query, limit=4):
        docs = self.data["knowledge"]
        if not docs:
            return []
        q = Counter(_tokens(query))
        if not q:
            return []
        df = Counter()
        doc_tokens = []
        for d in docs:
            toks = Counter(_tokens(d["title"] + " " + d["text"]))
            doc_tokens.append(toks)
            df.update(toks.keys())
        scored = []
        for d, toks in zip(docs, doc_tokens):
            score = 0.0
            for tok, cnt in q.items():
                if tok in toks:
                    idf = math.log(1 + len(docs) / (1 + df[tok]))
                    score += cnt * idf * (1 + math.log(toks[tok]))
            if score:
                scored.append((score, d))
        scored.sort(key=lambda x: x[0], reverse=True)
        return [d for _, d in scored[:limit]]

    # ---------------------------------------------------------- 反馈学习
    def feedback(self, tool, prompt, result, rating):
        """rating: 1 好用 / -1 不好用。沉淀经验规则。"""
        entry = {"tool": tool, "prompt": str(prompt)[:500],
                 "result_head": str(result)[:200], "rating": int(rating),
                 "ts": int(time.time())}
        self.data["feedback"].append(entry)
        stats = self.data["stats"].setdefault(tool, {"good": 0, "bad": 0})
        stats["good" if rating > 0 else "bad"] += 1
        self._distill_rules()
        self.save()
        return entry

    def tool_win_rate(self, tool):
        s = self.data["stats"].get(tool) or {}
        total = s.get("good", 0) + s.get("bad", 0)
        return round(s.get("good", 0) / total, 2) if total else None

    def _distill_rules(self):
        """从好评样本提炼可复用规则（长度/结构/关键词），去重保存。"""
        good = [f for f in self.data["feedback"] if f["rating"] > 0]
        rules = []
        if len(good) >= 2:
            avg_len = sum(len(f["prompt"]) for f in good) / len(good)
            if avg_len >= 60:
                rules.append("用户好评的需求通常写得很具体：主动补齐背景、"
                             "目标受众和期望格式再生成")
            tools = Counter(f["tool"] for f in good)
            top = tools.most_common(1)[0][0]
            rules.append(f"用户最满意的工具是「{top}」，保持其输出风格")
        bad = [f for f in self.data["feedback"] if f["rating"] < 0]
        if len(bad) >= 2:
            rules.append("避免空泛套话和流水账，给具体细节、例子和可执行步骤")
        for r in rules:
            if r not in self.data["rules"]:
                self.data["rules"].append(r)

    def record_history(self, tool, prompt):
        self.data["history"].append({"tool": tool, "prompt": str(prompt)[:300],
                                      "ts": int(time.time())})
        self.data["history"] = self.data["history"][-200:]
        self.save()

    # ---------------------------------------------------------- 提示优化
    def optimize_prompt(self, raw, tool=""):
        """规则引擎优化（无模型也能用）：补角色/结构/约束/自检，
        并注入记忆与历史好评风格。"""
        raw = str(raw).strip()
        if not raw:
            return raw
        parts = []
        memories = self.relevant_memories(raw, limit=3)
        if memories:
            parts.append("【已知用户偏好】" + "；".join(
                m["text"] for m in memories))
        parts.append("【任务】" + raw)
        parts.append("【要求】先给结论再展开；结构清晰分点；给具体例子和"
                     "可直接使用的成品，不要空泛套话；不确定的地方标注出来。")
        if self.data["rules"]:
            parts.append("【历史经验】" + "；".join(self.data["rules"][-3:]))
        good = [f for f in self.data["feedback"]
                if f["rating"] > 0 and (not tool or f["tool"] == tool)]
        if good:
            parts.append("【参考好评样本的写法】" + good[-1]["prompt"][:200])
        parts.append("【自检】输出前检查：是否完整回答、是否有细节、"
                     "格式是否方便直接使用。")
        return "\n".join(parts)

    def build_context(self, query):
        """注入大模型的上下文：相关记忆 + 知识片段 + 经验规则。"""
        blocks = []
        memories = self.relevant_memories(query)
        if memories:
            blocks.append("【用户记忆】\n" + "\n".join(
                "- " + m["text"] for m in memories))
            for m in memories:
                m["uses"] = m.get("uses", 0) + 1
        hits = self.search_knowledge(query)
        if hits:
            blocks.append("【知识库相关内容】\n" + "\n---\n".join(
                f"《{h['title']}》{h['text'][:500]}" for h in hits))
        if self.data["rules"]:
            blocks.append("【经验规则】\n" + "\n".join(
                "- " + r for r in self.data["rules"][-5:]))
        if blocks:
            self.save()
        return "\n\n".join(blocks)

    # ---------------------------------------------------------- 进化等级
    def level(self):
        score = (len(self.data["memories"]) * 3
                 + len(self.data["knowledge"]) * 2
                 + len(self.data["feedback"]) * 2
                 + len(self.data["history"]))
        lv = 1
        thresholds = [0, 20, 60, 150, 300, 600, 1000]
        for i, t in enumerate(thresholds, start=1):
            if score >= t:
                lv = i
        names = ["新手", "入门", "熟练", "懂你", "默契", "专家搭档", "专属大脑"]
        return {"level": lv, "name": names[min(lv, len(names)) - 1],
                "score": score,
                "memories": len(self.data["memories"]),
                "knowledge": len(self.data["knowledge"]),
                "feedback": len(self.data["feedback"]),
                "history": len(self.data["history"]),
                "rules": len(self.data["rules"])}

    def export(self):
        return json.dumps(self.data, ensure_ascii=False, indent=1)

    def import_data(self, text):
        loaded = json.loads(text)
        if not isinstance(loaded, dict):
            raise ValueError("格式不对")
        for key in self.data:
            if key in loaded:
                self.data[key] = loaded[key]
        self.save()
        return self.level()
