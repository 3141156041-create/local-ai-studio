import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from local_ai_studio import engines
from local_ai_studio.catalog import (MODELS, TOOLS, TOOL_BY_ID, best_model,
                                     recommend_models)
from local_ai_studio.evolve import Evolve
from local_ai_studio.i18n import LANGS, UI, normalize_lang
from local_ai_studio.webui import render_html, status


def fake_hw(vram=8, ram=32):
    return SimpleNamespace(effective_vram=vram, ram_gb=ram)


class CatalogTest(unittest.TestCase):
    def test_tools_cover_market_features(self):
        ids = {t["id"] for t in TOOLS}
        for needed in ("chat", "writing", "comic_drama", "text2video",
                       "text2image", "trim", "merge", "subtitle", "tts",
                       "stt", "doc_qa", "prompt_opt", "slideshow"):
            self.assertIn(needed, ids)
        self.assertGreaterEqual(len(TOOLS), 30)

    def test_recommend_by_hardware(self):
        strong = recommend_models(fake_hw(24, 64), "chat")
        self.assertEqual(strong[0]["tier"], "smooth")
        self.assertIn("14b", strong[0]["tag"])
        weak = recommend_models(fake_hw(0, 8), "chat")
        self.assertTrue(all(m["tier"] != "smooth" for m in weak))
        self.assertEqual(best_model(fake_hw(8, 32), "code")["tag"],
                         "qwen2.5-coder:7b")

    def test_tool_status_honest(self):
        eng = engines.detect_engines()
        eng.update(ollama_running=False, ollama_models=[], ffmpeg=True,
                   comfyui=False, sdwebui=False)
        st, note = engines.tool_status(TOOL_BY_ID["chat"], fake_hw(), eng)
        self.assertEqual(st, "need_engine")
        st, _ = engines.tool_status(TOOL_BY_ID["trim"], fake_hw(), eng)
        self.assertEqual(st, "ready")
        st, _ = engines.tool_status(TOOL_BY_ID["text2video"],
                                    fake_hw(24, 64), eng)
        self.assertEqual(st, "need_engine")

    def test_catalog_json_in_sync(self):
        root = Path(__file__).resolve().parents[1]
        data = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
        self.assertEqual(len(data["tools"]), len(TOOLS))
        self.assertEqual(set(data["models"]), set(MODELS))


class EvolveTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.ev = Evolve(Path(self.tmp) / "evolve.json")

    def test_memory_and_context(self):
        self.ev.remember("我做AI漫剧，喜欢热血风格，竖屏")
        ctx = self.ev.build_context("帮我写漫剧第一集")
        self.assertIn("热血", ctx)

    def test_knowledge_search(self):
        self.ev.add_knowledge("产品手册", "退货政策：七天无理由退货，运费买家承担。")
        self.ev.add_knowledge("天气", "明天晴天适合出门。")
        hits = self.ev.search_knowledge("退货运费谁承担")
        self.assertTrue(hits and hits[0]["title"] == "产品手册")

    def test_feedback_distills_rules_and_level(self):
        for _ in range(2):
            self.ev.feedback("writing", "写一篇给宝妈看的奶粉文案，要具体场景",
                             "结果", 1)
        self.assertEqual(self.ev.tool_win_rate("writing"), 1.0)
        self.assertTrue(self.ev.data["rules"])
        self.assertGreaterEqual(self.ev.level()["score"], 4)

    def test_optimize_prompt_uses_memory(self):
        self.ev.remember("我喜欢简短有力的文案")
        out = self.ev.optimize_prompt("写个标题", "title_tags")
        self.assertIn("简短有力", out)
        self.assertIn("【任务】", out)

    def test_persistence_and_export_import(self):
        self.ev.remember("偏好A")
        again = Evolve(Path(self.tmp) / "evolve.json")
        self.assertEqual(len(again.data["memories"]), 1)
        other = Evolve(Path(self.tmp) / "other.json")
        other.import_data(self.ev.export())
        self.assertEqual(len(other.data["memories"]), 1)


