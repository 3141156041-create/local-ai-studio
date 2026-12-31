# 打包说明

- 普通用户：Releases 下载 exe/安装包，双击打开简约窗口，无需 Python
- 源码一键启动：`start-windows.bat` / `start-mac.command` / `./start-linux.sh`
- 维护者发布：打 `v*` 标签，GitHub Actions 三系统 PyInstaller 单文件打包
  （Windows `--windowed` 无黑框 + `assets/icon.ico` 图标），发布前自动
  跑 `--self-test` 冒烟，失败不发布；产物自动进 Releases
- 本地手动打包：`pyinstaller --onefile --windowed --name local-ai-studio --paths src pack_entry.py`
