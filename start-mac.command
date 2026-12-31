#!/bin/bash
cd "$(dirname "$0")"
export PYTHONPATH="$PWD/src"
if ! command -v python3 >/dev/null 2>&1; then
  echo "[需要 Python] 请先安装 Python 3.10+，或下载 Releases 里的安装包双击使用。"
  read -p "按回车关闭..."; exit 1
fi
if [ $# -eq 0 ]; then python3 pack_entry.py; else python3 -m local_ai_studio "$@"; fi
read -p "按回车关闭..."
