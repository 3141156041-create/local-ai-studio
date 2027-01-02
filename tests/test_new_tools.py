# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-aa82846e-f005999f
"""v0.6.0 新工具测试：办公/生活/创作学习/科研/前沿助手 + 分组入口。

62 项能力合并为 46 个可见入口：写作 5→1、学习 4→1、科技 10→1。
"""
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from local_ai_studio import frontier, life, office, play, research
from local_ai_studio.catalog import GROUPS, TOOL_BY_ID, TOOLS
from local_ai_studio.i18n import LANGS, UI
from local_ai_studio.webui import render_html, run_tool

NEW_IDS = ["invoice_helper", "contract_review", "meeting_assistant",
           "resume_opt", "customer_service", "topic_ideas",
           "reading_notes", "bookkeeping", "novel_continue",
           "murder_mystery", "debate_practice", "mistake_book",
           "vocab_cards", "patent_search", "paper_assistant",
           "experiment_design", "model3d", "robot_code",
           "chip_design", "quantum", "bci", "autonomous_driving",
           "new_materials"]


class CatalogTest(unittest.TestCase):
    def test_counts_and_groups(self):
        capabilities = [t for t in TOOLS if not t["members"]]
        visible = [t for t in TOOLS if not t["hidden"]]
        self.assertEqual(len(capabilities), 62)
        self.assertEqual(len(visible), 46)
        self.assertEqual({k: len(v) for k, v in GROUPS.items()},
                         {"writing_group": 5, "learning_group": 4,
                          "tech_group": 10})
        for gid, members in GROUPS.items():
            self.assertEqual(TOOL_BY_ID[gid]["members"], members)
            for m in members:
                self.assertTrue(TOOL_BY_ID[m]["hidden"])
                self.assertEqual(TOOL_BY_ID[m]["group"], gid)

    def test_new_tools_registered_i18n(self):
        for tid in NEW_IDS + list(GROUPS):
            self.assertIn(tid, TOOL_BY_ID)
            self.assertEqual(TOOL_BY_ID[tid]["engine"], "builtin")
            for lang in LANGS:
                self.assertTrue(UI[lang][tid], (lang, tid))
                self.assertTrue(UI[lang][tid + "_hint"], (lang, tid))

    def test_group_run_guides_to_subtool(self):
        with self.assertRaises(ValueError):
            run_tool("tech_group", "芯片")
        html = render_html()
        self.assertIn("subchips", html)
        self.assertIn("invoice_helper", html)


class OfficeTest(unittest.TestCase):
    def test_invoice_parse_validate_duplicate(self):
        text = ("发票代码：123456789012\n发票号码：87654321\n"
                "开票日期：2027年1月1日\n销售方：美味餐厅\n"
                "购买方：离雨\n餐饮服务 2 × 50.00 = 100.00\n"
                "不含税金额：94.34\n税额：5.66\n税率：6%\n"
                "价税合计：100.00\n---\n"
                "发票号码：87654321\n开票日期：2027-01-01\n"
                "销售方：美味餐厅\n价税合计：100.00")
        r = office.parse_invoices(text)
        self.assertEqual(len(r["invoices"]), 2)
        self.assertEqual(r["total"], 200.0)
        self.assertEqual(r["invoices"][0]["category"], "餐饮")
        self.assertEqual(r["duplicates"], ["87654321"])
        self.assertIn("发票台账", office.format_invoices(r))
        self.assertIn("87654321", office.invoices_csv(r))

    def test_invoice_amount_mismatch(self):
        r = office.parse_invoices(
            "发票号码：11112222\n开票日期：2027-01-01\n销售方：某公司\n"
            "不含税金额：100.00\n税额：6.00\n价税合计：999.00")
        self.assertTrue(any("对不上" in i
                            for i in r["invoices"][0]["issues"]))

    def test_contract_risks(self):
        text = ("甲方：某公司\n乙方：离雨\n服务内容：软件开发，"
                "金额人民币50000元，期限一年。合同到期自动续约。"
                "甲方有权单方面变更条款。乙方违约金为合同金额的50%。"
                "乙方承担全部损失。保密期限为永久。"
                "验收后90天付款。争议提交北京仲裁委员会。")
        r = office.review_contract(text)
        names = {x["name"] for x in r["risks"]}
        self.assertTrue({"自动续约", "单方变更", "高额违约金",
                         "无限责任"} <= names)
        self.assertLess(r["score"], 55)
        self.assertIn("合同审查", office.format_contract(r))

    def test_meeting_minutes(self):
        text = ("张三：我们决定下周上线新版。\n"
                "李四：我负责整理发布清单，周五前完成。\n"
                "王五：担心测试来不及，风险比较大。\n"
                "张三：预算够吗？")
        r = office.meeting_minutes(text)
        self.assertTrue(r["decisions"])
        self.assertTrue(r["actions"])
        self.assertTrue(r["risks"])
        self.assertIn("会议纪要", office.format_meeting(r))

    def test_resume(self):
        text = ("离雨 13800000000 a@b.com\n工作经历：某公司工程师\n"
                "负责相关工作\n参与各种项目\n"
                "项目经历：主导系统重构，性能提升40%\n"
                "教育背景：本科毕业\n技能：Python 熟练\n"
                "---岗位---\n要求 Python 数据分析 机器学习 沟通能力")
        r = office.optimize_resume(text)
        self.assertTrue(r["weak"])
        self.assertIn("Python", r["matched"])
        self.assertIn("简历优化", office.format_resume(r))

    def test_read_document_txt_and_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "a.txt"
            p.write_text("你好", encoding="utf-8")
            self.assertEqual(office.read_document(str(p)), "你好")
            with self.assertRaises(ValueError):
                office.read_document(str(Path(tmp) / "nope.png"))


