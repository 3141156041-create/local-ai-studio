import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from local_ai_studio import ai_edit, editor


def make_clip(path, color="red", freq=440, dur=3, silent_mid=False):
    audio = f"sine=frequency={freq}:duration={dur}"
    args = ["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
            f"color={color}:size=320x180:rate=30:duration={dur}",
            "-f", "lavfi", "-i", audio]
    if silent_mid:
        args += ["-af", "volume=enable='between(t,1,2)':volume=0"]
    args += ["-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p",
             "-c:a", "aac", str(path)]
    subprocess.run(args, check=True)
    return str(path)


@unittest.skipUnless(shutil.which("ffmpeg"), "需要 ffmpeg")
class EditorTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        os.environ["HOME"] = self.tmp
        self.a = make_clip(Path(self.tmp) / "a.mp4", "red", 440)
        self.b = make_clip(Path(self.tmp) / "b.mp4", "blue", 660)

    def project(self):
        return {"name": "test", "width": 320, "height": 180, "fps": 30,
                "tracks": {
                    "main": [
                        {"id": "m1", "src": self.a, "in": 0, "out": 3,
                         "grade": "vivid"},
                        {"id": "m2", "src": self.b, "in": 0, "out": 3,
                         "grade": "mono", "speed": 1.5,
                         "transition": {"type": "wipeleft",
                                        "duration": 0.5}}],
                    "overlay": [{"id": "o1", "src": self.b, "start": 0.5,
                                 "in": 0, "out": 2, "scale": 0.3,
                                 "x": 0.68, "y": 0.05, "opacity": 0.8}],
                    "text": [{"id": "t1", "text": "专业剪辑", "start": 0,
                              "duration": 2, "size": 36, "color": "#ffffff",
                              "bg": "#000000", "x": 0.5, "y": 0.85}],
                    "music": [], "voice": []},
                "subtitles": {"path": ""},
                "master": {"loudnorm": True, "volume": 1},
                "export": {"crf": 28, "codec": "h264",
                           "preset": "ultrafast"}}

    def test_probe_and_validate(self):
        info = editor.probe(self.a)
        self.assertTrue(info["has_video"] and info["has_audio"])
        self.assertAlmostEqual(info["duration"], 3, delta=0.3)
        self.assertEqual(editor.validate(self.project()), [])
        bad = self.project()
        bad["tracks"]["main"][0]["transition"] = {"type": "nope"}
        self.assertTrue(editor.validate(bad))

    def test_render_multitrack_transition_grade_text(self):
        out = editor.render(self.project(),
                            str(Path(self.tmp) / "out.mp4"))
        info = editor.probe(out)
        self.assertEqual((info["width"], info["height"]), (320, 180))
        # 3 + 3/1.5 - 0.5 转场 = 4.5s
        self.assertAlmostEqual(info["duration"], 4.5, delta=0.4)
        self.assertTrue(info["has_audio"])

    def test_thumbnail_and_waveform(self):
        self.assertTrue(Path(editor.thumbnail(self.a)).exists())
        self.assertTrue(Path(editor.waveform(self.a)).exists())


@unittest.skipUnless(shutil.which("ffmpeg"), "需要 ffmpeg")
class AiEditTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        os.environ["HOME"] = self.tmp

    def test_auto_edit_removes_silence(self):
        src = make_clip(Path(self.tmp) / "talk.mp4", "green", 440,
                        dur=3, silent_mid=True)
        silences = ai_edit.detect_silences(src)
        self.assertTrue(silences, "应检测到中间静音段")
        project = {"name": "t", "width": 320, "height": 180, "fps": 30,
                   "tracks": {"main": [{"id": "m1", "src": src, "in": 0,
                                        "out": 3}],
                              "overlay": [], "text": [], "music": [],
                              "voice": []}}
        new, msg = ai_edit.auto_edit(project, scene_split=False)
        self.assertGreaterEqual(len(new["tracks"]["main"]), 2)
        self.assertIn("AI自动剪辑", msg)
        total = sum(editor.clip_duration(c)
                    for c in new["tracks"]["main"])
        self.assertLess(total, 2.6)

    def test_ai_subtitle_from_script(self):
        project = {"tracks": {"main": []}, "subtitles": {}}
        new, msg = ai_edit.ai_subtitle(project, "大家好。今天聊聊本地AI剪辑！")
        srt = Path(new["subtitles"]["path"])
        self.assertTrue(srt.exists() and "-->" in srt.read_text(
            encoding="utf-8"))
        self.assertIn("AI字幕", msg)

    def test_ai_comic_one_click_project(self):
        project, msg = ai_edit.ai_comic(
            {}, "少年守着废丹房。炉底传来魔尊的声音。他决定打开炉盖！")
        self.assertEqual((project["width"], project["height"]), (1080, 1920))
        self.assertGreaterEqual(len(project["tracks"]["main"]), 3)
        self.assertTrue(project["tracks"]["text"])
        self.assertTrue(Path(project["subtitles"]["path"]).exists())
        self.assertEqual(editor.validate(project), [])
        self.assertIn("AI漫剧", msg)

    def test_voice_honest_without_tts(self):
        if shutil.which("espeak-ng") or shutil.which("espeak") \
                or shutil.which("say") or os.name == "nt":
            self.skipTest("本机有 TTS")
        with self.assertRaises(RuntimeError):
            ai_edit.synthesize_voice("你好")


if __name__ == "__main__":
    unittest.main()
