"""打包入口：双击（无参数）打开简约窗口；带参数走命令行；不闪退。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))


def _attach_console():
    if not sys.platform.startswith("win"):
        return
    try:
        sys.stdout.write("")
        return
    except Exception:
        pass
    try:
        import ctypes
        ctypes.windll.kernel32.AllocConsole()
        sys.stdout = open("CONOUT$", "w", encoding="utf-8", errors="replace")
        sys.stderr = open("CONOUT$", "w", encoding="utf-8", errors="replace")
        sys.stdin = open("CONIN$", "r", encoding="utf-8", errors="replace")
    except Exception:
        pass


def main():
    args = sys.argv[1:]
    if args == ["--self-test"]:
        from local_ai_studio.webui import self_test
        return self_test()
    if not args or args == ["--gui"]:
        for name in ("stdout", "stderr", "stdin"):
            if getattr(sys, name) is None:
                setattr(sys, name, open(os.devnull,
                                        "w" if name != "stdin" else "r"))
        try:
            from local_ai_studio.webui import main as web_main
            return web_main()
        except Exception:
            import traceback
            try:
                log = os.path.join(os.path.dirname(
                    os.path.abspath(sys.argv[0])), "local-ai-studio.log")
                with open(log, "a", encoding="utf-8") as f:
                    f.write(traceback.format_exc())
            except Exception:
                pass
            raise
    _attach_console()
    from local_ai_studio.cli import main as cli_main
    return cli_main(args)


if __name__ == "__main__":
    raise SystemExit(main())
