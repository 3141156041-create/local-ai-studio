# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-aa82846e-f005999f
"""可信三件套测试：答案核查 / 内容标识 / 适不适合我。"""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from local_ai_studio import trust
from local_ai_studio.catalog import TOOL_BY_ID
from local_ai_studio.i18n import LANGS, UI
from local_ai_studio.webui import render_html, run_tool


def hw(vram=8, ram=40, disk=200):
    return SimpleNamespace(effective_vram=vram, ram_gb=ram,
                           disk_free_gb=disk)


class CheckTest(unittest.TestCase):
    def test_flags_unsupported_numbers_and_absolutes(self):
        r = trust.check_answer(
            "这款产品销量必然增长300%，所有人都说好。市场规模达到5亿元。")
        self.assertLess(r["score"], 80)
        self.assertTrue(r["claims"])
        self.assertTrue(any("无引用" in i or "没有" in i
                            for i in r["issues"]))

    def test_cited_answer_scores_high(self):
        text = ("据统计局数据，2025年产量增长5%[1]。"
                "详见 https://example.com/report 。\n"
                "[1] 国家统计局年度报告")
        r = trust.check_answer(text)
        self.assertGreaterEqual(r["score"], 80)
        self.assertEqual(r["cites"], [1])
        self.assertEqual(r["refs"], [1])

    def test_sources_cross_check_numbers(self):
        text = ("产量增长5%，收入达到10亿元。\n---来源---\n"
                "官方公报：产量增长5%。")
        r = trust.check_answer(text)
        self.assertTrue(r["has_sources"])
        flags = [f for c in r["claims"] for f in c["flags"]]
        self.assertTrue(any("找不到出处" in f for f in flags))
        self.assertIn("核查结论", trust.format_check(r))

    def test_missing_reference_detected(self):
        r = trust.check_answer("研究证明效果提升20%[3]，结论可靠。")
        self.assertTrue(any("参考条目" in i for i in r["issues"]))


class LabelTest(unittest.TestCase):
    def test_label_package_and_verify(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = trust.make_label(
                "标题：废土漫剧第一集\n模型：qwen2.5:7b\n作者：离雨\n"
                "陆野站在城墙上，望着远方的沙暴。",
                out_dir=tmp)
            self.assertIn("AI 生成", result["visible"])
            self.assertIn("废土漫剧第一集", result["caption"])
            self.assertEqual(len(result["saved"]), 3)
            record = json.loads(Path(result["saved"][0]).read_text(
                encoding="utf-8"))
            self.assertTrue(record["ai_generated"])
            self.assertTrue(trust.verify_label(
                record, "陆野站在城墙上，望着远方的沙暴。"))
            self.assertFalse(trust.verify_label(record, "被改过的内容"))
            labeled = Path(result["saved"][2]).read_text(encoding="utf-8")
            self.assertIn("本内容由 AI 生成", labeled)

    def test_label_file_sidecar(self):
        with tempfile.TemporaryDirectory() as tmp:
            media = Path(tmp) / "cover.png"
            media.write_bytes(b"\x89PNG fake")
            result = trust.make_label("", str(media), out_dir=tmp)
            self.assertEqual(result["record"]["file"], "cover.png")
            self.assertTrue(trust.verify_label(result["record"],
                                               file_path=str(media)))
            with self.assertRaises(ValueError):
                trust.make_label("", str(Path(tmp) / "nope.png"))


class FitTest(unittest.TestCase):
    def test_catalog_model_fits(self):
        r = trust.fit_check("qwen2.5:7b 预算0", hw())
        self.assertEqual(r["verdict"], "适合")
        self.assertEqual(r["name"], "qwen2.5:7b")

    def test_big_model_too_heavy_for_weak_pc(self):
        r = trust.fit_check("wan2.1-14b 文生视频", hw(vram=4, ram=16))
        self.assertEqual(r["verdict"], "不适合")
        self.assertTrue(r["alternatives"])

    def test_unknown_tool_specs_and_budget(self):
        r = trust.fit_check("某AI剪辑工具 显存需要16GB 内存需要32GB "
                            "月费99 预算50", hw())
        self.assertLess(r["score"], 80)
        self.assertTrue(any("超预算" in x for x in r["reasons"]))
        self.assertIn("适不适合我", trust.format_fit(r))


class IntegrationTest(unittest.TestCase):
    def test_tools_registered_builtin_ready(self):
        for tid in ("cite_guard", "ai_label", "fit_check"):
            self.assertIn(tid, TOOL_BY_ID)
            self.assertEqual(TOOL_BY_ID[tid]["engine"], "builtin")
            for lang in LANGS:
                self.assertTrue(UI[lang][tid], (lang, tid))
                self.assertTrue(UI[lang][tid + "_hint"], (lang, tid))

    def test_run_tool_end_to_end(self):
        out = run_tool("cite_guard", "销量必然增长300%，所有人都说好。")
        self.assertIn("核查结论", out["result"])
        out = run_tool("fit_check", "qwen2.5:7b 预算0")
        self.assertIn("适不适合我", out["result"])
        html = render_html()
        self.assertIn("cite_guard", html)
        for banned in ("linear-gradient", "backdrop-filter", "box-shadow"):
            self.assertNotIn(banned, html)


if __name__ == "__main__":
    unittest.main()
