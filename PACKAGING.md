# 打包说明

- 普通用户：Releases 下载 exe/安装包，双击打开简约窗口，无需 Python
- 源码一键启动：`start-windows.bat` / `start-mac.command` / `./start-linux.sh`
- 维护者发布：打 `v*` 标签，GitHub Actions 三系统 PyInstaller 单文件打包
  （Windows `--windowed` 无黑框 + `assets/icon.ico` 图标），发布前自动
  跑 `--self-test` 冒烟，失败不发布；产物自动进 Releases
- 本地手动打包：`pyinstaller --onefile --windowed --name local-ai-studio --paths src pack_entry.py`

## 代码保护（混淆 / 加密打包 / 签名校验）

发布包（Releases 的 exe 等）不含源码：CI 打包前运行
`python tools/protect_build.py build`，把业务代码去注释/文档字符串、
字节码优化编译、抹除源码路径与行号后逐模块加密（随机 nonce、
encrypt-then-MAC），生成带 HMAC 签名的 `payload.bin` + `manifest.json`，
PyInstaller 以 `--exclude-module` 排除源码包、只把加密载荷打进发布包。
启动时 `protected_loader.py` 先校验签名与每模块哈希，通过才在内存中
解密加载；载荷被篡改会拒绝启动并写日志。本地验证：
`python tools/protect_build.py build && python tools/protect_build.py verify`。

边界（说实话）：这是提高逆向门槛的保护，不是 DRM——密钥随程序分发，
有决心的逆向者仍可提取；源码仓库本身公开（MIT），保护对象是发布包
不被直接解包抄走、以及防篡改冒充。更强一层是操作系统代码签名
（Windows Authenticode / macOS 公证），需要购买开发者证书后在 CI
配置签名密钥启用；未配置前发布包附 `.sha256` 校验文件供核对真伪。
