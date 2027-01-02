# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-aa82846e-f005999f
"""命令行：detect / tools / recommend / ask / check / label / fit / srt /
remember / serve，以及办公/学习/科技助手子命令（invoice/contract/
meeting/resume/service/topic/reading/ledger/novel/mystery/debate/
mistakes/vocab/patent/paper/experiment/model3d/robot/chip/quantum/
bci/driving/materials）。"""
import argparse
import json
from pathlib import Path
import sys

from . import __version__, engines
from .catalog import TOOLS, best_model, recommend_models
from .evolve import Evolve
from .hardware import detect
from .i18n import LANGS, normalize_lang, ui


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="local-ai-studio",
        description="本地AI工具箱：剪辑/绘画/生成视频/AI漫剧/记忆进化，"
                    "适配本地大模型")
    parser.add_argument("--version", action="version",
                        version=f"local-ai-studio {__version__}")
    parser.add_argument("--lang", default="zh-CN", choices=LANGS)
    sub = parser.add_subparsers(dest="cmd")
    sub.add_parser("detect")
    sub.add_parser("tools")
    p = sub.add_parser("recommend")
    p.add_argument("--task", default="chat")
    p = sub.add_parser("ask")
    p.add_argument("text", nargs="+")
    p.add_argument("--tool", default="chat")
    p = sub.add_parser("check")
    p.add_argument("text", nargs="+")
    p = sub.add_parser("label")
    p.add_argument("text", nargs="*", default=[])
    p.add_argument("--file", default="")
    p = sub.add_parser("fit")
    p.add_argument("text", nargs="+")
    p = sub.add_parser("srt")
    p.add_argument("text", nargs="+")
    for _cmd in ("invoice", "contract", "meeting", "resume", "service",
                 "topic", "reading", "ledger", "novel", "mystery",
                 "debate", "mistakes", "vocab", "patent", "paper",
                 "experiment", "model3d", "robot", "chip", "quantum",
                 "bci", "driving", "materials"):
        p = sub.add_parser(_cmd)
        p.add_argument("text", nargs="*", default=[])
        p.add_argument("--file", default="")
    p = sub.add_parser("remember")
    p.add_argument("text", nargs="+")
    p = sub.add_parser("knowledge")
    p.add_argument("title")
    p.add_argument("text", nargs="+")
    sub.add_parser("evolve")
    p = sub.add_parser("edit")
    p.add_argument("action", choices=["demo", "render", "probe", "auto"])
    p.add_argument("target", nargs="?", default="")
    p.add_argument("--out", default="")
    p = sub.add_parser("paint")
    p.add_argument("action", choices=["demo", "filters", "ai"])
    p.add_argument("text", nargs="*", default=[])
    p.add_argument("--out", default="")
    p.add_argument("--style", default="none")
    p = sub.add_parser("serve")
    p.add_argument("--port", type=int, default=8766)
    p.add_argument("--host", default="0.0.0.0",
                   help="局域网监听（手机连家里电脑）；"
                        "只在本机用填 127.0.0.1")
    args = parser.parse_args(argv)
    lang = normalize_lang(args.lang)
    t = ui(lang)

    if not args.cmd:
        from .webui import main as web_main
        return web_main()

    if args.cmd == "detect":
        hw = detect()
        eng = engines.detect_engines()
        print(f"{hw.model} | {hw.cpu} | {hw.cpu_cores}核 | "
              f"RAM {hw.ram_gb}GB | {hw.gpu} {hw.effective_vram}GB | "
              f"磁盘可用 {hw.disk_free_gb}GB")
        print("引擎:", json.dumps({k: v for k, v in eng.items()},
                                   ensure_ascii=False))
        rec = best_model(hw, "chat", eng["ollama_models"])
        if rec:
            print(f"{t['recommended']}: {rec['tag']}（{rec['note']}）")
        return 0

    if args.cmd == "tools":
        hw = detect()
        eng = engines.detect_engines()
        for tool in TOOLS:
            if tool.get("hidden"):
                continue
            st, note = engines.tool_status(tool, hw, eng)
            name = tool["name_zh"] if lang == "zh-CN" else tool["name_en"]
            print(f"[{t.get(st, st)}] {name} — {tool['desc']}"
                  + (f"（{note}）" if note else ""))
        return 0

    if args.cmd == "recommend":
        hw = detect()
        for m in recommend_models(hw, args.task):
            print(f"{m['tag']}: {m['tier']} 显存≥{m['need_vram']}GB "
                  f"内存≥{m['need_ram']}GB {m['note']}")
        return 0

    if args.cmd == "ask":
        from .webui import run_tool
        result = run_tool(args.tool, " ".join(args.text), lang=lang)
        print(result["result"])
        return 0

    if args.cmd in ("check", "label", "fit"):
        from . import trust
        if args.cmd == "check":
            print(trust.format_check(
                trust.check_answer(" ".join(args.text)), lang))
        elif args.cmd == "label":
            result = trust.make_label("\n".join(args.text), args.file,
                                      engines.output_dir())
            print(trust.format_label(result, lang))
        else:
            print(trust.format_fit(
                trust.fit_check(" ".join(args.text), detect()), lang))
        return 0

    _CLI_TOOLS = {
        "invoice": "invoice_helper", "contract": "contract_review",
        "meeting": "meeting_assistant", "resume": "resume_opt",
        "service": "customer_service", "topic": "topic_ideas",
        "reading": "reading_notes", "ledger": "bookkeeping",
        "novel": "novel_continue", "mystery": "murder_mystery",
        "debate": "debate_practice", "mistakes": "mistake_book",
        "vocab": "vocab_cards", "patent": "patent_search",
        "paper": "paper_assistant", "experiment": "experiment_design",
        "model3d": "model3d", "robot": "robot_code",
        "chip": "chip_design", "quantum": "quantum", "bci": "bci",
        "driving": "autonomous_driving", "materials": "new_materials",
    }
    if args.cmd in _CLI_TOOLS:
        from .webui import run_tool
        joiner = "\n" if args.cmd in ("ledger", "vocab", "mistakes",
                                       "invoice") else " "
        result = run_tool(_CLI_TOOLS[args.cmd], joiner.join(args.text),
                          args.file, lang=lang)
        print(result["result"])
        return 0

    if args.cmd == "srt":
        print(engines.srt_from_script(" ".join(args.text)))
        return 0

    ev = Evolve()
    if args.cmd == "remember":
        ev.remember(" ".join(args.text))
        print(t["learned"], ev.level())
        return 0
    if args.cmd == "knowledge":
        n = ev.add_knowledge(args.title, " ".join(args.text))
        print(f"已入库 {n} 段", ev.level())
        return 0
    if args.cmd == "evolve":
        print(json.dumps(ev.level(), ensure_ascii=False))
        return 0
    if args.cmd == "edit":
        from . import ai_edit, editor
        if args.action == "demo":
            project = editor.demo_project()
            print(json.dumps(project, ensure_ascii=False, indent=1))
            return 0
        if args.action == "probe":
            print(json.dumps(editor.probe(args.target),
                             ensure_ascii=False))
            return 0
        project = json.loads(Path(args.target).read_text(encoding="utf-8")) \
            if args.target.endswith(".json") else editor.demo_project()
        if args.action == "auto":
            project, msg = ai_edit.auto_edit(project)
            print(msg)
        out = editor.render(project, args.out or None,
                            on_progress=lambda x: print(f"\r{x:.0%}",
                                                        end=""))
        print("\n完成:", out)
        return 0
    if args.cmd == "paint":
        from . import painter
        if args.action == "filters":
            print("笔刷:", " ".join(painter.BRUSHES))
            print("混合:", " ".join(painter.BLEND_MODES))
            print("滤镜:", " ".join(painter.FILTERS))
            print("风格:", " ".join(painter.STYLES))
            return 0
        if args.action == "demo":
            out = painter.flatten_project(painter.demo_project(),
                                          args.out or None)
            print("完成:", out)
            return 0
        image, engine = painter.ai_generate(" ".join(args.text),
                                            style=args.style)
        out = args.out or str(engines.output_dir() / "ai-painting.png")
        Path(out).write_bytes(painter.decode_data_url(image))
        print(f"完成（{engine}）:", out)
        return 0
    if args.cmd == "serve":
        from . import pwa
        from .webui import make_server
        server = make_server(args.port, args.host)
        print(f"本机打开：http://127.0.0.1:{args.port}/")
        if args.host == "0.0.0.0":
            print(f"手机同 WiFi 打开：http://{pwa.lan_ip()}:"
                  f"{args.port}/ 然后浏览器菜单「添加到主屏幕」")
            print("注意：局域网服务无登录验证，只在可信家庭网络开启")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
