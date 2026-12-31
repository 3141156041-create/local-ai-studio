@echo off
cd /d %~dp0
set PYTHONPATH=%~dp0src
where python >nul 2>nul || (echo [需要 Python] 请到 https://www.python.org/downloads/ 安装并勾选 Add to PATH，或下载 Releases 里的 exe 双击使用。 & pause & exit /b 1)
if "%~1"=="" (python pack_entry.py) else (python -m local_ai_studio %*)
pause