class LifeTest(unittest.TestCase):
    def test_service(self):
        r = life.service_scripts("客户说快递还没到，很生气要投诉，"
                                 "我回复不知道没办法")
        self.assertIn(r["scene"], ("发货延迟", "投诉情绪"))
        self.assertIn("不知道", r["forbidden"])
        self.assertIn("客服话术", life.format_service(r))

    def test_topics(self):
        r = life.topic_ideas("本地AI工具，面向普通上班族，短视频")
        self.assertEqual(len(r["ideas"]), 12)
        self.assertEqual(len(r["calendar"]), 7)

    def test_reading(self):
        text = ("专注力是稀缺资源。深度工作需要长时间专注，"
                "专注力决定产出质量。碎片信息会破坏专注力，"
                "恢复专注需要二十分钟。保护专注力就是保护时间，"
                "时间管理本质是专注力管理。") * 2
        r = life.reading_notes(text)
        self.assertTrue(r["summary"])
        self.assertTrue(r["cards"])

    def test_ledger(self):
        r = life.parse_ledger("昨天午饭35\n打车28\n工资8000\n午饭35",
                              today=date(2027, 1, 2))
        self.assertEqual(r["income"], 8000)
        self.assertEqual(r["expense"], 98)
        self.assertEqual(r["entries"][0]["date"], "2027-01-01")
        self.assertIn("记账", life.format_ledger(r))


class PlayTest(unittest.TestCase):
    def test_novel(self):
        text = ("陆野站在城墙上。陆野说：风来了。苏晚晴看着远方。"
                "苏晚晴问：你怕吗？陆野笑了笑没有回答，"
                "只是握紧了手里的刀。") * 2 + "\n---方向---\n沙暴来袭"
        r = play.novel_continue(text)
        self.assertTrue(r["beats"])
        self.assertIn("沙暴", " ".join(r["beats"]))

    def test_mystery_debate(self):
        r = play.murder_mystery("民国宅邸，6人")
        self.assertEqual(len(r["roles"]), 6)
        self.assertIn("主持人", play.format_mystery(r))
        d = play.debate_practice(
            "AI应该取代客服\n---我的论点---\n因为数据显示效率提升，"
            "例如某公司成本降了30%，所以应该推广，"
            "对方担心失业，但新岗位会产生。")
        self.assertGreaterEqual(d["score"], 80)

    def test_mistakes_vocab(self):
        r = play.mistake_book(
            "题目：解方程 x+2=5\n我的答案：x=2\n正确答案：x=3\n"
            "知识点：方程\n错因：粗心\n\n"
            "题目：一般过去时\n我的答案：go\n正确答案：went\n"
            "知识点：时态", today=date(2027, 1, 1))
        self.assertEqual(len(r["items"]), 2)
        self.assertIn("\t", play.mistakes_tsv(r))
        v = play.vocab_cards("abandon 放弃\napple\n"
                             "serendipity /ˌserənˈdɪpəti/ 意外之喜",
                             today=date(2027, 1, 1))
        self.assertEqual(v["missing_meaning"], ["apple"])
        self.assertIn("背单词", play.format_vocab(v))