class EngineTest(unittest.TestCase):
    def test_srt_from_script(self):
        srt = engines.srt_from_script("大家好。今天我们聊聊本地大模型！")
        self.assertIn("-->", srt)
        self.assertIn("大家好", srt)

    def test_parse_storyboard(self):
        text = ("第1格|少年站在废丹房门口|旁白：十年了|a boy at old door, "
                "anime style\n第2格|炉底传来声音|魔尊：小子|dark furnace glow")
        panels = engines.parse_storyboard(text)
        self.assertEqual(len(panels), 2)
        self.assertIn("anime", panels[0]["prompt"])
        self.assertIn("-->", engines.comic_srt(panels))

    @unittest.skipUnless(shutil.which("ffmpeg"), "需要 ffmpeg")
    def test_ffmpeg_slideshow_and_trim(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.environ["HOME"] = tmp
            imgs = []
            for i, color in enumerate(("red", "blue")):
                img = Path(tmp) / f"{i}.png"
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error",
                                "-f", "lavfi", "-i",
                                f"color={color}:size=320x568", "-frames:v",
                                "1", str(img)], check=True)
                imgs.append(str(img))
            out = engines.slideshow(imgs, seconds=1)
            self.assertTrue(Path(out).exists() and Path(out).stat().st_size > 0)
            clip = engines.media_op("trim", out, {"start": 0, "end": 1})
            self.assertTrue(Path(clip).exists())


class UiTest(unittest.TestCase):
    def test_i18n_complete(self):
        keys = set(UI["zh-CN"])
        for lang in LANGS:
            self.assertEqual(set(UI[lang]), keys, lang)
            self.assertTrue(all(UI[lang].values()), lang)
        self.assertEqual(normalize_lang("en-US"), "en")
        self.assertEqual(normalize_lang("xx"), "zh-CN")

    def test_clean_minimal_no_flashy(self):
        html = render_html()
        self.assertIn("#f5f5f7", html)
        for banned in ("linear-gradient", "backdrop-filter", "box-shadow"):
            self.assertNotIn(banned, html)

    def test_simple_fast_ui(self):
        html = render_html()
        # 整卡可点 + 筛选 + 最近使用 + 快捷键 + 骨架屏 + toast
        for marker in ('data-chip', "las_recent", "STATUS_RANK",
                       "Ctrl K", "skel", 'id="toast"', 'role="button"',
                       "requestAnimationFrame(paintDrag)", "ptThumb",
                       "prefers-reduced-motion", "max-width:820px"):
            self.assertIn(marker, html, marker)
        # 反馈不再全量刷新状态（流畅度）
        self.assertNotIn('t("learned");await load(false)}', html)

    def test_engine_cache_and_gzip(self):
        import time as _time
        from local_ai_studio import webui
        first = webui.cached_engines(refresh=True)
        self.assertIs(webui.cached_engines(), first)
        webui._engines_at = _time.time() - 21
        self.assertIsNot(webui.cached_engines(), first)

    def test_status_shape(self):
        data = status()
        self.assertEqual(len(data["tools"]), len(TOOLS))
        self.assertIn("level", data["evolve"])
        self.assertIn("ollama_models", data["engines"])



class TestAppNames(unittest.TestCase):
    EXPECTED = ('本地AI工具箱', 'Local AI Studio', 'ローカルAIツール箱', '로컬 AI 도구함', 'Estudio de IA local', 'Studio IA local', 'Lokales KI-Studio', 'Estúdio de IA local', 'Локальная ИИ-студия', 'استوديو الذكاء الاصطناعي المحلي')

    def test_app_names_10_langs(self):
        from local_ai_studio.i18n import APP_NAMES, LANGS, app_name
        self.assertEqual(len(APP_NAMES), 10)
        self.assertEqual(tuple(APP_NAMES), self.EXPECTED)
        self.assertEqual(len(LANGS), 10)
        for lang, name in zip(LANGS, self.EXPECTED):
            self.assertEqual(app_name(lang), name, lang)
        self.assertEqual(app_name("zh-CN"), self.EXPECTED[0])
        self.assertEqual(app_name("en-US"), self.EXPECTED[1])
        self.assertEqual(app_name("xx-unknown"), self.EXPECTED[0])
        self.assertEqual(app_name(None), self.EXPECTED[0])
        self.assertEqual(app_name(""), self.EXPECTED[0])

    def test_ui_title_follows_language(self):
        from local_ai_studio.i18n import LANGS, UI
        for lang, name in zip(LANGS, self.EXPECTED):
            self.assertEqual(UI[lang]["app_name"], name, lang)
        self.assertNotEqual(UI["zh-CN"]["app_name"], UI["en"]["app_name"])

    def test_html_and_window_title_chinese(self):
        from local_ai_studio.app_html import HTML
        from local_ai_studio.webui import TITLE
        self.assertIn("<title>本地AI工具箱</title>", HTML)
        self.assertIn('document.title=t("app_name")', HTML)
        self.assertEqual(TITLE, "本地AI工具箱")

if __name__ == "__main__":
    unittest.main()
