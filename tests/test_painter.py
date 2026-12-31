# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-aa82846e-f005999f
import json
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
import urllib.request
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from local_ai_studio import painter
from local_ai_studio.catalog import TOOL_BY_ID
from local_ai_studio.webui import make_server, render_html


def png_size(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True)
    w, h = out.stdout.strip().split(",")
    return int(w), int(h)


class PainterTest(unittest.TestCase):
    def test_catalog_and_metadata(self):
        self.assertIn("pro_painter", TOOL_BY_ID)
        self.assertGreaterEqual(len(painter.BRUSHES), 15)
        for brush in ("brush", "watercolor", "airbrush", "eraser",
                      "clone", "fill"):
            self.assertIn(brush, painter.BRUSHES)
        self.assertIn("multiply", painter.BLEND_MODES)
        self.assertIn("anime", painter.STYLES)

    def test_demo_project_layers(self):
        proj = painter.demo_project(256, 256)
        self.assertEqual(painter.validate_project(proj), [])
        self.assertEqual(len(proj["layers"]), 4)
        for layer in proj["layers"]:
            raw = painter.decode_data_url(layer["data"])
            self.assertTrue(raw.startswith(b"\x89PNG"))

    def test_validate_rejects_bad(self):
        self.assertTrue(painter.validate_project({"width": 0}))
        bad = painter.demo_project(64, 64)
        bad["layers"][0]["blend"] = "nope"
        self.assertTrue(painter.validate_project(bad))

    @unittest.skipUnless(shutil.which("ffmpeg"), "需要 ffmpeg")
    def test_flatten_blend_opacity(self):
        proj = painter.demo_project(256, 256)
        proj["layers"][1]["blend"] = "multiply"
        proj["layers"][2]["opacity"] = 0.6
        proj["layers"][3]["visible"] = False
        with tempfile.TemporaryDirectory() as tmp:
            out = painter.flatten_project(proj, str(Path(tmp) / "a.png"))
            self.assertEqual(png_size(out), (256, 256))
            self.assertGreater(Path(out).stat().st_size, 1000)

    @unittest.skipUnless(shutil.which("ffmpeg"), "需要 ffmpeg")
    def test_filters_and_resize(self):
        data = painter.demo_project(128, 128)["layers"][0]["data"]
        for name in painter.FILTERS:
            out = painter.apply_filter(data, name,
                                       {"brightness": 0.1, "degrees": 40})
            self.assertTrue(
                painter.decode_data_url(out).startswith(b"\x89PNG"), name)
        big = painter.resize_image(data, scale=2)
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "big.png"
            p.write_bytes(painter.decode_data_url(big))
            self.assertEqual(png_size(p), (256, 256))
        with self.assertRaises(ValueError):
            painter.apply_filter(data, "nope")

    def test_ai_honest_without_engine(self):
        with mock.patch.object(painter.engines, "detect_engines",
                               return_value={"comfyui": False,
                                             "sdwebui": False}):
            with self.assertRaises(RuntimeError) as ctx:
                painter.ai_generate("一只猫")
            self.assertIn("ComfyUI", str(ctx.exception))
        with self.assertRaises(ValueError):
            painter.ai_generate("")

    def test_ai_sd_path(self):
        fake = {"images": ["aGVsbG8="]}
        with mock.patch.object(painter.engines, "detect_engines",
                               return_value={"comfyui": False,
                                             "sdwebui": True}), \
             mock.patch.object(painter.engines, "_post_json",
                               return_value=fake) as post:
            image, engine = painter.ai_generate("a cat", style="anime")
        self.assertIn("Stable Diffusion", engine)
        payload = post.call_args[0][1]
        self.assertIn("anime style", payload["prompt"])

    def test_ui_painter_present_clean(self):
        html = render_html()
        for marker in ("view-painter", "pt-stage", "pt-layer-list",
                       "AI 生成到新图层", "涂抹蒙版", "data-pt-tool"):
            self.assertIn(marker, html)
        for banned in ("linear-gradient", "backdrop-filter", "box-shadow"):
            self.assertNotIn(banned, html)

    def test_painter_api(self):
        server = make_server(0)
        port = server.server_address[1]
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            def post(path, body):
                req = urllib.request.Request(
                    f"http://127.0.0.1:{port}{path}",
                    data=json.dumps(body).encode(),
                    headers={"Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=60) as r:
                    return json.loads(r.read().decode())

            demo = post("/api/painter/demo", {"width": 128, "height": 128})
            self.assertEqual(len(demo["project"]["layers"]), 4)
            flat = post("/api/painter/flatten",
                        {"project": demo["project"]})
            self.assertTrue(flat["image"].startswith("data:image/png"))
            filt = post("/api/painter/filter",
                        {"image": flat["image"], "filter": "sepia"})
            self.assertTrue(filt["image"].startswith("data:image/png"))
        finally:
            server.shutdown()


if __name__ == "__main__":
    unittest.main()