class ResearchTest(unittest.TestCase):
    def test_patent_paper_experiment(self):
        r = research.patent_search("一种带自清洁功能的太阳能路灯，"
                                   "解决积灰导致发电效率下降的软件系统")
        self.assertTrue(r["queries"])
        self.assertIn("专利检索助手", research.format_patent(r))
        p = research.paper_assistant(
            "摘要：" + "本文提出一种方法，效果提升20%。" * 15 +
            "\n关键词：方法\n引言\n方法\n实验\n结论\n参考文献\n[1] 张三")
        self.assertTrue(p["present"])
        e = research.experiment_design("比较两种肥料对小麦产量的影响，"
                                       "温度也想看看")
        self.assertGreaterEqual(len(e["runs"]), 4)
        self.assertGreater(e["n_per_group"], 0)

    def test_model3d_robot(self):
        m = research.model3d("长80宽50高30的盒子，顶部圆柱凸起，"
                             "中间打孔")
        self.assertIn("cube", m["scad"])
        self.assertIn("difference", m["scad"])
        r = research.robot_code("Arduino小车，超声波避障，"
                                "两个直流电机")
        self.assertEqual(r["platform"], "Arduino")
        self.assertIn("distanceCm", r["code"])


class FrontierTest(unittest.TestCase):
    def test_all_assistants_honest(self):
        c = frontier.chip_design("8位加法器，带进位，时钟100MHz")
        self.assertIn("module top", c["verilog"])
        self.assertIn("不冒充流片", frontier.format_chip(c))
        q = frontier.quantum("2量子比特贝尔态")
        self.assertIn("qc.cx", q["code"])
        b = frontier.bci("EEG专注度，8通道")
        self.assertEqual(b["channels"], 8)
        d = frontier.autonomous_driving(
            "园区低速无人车，激光雷达+摄像头，时速20公里")
        self.assertEqual(d["speed"], 20)
        m = frontier.new_materials("轻质高强合金，含铝镁，耐腐蚀")
        self.assertIn("Al", m["elements"])
        for text in (frontier.format_quantum(q), frontier.format_bci(b),
                     frontier.format_driving(d),
                     frontier.format_materials(m)):
            self.assertIn("助手", text)


class RunToolTest(unittest.TestCase):
    def test_run_new_tools(self):
        out = run_tool("bookkeeping", "午饭35\n工资8000")
        self.assertIn("记账", out["result"])
        out = run_tool("chip_design", "8位计数器")
        self.assertIn("芯片设计助手", out["result"])
        out = run_tool("topic_ideas", "本地AI工具，短视频")
        self.assertIn("选题助手", out["result"])


if __name__ == "__main__":
    unittest.main()


class PwaTest(unittest.TestCase):
    def test_manifest_and_sw(self):
        from local_ai_studio import pwa
        import json as _json
        manifest = _json.loads(pwa.manifest_json())
        self.assertEqual(manifest["display"], "standalone")
        self.assertEqual(manifest["short_name"], "AI工具箱")
        self.assertTrue(manifest["icons"])
        self.assertIn("/api/", pwa.SERVICE_WORKER)
        self.assertTrue(pwa.lan_ip())

    def test_pwa_routes(self):
        import json as _json
        import threading
        import urllib.request
        from local_ai_studio.webui import make_server
        server = make_server(0)
        port = server.server_address[1]
        threading.Thread(target=server.serve_forever,
                         daemon=True).start()
        try:
            with urllib.request.urlopen(
                    f"http://127.0.0.1:{port}/manifest.webmanifest",
                    timeout=5) as r:
                self.assertEqual(_json.loads(r.read())["display"],
                                 "standalone")
            with urllib.request.urlopen(
                    f"http://127.0.0.1:{port}/sw.js", timeout=5) as r:
                self.assertIn("las-v060", r.read().decode())
            with urllib.request.urlopen(
                    f"http://127.0.0.1:{port}/", timeout=5) as r:
                html = r.read().decode()
            self.assertIn("manifest.webmanifest", html)
            self.assertIn("添加到主屏幕", html)
            # 手机 App 版：启动屏/底部导航/聊天式首页/创作页
            for marker in ('id="splash"', 'id="tabbar"', 'id="view-mhome"',
                           'id="view-mcreate"', 'id="m-ask"', "mGo(",
                           "safe-area-inset-bottom"):
                self.assertIn(marker, html)
        finally:
            server.shutdown()
