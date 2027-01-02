# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-aa82846e-f005999f
"""手机 App 版（PWA）：可添加到主屏幕，连家里电脑使用。

家里电脑运行 `local-ai-studio serve`（局域网），手机连同一 WiFi
打开电脑地址，浏览器菜单「添加到主屏幕」即成 App 图标；
工具实际在家里电脑运行，手机只是遥控屏。无账号、无云端。
注意：局域网服务无登录验证，只在可信家庭网络开启。
"""
import json
import socket
import sys
from pathlib import Path

MANIFEST = {
    "id": "/",
    "name": "本地AI工具箱",
    "short_name": "AI工具箱",
    "description": "连家里电脑的本地AI工具箱：62项能力，46个入口",
    "lang": "zh-CN",
    "start_url": "/",
    "scope": "/",
    "display": "standalone",
    "orientation": "portrait",
    "background_color": "#ffffff",
    "theme_color": "#ffffff",
    "categories": ["productivity", "utilities"],
    "icons": [
        {"src": "/icon-512.png", "sizes": "512x512",
         "type": "image/png", "purpose": "any maskable"},
        {"src": "/icon-192.png", "sizes": "192x192",
         "type": "image/png", "purpose": "any"},
    ],
    "shortcuts": [
        {"name": "AI聊天", "url": "/?tool=chat",
         "icons": [{"src": "/icon-192.png", "sizes": "192x192"}]},
        {"name": "专业剪辑", "url": "/#editor",
         "icons": [{"src": "/icon-192.png", "sizes": "192x192"}]},
        {"name": "专业绘画", "url": "/#painter",
         "icons": [{"src": "/icon-192.png", "sizes": "192x192"}]},
    ],
}

SERVICE_WORKER = """// Local AI Studio PWA · 离线缓存应用外壳，接口永远走网络
const CACHE = 'las-v060-mobile2';
const SHELL = ['/', '/manifest.webmanifest', '/icon-512.png'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL))
    .then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(
    keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET' || url.pathname.startsWith('/api/')) {
    return;  // 工具运行与状态永远连家里电脑，不缓存
  }
  e.respondWith(
    fetch(e.request).then(resp => {
      const copy = resp.clone();
      caches.open(CACHE).then(c => c.put(e.request, copy));
      return resp;
    }).catch(() => caches.match(e.request)
      .then(hit => hit || caches.match('/'))));
});
"""


def manifest_json():
    return json.dumps(MANIFEST, ensure_ascii=False)


def lan_ip():
    """家里电脑的局域网 IP（手机同 WiFi 访问用）。"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            sock.connect(("8.8.8.8", 80))
            return sock.getsockname()[0]
        finally:
            sock.close()
    except Exception:
        try:
            return socket.gethostbyname(socket.gethostname())
        except Exception:
            return "127.0.0.1"


def icon_png():
    """PWA 图标：优先仓库 assets/icon.png（512×512）。"""
    here = Path(__file__).resolve()
    bundle = getattr(sys, "_MEIPASS", None)  # 打包后资源在 _MEIPASS/assets
    cands = []
    if bundle:
        cands.append(Path(bundle) / "assets" / "icon.png")
    # 加密载荷里 __file__ 是 <protected>/...，parents 可能不够深
    if len(here.parents) > 2:
        cands.append(here.parents[2] / "assets" / "icon.png")
    cands += [here.parent / "assets" / "icon.png",
              Path.cwd() / "assets" / "icon.png"]
    for cand in cands:
        if cand.is_file():
            return cand.read_bytes()
    return None
