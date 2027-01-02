# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-aa82846e-f005999f
"""简约窗口页面：白底、浅灰侧边栏、细分隔线、胶囊按钮，深色自动适配。
无渐变、无毛玻璃、无发光——与软件商店同一视觉语言。"""
from .i18n import UI

HTML = r"""<!DOCTYPE html>
<html lang="__DEFAULT_LANG__"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#ffffff">
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#1c1c1e">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="AI工具箱">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<title>本地AI工具箱</title>
<link rel="icon" href="data:image/svg+xml,__ICON_URI__">
<style>
:root{--bg:#fff;--side:#f5f5f7;--card:#fff;--text:#1d1d1f;--muted:#6e6e73;--line:#e5e5e7;
--accent:#0071e3;--pill:#e8e8ed;--ok:#248a3d;--warn:#b25e09;--bad:#d70015;--radius:14px}
@media(prefers-color-scheme:dark){:root{--bg:#1c1c1e;--side:#242426;--card:#2c2c2e;--text:#f5f5f7;
--muted:#aeaeb2;--line:#3a3a3c;--pill:#3a3a3c}}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:system-ui,"Segoe UI","Microsoft YaHei",sans-serif;
background:var(--bg);color:var(--text);display:flex;min-height:100vh;
-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}
::selection{background:#b9d9f8}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
button,input,textarea,select{font:inherit}
aside{width:216px;flex:none;background:var(--side);border-right:1px solid var(--line);
padding:16px 12px;display:flex;flex-direction:column;gap:2px;position:sticky;top:0;height:100vh;overflow-y:auto}
.logo{display:flex;gap:10px;align-items:center;padding:2px 8px 14px}
.logo img{width:38px;height:38px;border-radius:9px}.logo b{font-size:15px;letter-spacing:.01em}
.logo small{display:block;color:var(--muted);font-weight:400;font-size:11px;margin-top:1px}
nav button{display:flex;align-items:center;gap:8px;width:100%;text-align:left;background:none;border:0;color:var(--text);
padding:7px 10px;border-radius:8px;font-size:14px;cursor:pointer;transition:background .12s ease}
nav button:hover{background:var(--pill)}
nav button.on{background:var(--pill);font-weight:600}
.nav-sep{height:1px;background:var(--line);margin:8px 10px}
.sidefoot{margin-top:auto;font-size:12px;color:var(--muted);line-height:1.7;padding:10px 8px 0}
select{width:100%;padding:6px;border-radius:8px;border:1px solid var(--line);
background:var(--bg);color:var(--text);margin:8px 0}
main{flex:1;min-width:0;padding:28px 34px 48px;max-width:1120px;margin:0 auto;width:100%}
h1{font-size:27px;margin:0 0 4px;letter-spacing:-.01em}.sub{color:var(--muted);margin:0 0 16px;font-size:14px}
.search-wrap{position:relative;margin-bottom:12px}
.search{width:100%;padding:11px 64px 11px 14px;border:1px solid transparent;border-radius:11px;
background:var(--side);color:var(--text);font-size:14px;transition:border-color .12s ease,background .12s ease}
.search:focus{outline:none;border-color:var(--accent);background:var(--bg)}
.search-kbd{position:absolute;right:12px;top:50%;transform:translateY(-50%);color:var(--muted);
font-size:11px;border:1px solid var(--line);border-radius:5px;padding:1px 6px;pointer-events:none}
.chips{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:18px}
.chip{border:1px solid var(--line);background:var(--bg);color:var(--muted);border-radius:999px;
padding:5px 14px;font-size:13px;cursor:pointer;transition:all .12s ease}
.chip:hover{color:var(--text);border-color:var(--muted)}
.chip.on{background:var(--text);color:var(--bg);border-color:var(--text);font-weight:600}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(248px,1fr));gap:12px}
.card{border:1px solid var(--line);background:var(--card);border-radius:var(--radius);padding:16px;display:flex;
flex-direction:column;gap:6px;cursor:pointer;transition:border-color .12s ease,transform .12s ease}
.card:hover{border-color:#c7c7cc;transform:translateY(-1px)}
.card:active{transform:translateY(0)}
.card h3{margin:0;font-size:15.5px}.card p{margin:0;color:var(--muted);font-size:13px;flex:1;line-height:1.55;
display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.row{display:flex;justify-content:space-between;align-items:center;gap:8px}
.pill{display:inline-flex;align-items:center;gap:5px;font-size:11px;padding:3px 9px;border-radius:999px;background:var(--pill);color:var(--muted)}
.pill::before{content:"";width:6px;height:6px;border-radius:50%;background:currentColor}
.pill.ready{color:var(--ok)}.pill.need_model,.pill.need_engine{color:var(--warn)}
.pill.too_heavy{color:var(--bad)}
.btn{background:var(--pill);border:0;color:var(--accent);font-weight:600;
padding:6px 16px;border-radius:999px;cursor:pointer;font-size:13px;transition:filter .12s ease,transform .12s ease}
.btn:hover{filter:brightness(.96)}.btn:active{transform:scale(.97)}
.btn.primary{background:var(--accent);color:#fff;padding:8px 22px}
.btn:disabled{opacity:.55;cursor:wait;transform:none}
textarea,input[type=text]{width:100%;padding:11px 13px;border:1px solid var(--line);
border-radius:11px;background:var(--bg);color:var(--text);font-size:14px;margin:8px 0;line-height:1.6}
textarea:focus,input[type=text]:focus{outline:none;border-color:var(--accent)}
textarea{min-height:130px;resize:vertical}
pre{white-space:pre-wrap;word-break:break-word;background:var(--side);border-radius:12px;padding:16px;
font-family:inherit;font-size:14px;line-height:1.7;min-height:60px;margin:0}
.hidden{display:none!important}.note{color:var(--muted);font-size:13px;line-height:1.7}
.stat{display:inline-block;border:1px solid var(--line);border-radius:12px;
padding:12px 18px;margin:0 10px 10px 0}.stat b{font-size:22px;display:block}
.empty{grid-column:1/-1;text-align:center;color:var(--muted);padding:44px 0;font-size:14px}
.skel{border:1px solid var(--line);border-radius:var(--radius);padding:16px;min-height:118px}
.skel i{display:block;height:13px;border-radius:6px;background:var(--pill);margin-bottom:10px;animation:pulse 1.1s ease-in-out infinite alternate}
.skel i:nth-child(1){width:46%}.skel i:nth-child(2){width:82%}.skel i:nth-child(3){width:34%}
@keyframes pulse{from{opacity:.45}to{opacity:1}}
.tool-actions{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:6px 0 18px}
.tool-actions .hint{margin-left:auto;color:var(--muted);font-size:12px}
#toast{position:fixed;left:50%;bottom:26px;transform:translate(-50%,16px);background:var(--text);color:var(--bg);
padding:9px 20px;border-radius:999px;font-size:13.5px;opacity:0;pointer-events:none;transition:all .22s ease;z-index:99}
#toast.show{opacity:1;transform:translate(-50%,0)}
@media(max-width:820px){body{flex-direction:column}
 aside{width:auto;height:auto;position:static;border-right:0;border-bottom:1px solid var(--line);padding:12px}
 nav{display:flex;flex-wrap:wrap;gap:4px}nav button{width:auto}.nav-sep{display:none}
 .sidefoot{margin-top:6px}main{padding:20px 16px 40px}.grid{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}html{scroll-behavior:auto}}
main.wide{max-width:none;padding:14px 18px}
.ed{background:#1c1c1e;color:#f5f5f7;border-radius:16px;padding:14px}
.ed .btn{background:#3a3a3c;color:#f5f5f7}.ed .btn.primary{background:var(--accent);color:#fff}
.ed input[type=text],.ed textarea,.ed select{background:#2c2c2e;border:1px solid #48484a;
color:#f5f5f7;border-radius:8px;padding:7px 9px;font-size:13px;width:100%}
.ed label{font-size:12px;color:#aeaeb2;display:block;margin:8px 0 3px}
.ed-toolbar{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-bottom:12px;position:sticky;top:0;z-index:6;background:#1c1c1e;padding:6px 0}
.ed-toolbar input[type=text]{width:180px}.ed-toolbar select{width:auto}
.ed-grid{display:grid;grid-template-columns:200px 1fr 232px;gap:12px}
.ed-panel{background:#2c2c2e;border-radius:12px;padding:12px;min-height:340px}
.ed-panel h4{margin:0 0 10px;font-size:13px;color:#aeaeb2}
.bin-item{border:1px solid #48484a;border-radius:10px;padding:8px;margin-bottom:8px;font-size:12px}
.bin-item img{width:100%;height:64px;object-fit:cover;border-radius:6px;background:#000}
.bin-item .row{margin-top:6px}.bin-item .btn{padding:3px 10px;font-size:12px}
.preview-wrap{position:relative;background:#000;border-radius:12px;overflow:hidden}
.preview-wrap video{width:100%;display:block;aspect-ratio:16/9;background:#000}
.preview-text{position:absolute;transform:translate(-50%,-50%);background:rgba(0,0,0,.45);
padding:4px 14px;border-radius:6px;font-weight:600;pointer-events:none;white-space:nowrap}
.transport{display:flex;gap:8px;align-items:center;margin-top:10px;font-size:13px}
.transport input[type=range]{flex:1}
.timeline{margin-top:12px;background:#2c2c2e;border-radius:12px;padding:10px;overflow-x:auto}
.ruler{position:relative;height:20px;margin-left:52px;color:#8e8e93;font-size:10px}
.ruler span{position:absolute;border-left:1px solid #48484a;padding-left:3px;height:14px}
.lanes{position:relative;min-width:600px}
.lane{display:flex;align-items:stretch;margin-bottom:5px}
.lane-label{width:52px;flex:none;font-size:11px;color:#aeaeb2;display:flex;align-items:center}
.lane-track{position:relative;flex:1;background:#1c1c1e;border-radius:8px;height:44px}
.lane-track.small{height:34px}
.clip{position:absolute;top:3px;bottom:3px;border-radius:7px;padding:4px 8px;font-size:11px;
overflow:hidden;white-space:nowrap;cursor:grab;color:#fff;border:2px solid transparent;will-change:left,width}
.clip:active{cursor:grabbing}
.clip.sel{border-color:#fff}
.clip .handle{position:absolute;top:0;bottom:0;width:9px;cursor:ew-resize}
.clip .hl{left:0}.clip .hr{right:0}
.clip.main{background:#0a5cff}.clip.overlay{background:#7d4aff}.clip.text{background:#b25e09}
.clip.music{background:#248a3d}.clip.voice{background:#0a84a3}
.playhead{position:absolute;top:0;bottom:0;width:2px;background:#ff453a;z-index:5;pointer-events:none}
.progress{height:8px;background:#3a3a3c;border-radius:99px;overflow:hidden;margin-top:10px}
.progress i{display:block;height:100%;background:var(--accent);width:0}
.ai-row{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px;align-items:center}
.ai-row textarea{flex:1;min-height:38px;height:38px}
.pt{background:#1c1c1e;color:#f5f5f7;border-radius:16px;padding:14px}
.pt .btn{background:#3a3a3c;color:#f5f5f7}.pt .btn.primary{background:var(--accent);color:#fff}
.pt .btn.on{background:var(--accent);color:#fff}
.pt input[type=text],.pt textarea,.pt select{background:#2c2c2e;border:1px solid #48484a;
color:#f5f5f7;border-radius:8px;padding:7px 9px;font-size:13px;width:100%}
.pt label{font-size:12px;color:#aeaeb2;display:block;margin:8px 0 3px}
.pt input[type=range]{width:100%}
.pt-grid{display:grid;grid-template-columns:196px 1fr 258px;gap:12px}
.pt-panel{background:#2c2c2e;border-radius:12px;padding:12px;max-height:760px;overflow-y:auto}
.pt-panel h4{margin:0 0 10px;font-size:13px;color:#aeaeb2}
.tool-grid{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.tool-grid .btn{padding:7px 4px;font-size:12px;border-radius:9px}
.swatches{display:grid;grid-template-columns:repeat(8,1fr);gap:5px;margin:8px 0}
.swatch{aspect-ratio:1;border-radius:6px;border:1px solid #48484a;cursor:pointer;padding:0}
.stage-wrap{background:#48484a;border-radius:12px;padding:14px;overflow:auto}
.stage{position:relative;margin:0 auto;background:#8e8e93;touch-action:none;
cursor:crosshair;overflow:hidden}
.stage canvas{position:absolute;left:0;top:0;width:100%;height:100%;transform-origin:0 0}
#pt-overlay{position:absolute;inset:0;z-index:50}
#pt-cursor{position:absolute;border:1px solid #fff;outline:1px solid #000;
border-radius:50%;pointer-events:none;z-index:60;display:none;transform:translate(-50%,-50%)}
#pt-sel{position:absolute;border:1px dashed #fff;outline:1px dashed #000;
pointer-events:none;z-index:55;display:none}
.layer-item{display:flex;gap:8px;align-items:center;border:1px solid #48484a;
border-radius:10px;padding:6px;margin-bottom:6px;cursor:pointer;font-size:12px}
.layer-item.sel{border-color:var(--accent);background:#3a3a3c}
.layer-item img{width:44px;height:44px;object-fit:cover;border-radius:6px;background:#8e8e93}
.layer-item .nm{flex:1;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}
.mini{border:0;background:none;color:#f5f5f7;cursor:pointer;font-size:13px;padding:2px}
.pt-row{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin:8px 0}
.pt-row .btn{padding:5px 11px;font-size:12px}
.seg{display:flex;gap:6px}.seg .btn{flex:1;white-space:nowrap;padding:6px 2px;font-size:12px}
.pt .ed-toolbar input[type=text]{width:180px}.pt .ed-toolbar select{width:auto}
#pt-hex{min-width:76px}
@media(max-width:900px){.ed-grid,.pt-grid{grid-template-columns:1fr}}
/* 工具卡片图标（分类色块+首字），桌面手机共用 */
.cico{width:40px;height:40px;border-radius:11px;flex:none;display:flex;align-items:center;
justify-content:center;color:#fff;font-size:16px;font-weight:700;background:var(--c,#0071e3)}
.card-top{display:flex;align-items:center;gap:11px}
/* ===== 手机 App 版：启动屏/顶栏/底部导航/聊天式首页（仅窄屏） ===== */
#splash,#tabbar,#view-mhome,#view-mcreate,#mcats{display:none}
@media(max-width:820px){
 body{background:var(--side)}
 aside{flex-direction:row;align-items:center;gap:8px;padding:10px 14px;
  padding-top:calc(10px + env(safe-area-inset-top));background:var(--bg);
  position:sticky;top:0;z-index:40}
 aside nav{display:none}
 .logo{padding:0}.logo img{width:34px;height:34px;border-radius:9px}
 .logo b{font-size:15px}.logo small{font-size:10.5px}
 .sidefoot{margin:0 0 0 auto;padding:0;display:flex;align-items:center}
 #hwline,#levelline,#install-app{display:none!important}
 .sidefoot select{width:auto;margin:0;padding:5px 6px;font-size:12.5px;border-radius:999px}
 main{padding:16px 14px calc(92px + env(safe-area-inset-bottom))}
 main.wide{padding:10px 8px calc(92px + env(safe-area-inset-bottom))}
 h1{font-size:23px}
 #splash{display:flex;position:fixed;inset:0;z-index:200;background:var(--bg);
  flex-direction:column;align-items:center;justify-content:center;gap:14px;
  transition:opacity .45s ease}
 #splash.gone{opacity:0;pointer-events:none}
 #splash img{width:92px;height:92px;border-radius:22px;animation:sp-pop .55s ease}
 #splash b{font-size:21px;letter-spacing:.02em}
 #splash small{color:var(--muted);font-size:13px;margin-top:-8px}
 .sp-dots{display:flex;gap:6px;margin-top:16px}
 .sp-dots i{width:7px;height:7px;border-radius:50%;background:var(--accent);
  animation:sp-b 1s ease-in-out infinite}
 .sp-dots i:nth-child(2){animation-delay:.15s}.sp-dots i:nth-child(3){animation-delay:.3s}
 @keyframes sp-b{0%,100%{opacity:.25;transform:translateY(0)}50%{opacity:1;transform:translateY(-4px)}}
 @keyframes sp-pop{from{transform:scale(.86);opacity:0}to{transform:scale(1);opacity:1}}
 #tabbar{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:60;
  background:var(--bg);border-top:1px solid var(--line);
  padding:6px 6px calc(6px + env(safe-area-inset-bottom))}
 #tabbar button{flex:1;background:none;border:0;color:var(--muted);cursor:pointer;
  display:flex;flex-direction:column;align-items:center;gap:2px;padding:5px 0 3px;
  font-size:10.5px;border-radius:12px;-webkit-tap-highlight-color:transparent}
 #tabbar button svg{width:23px;height:23px;stroke:currentColor;fill:none;
  stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
 #tabbar button.on{color:var(--accent);font-weight:600}
 #tabbar button:active{background:var(--side)}
 #view-mhome:not(.hidden),#view-mcreate:not(.hidden){display:block}
 .m-hello{font-size:13px;color:var(--muted);margin:2px 2px 4px}
 .m-title{font-size:25px;font-weight:700;letter-spacing:-.01em;margin:0 2px 14px;line-height:1.3}
 .m-status{display:flex;align-items:center;gap:9px;background:var(--bg);
  border:1px solid var(--line);border-radius:14px;padding:11px 14px;font-size:12.5px;
  color:var(--muted);margin-bottom:12px;line-height:1.5}
 .m-status .dot{width:9px;height:9px;border-radius:50%;background:var(--ok);flex:none}
 .m-status b{color:var(--text);font-size:13px}
 .m-composer{background:var(--bg);border:1px solid var(--line);border-radius:20px;
  padding:12px 12px 10px;margin-bottom:10px}
 .m-composer textarea{border:0;margin:0;padding:2px 4px;min-height:52px;font-size:15.5px;
  resize:none;background:transparent}
 .m-composer textarea:focus{outline:none}
 .m-comp-row{display:flex;align-items:center;gap:8px}
 .m-comp-hint{color:var(--muted);font-size:11.5px;flex:1}
 .m-send{width:38px;height:38px;border-radius:50%;border:0;background:var(--accent);
  color:#fff;font-size:17px;cursor:pointer;flex:none;display:flex;align-items:center;
  justify-content:center;transition:transform .12s ease,opacity .12s ease}
 .m-send:active{transform:scale(.92)}
 .m-quick{display:flex;gap:8px;overflow-x:auto;padding:2px 0 8px;scrollbar-width:none}
 .m-quick::-webkit-scrollbar{display:none}
 .m-quick button{flex:none;border:1px solid var(--line);background:var(--bg);
  color:var(--text);border-radius:999px;padding:7px 14px;font-size:13px;cursor:pointer}
 .m-sec{font-size:15px;font-weight:700;margin:16px 2px 10px;display:flex;
  justify-content:space-between;align-items:baseline}
 .m-sec span{font-size:12px;color:var(--muted);font-weight:400}
 .m-recent{display:flex;gap:10px;overflow-x:auto;padding-bottom:6px;scrollbar-width:none}
 .m-recent::-webkit-scrollbar{display:none}
 .m-recent .card{min-width:148px;max-width:148px}
 .grid{grid-template-columns:1fr 1fr;gap:10px}
 .card{padding:14px;border-radius:16px;gap:8px;background:var(--bg)}
 .card h3{font-size:14.5px;line-height:1.35}
 .card p{font-size:12px;-webkit-line-clamp:2}
 .card .btn{display:none}
 .cico{width:38px;height:38px;border-radius:11px}
 #mcats{display:flex;gap:8px;overflow-x:auto;padding:2px 0 10px;scrollbar-width:none}
 #mcats::-webkit-scrollbar{display:none}
 #mcats button{flex:none;border:1px solid var(--line);background:var(--bg);
  color:var(--muted);border-radius:999px;padding:6px 15px;font-size:13px;cursor:pointer}
 #mcats button.on{background:var(--text);color:var(--bg);border-color:var(--text);font-weight:600}
 #view-home .chips{display:none}
 .chips{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;padding-bottom:2px}
 .chips::-webkit-scrollbar{display:none}
 .chip{flex:none}
 .search{background:var(--bg);border-color:var(--line);border-radius:999px;padding:11px 16px}
 .search-kbd{display:none}
 #view-tool textarea{min-height:150px;font-size:15px;border-radius:16px;background:var(--bg)}
 #view-tool input[type=text]{border-radius:14px;background:var(--bg)}
 .tool-actions{position:sticky;bottom:calc(74px + env(safe-area-inset-bottom));
  background:var(--side);padding:8px 0;margin-bottom:6px;z-index:5}
 .tool-actions .btn{padding:10px 18px;font-size:14px}
 .tool-actions .btn.primary{flex:1;padding:12px}
 .tool-actions .hint{display:none}
 pre{border-radius:16px;background:var(--bg);border:1px solid var(--line)}
 .stat{display:block;margin:0 0 10px;background:var(--bg);border-radius:16px;padding:14px 16px}
 #evo-stats{display:grid;grid-template-columns:1fr 1fr;gap:10px}
 #evo-stats .stat{margin:0}
 #pc-body{background:var(--bg);border:1px solid var(--line);border-radius:16px;
  padding:16px;line-height:2}
 #phone-connect{background:var(--bg);border:1px solid var(--line);border-radius:16px;
  padding:16px}
 .m-big{display:flex;gap:13px;align-items:center;background:var(--bg);
  border:1px solid var(--line);border-radius:18px;padding:16px;margin-bottom:10px;
  cursor:pointer;text-align:left;width:100%;color:var(--text)}
 .m-big .cico{width:48px;height:48px;border-radius:14px;font-size:19px}
 .m-big b{font-size:16px;display:block;margin-bottom:2px}
 .m-big small{color:var(--muted);font-size:12.5px;line-height:1.5;display:block}
 .m-big .chev{margin-left:auto;color:var(--muted);font-size:18px;flex:none}
 #toast{bottom:calc(92px + env(safe-area-inset-bottom))}
}
</style></head><body>
<div id="splash"><img src="data:image/svg+xml,__ICON_URI__" alt="">
 <b id="splash-name">本地AI工具箱</b><small id="splash-sub"></small>
 <div class="sp-dots"><i></i><i></i><i></i></div></div>
<aside>
 <div class="logo"><img src="data:image/svg+xml,__ICON_URI__" alt="">
  <div><b id="appname"></b><small id="alllocal"></small></div></div>
 <nav id="nav"></nav>
 <div class="sidefoot"><div id="hwline"></div><div id="levelline"></div>
 <button class="btn hidden" id="install-app" style="width:100%;margin:6px 0">📱 添加到主屏幕</button>
 <select id="lang"></select></div>
</aside>
<main>
 <section id="view-mhome" class="hidden">
  <p class="m-hello" id="m-hello"></p>
  <h1 class="m-title" id="m-title"></h1>
  <div class="m-status"><span class="dot"></span><div id="m-status-text"></div></div>
  <div class="m-composer">
   <textarea id="m-ask" rows="2"></textarea>
   <div class="m-comp-row"><span class="m-comp-hint" id="m-comp-hint"></span>
   <button class="m-send" id="m-send" aria-label="Send">↑</button></div>
  </div>
  <div class="m-quick" id="m-quick"></div>
  <div id="m-recent-wrap" class="hidden">
   <div class="m-sec"><span id="m-recent-title" style="font-size:15px;color:var(--text);font-weight:700"></span></div>
   <div class="m-recent" id="m-recent"></div>
  </div>
  <div class="m-sec"><span id="m-fav-title" style="font-size:15px;color:var(--text);font-weight:700"></span>
   <span id="m-fav-count"></span></div>
  <div class="grid" id="m-fav"></div>
 </section>
 <section id="view-mcreate" class="hidden">
  <h1 id="m-create-title"></h1><p class="sub" id="m-create-sub"></p>
  <div id="m-create-list"></div>
 </section>
 <section id="view-home">
  <h1 id="title"></h1><p class="sub" id="subtitle"></p>
  <div class="search-wrap"><input class="search" id="search" autocomplete="off">
  <span class="search-kbd">Ctrl K</span></div>
  <div id="mcats"></div>
  <div class="chips" id="chips"></div>
  <div class="grid" id="grid"></div>
 </section>
 <section id="view-tool" class="hidden">
  <button class="btn" id="back"></button>
  <h1 id="tool-name" style="margin-top:14px"></h1>
  <p class="sub" id="tool-desc"></p><p class="note" id="tool-note"></p>
  <div class="chips" id="subchips"></div>
  <div class="row"><span class="note" id="model-line"></span>
  <button class="btn hidden" id="pull"></button></div>
  <input type="text" id="file" class="hidden">
  <textarea id="input"></textarea>
  <div class="tool-actions">
   <button class="btn primary" id="run"></button>
   <button class="btn" id="opt"></button>
   <button class="btn hidden" id="copy"></button>
   <button class="btn hidden" id="good"></button>
   <button class="btn hidden" id="bad"></button>
   <span class="hint" id="run-hint"></span>
  </div>
  <div id="result-wrap" class="hidden">
  <h3 id="result-title"></h3><pre id="result"></pre></div>
 </section>
 <section id="view-evolve" class="hidden">
  <h1 id="evo-title"></h1><p class="sub" id="evo-sub"></p>
  <div id="evo-stats"></div>
  <h3 id="mem-title"></h3><div id="mem-list" class="note"></div>
  <input type="text" id="mem-input"><button class="btn primary" id="mem-add"></button>
  <h3 id="know-title"></h3>
  <input type="text" id="know-title-input">
  <textarea id="know-input"></textarea>
  <button class="btn primary" id="know-add"></button>
  <p class="note" id="evo-note"></p>
 </section>
 <section id="view-pc" class="hidden">
  <h1 id="pc-title"></h1><div id="pc-body" class="note"></div>
  <div id="phone-connect" class="note" style="margin:16px 0;line-height:1.9"></div>
  <button class="btn" id="redetect"></button>
 </section>
 <section id="view-editor" class="hidden">
  <div class="ed">
   <div class="ed-toolbar">
    <b id="ed-title"></b>
    <input type="text" id="ed-name" value="我的成片">
    <select id="ed-aspect"><option>16:9</option><option>9:16</option>
     <option>1:1</option><option>4:5</option><option>21:9</option></select>
    <select id="ed-fps"><option>24</option><option selected>30</option><option>60</option></select>
    <button class="btn" id="ed-demo"></button>
    <button class="btn" id="ed-split"></button>
    <button class="btn" id="ed-dup">复制片段</button>
    <button class="btn" id="ed-del"></button>
    <span style="flex:1"></span>
    <select id="ed-codec"><option value="h264">H.264</option><option value="h265">H.265</option></select>
    <select id="ed-quality"><option value="18">高画质</option>
     <option value="20" selected>均衡</option><option value="26">小体积</option></select>
    <button class="btn primary" id="ed-export"></button>
   </div>
   <div class="ed-grid">
    <div class="ed-panel"><h4 id="bin-title"></h4>
     <input type="text" id="bin-path" placeholder="粘贴视频/图片/音频路径">
     <button class="btn" id="bin-add" style="margin:8px 0;width:100%"></button>
     <div id="bin-list"></div>
    </div>
    <div>
     <div class="preview-wrap" id="preview-wrap">
      <video id="preview" playsinline preload="auto"></video><div id="preview-texts"></div>
     </div>
     <div class="transport">
      <button class="btn" id="ed-play">▶</button>
      <span id="ed-time">0.0 / 0.0s</span>
      <input type="range" id="ed-seek" min="0" max="1000" value="0">
      <span>缩放</span><input type="range" id="ed-zoom" min="18" max="110" value="46" style="flex:none;width:90px">
     </div>
     <div class="progress hidden" id="ed-progress-wrap"><i id="ed-progress"></i></div>
     <p class="note" id="ed-status" style="color:#aeaeb2"></p>
    </div>
    <div class="ed-panel"><h4 id="insp-title"></h4><div id="inspector"></div></div>
   </div>
   <div class="ai-row">
    <b style="font-size:13px">AI 联动</b>
    <textarea id="ai-input" placeholder="AI字幕口播稿 / AI配音文案 / 漫剧故事，填这里"></textarea>
    <button class="btn" id="ai-auto">AI自动剪辑</button>
    <button class="btn" id="ai-sub">AI字幕</button>
    <button class="btn" id="ai-voice">AI配音</button>
    <button class="btn" id="ai-comic">AI漫剧一键成片</button>
   </div>
   <div class="timeline"><div class="ruler" id="ruler"></div>
    <div class="lanes" id="lanes"></div></div>
  </div>
 </section>
 <section id="view-painter" class="hidden">
  <div class="pt">
   <div class="ed-toolbar">
    <b id="pt-title"></b>
    <input type="text" id="pt-name" value="我的画作">
    <select id="pt-preset"></select>
    <button class="btn" id="pt-new">新建画布</button>
    <button class="btn" id="pt-demo">载入示例画</button>
    <label class="btn" style="margin:0">导入图片<input type="file" id="pt-import" accept="image/*" class="hidden"></label>
    <button class="btn" id="pt-undo">撤销</button>
    <button class="btn" id="pt-redo">重做</button>
    <span style="flex:1"></span>
    <label class="btn" style="margin:0">打开工程<input type="file" id="pt-open" accept=".json,application/json" class="hidden"></label>
    <button class="btn" id="pt-save">保存工程</button>
    <select id="pt-format" style="width:auto"><option value="image/png">PNG</option>
     <option value="image/jpeg">JPG</option><option value="image/webp">WebP</option></select>
    <button class="btn primary" id="pt-export">导出图片</button>
   </div>
   <div class="pt-grid">
    <div class="pt-panel"><h4>工具</h4><div class="tool-grid" id="pt-tools"></div>
     <label>颜色</label>
     <div class="pt-row"><input type="color" id="pt-color" value="#1d1d1f" style="width:52px;height:34px;border:0;background:none">
      <input type="text" id="pt-hex" value="#1d1d1f" style="flex:1">
      <button class="btn" id="pt-pick-bg" title="背景色">背景</button></div>
     <div class="swatches" id="pt-swatches"></div>
     <label>笔刷大小 <span id="pt-size-v"></span></label>
     <input type="range" id="pt-size" min="1" max="240" value="18">
     <label>不透明度 <span id="pt-opacity-v"></span></label>
     <input type="range" id="pt-opacity" min="2" max="100" value="100">
     <label>硬度 <span id="pt-hard-v"></span></label>
     <input type="range" id="pt-hard" min="0" max="100" value="85">
     <label>间距 <span id="pt-spacing-v"></span></label>
     <input type="range" id="pt-spacing" min="2" max="80" value="12">
     <label>防抖平滑 <span id="pt-smooth-v"></span></label>
     <input type="range" id="pt-smooth" min="0" max="90" value="35">
     <label>文字工具内容</label><input type="text" id="pt-text" value="输入文字">
     <p class="note" style="color:#8e8e93">克隆图章：Alt+点击设源点；支持压感笔；图片可直接拖进画布。</p>
    </div>
    <div>
     <div class="stage-wrap"><div class="stage" id="pt-stage">
      <div id="pt-layers-host"></div>
      <canvas id="pt-mask" style="z-index:40;opacity:.55;pointer-events:none"></canvas>
      <canvas id="pt-temp" style="z-index:45;pointer-events:none"></canvas>
      <div id="pt-sel"></div><div id="pt-overlay"></div><div id="pt-cursor"></div>
     </div></div>
     <div class="pt-row"><span id="pt-zoom-label">缩放</span>
      <input type="range" id="pt-zoom" min="25" max="200" value="100" style="flex:1">
      <span id="pt-pos" style="font-size:12px;color:#aeaeb2"></span></div>
     <p class="note" id="pt-status" style="color:#aeaeb2"></p>
    </div>
    <div class="pt-panel">
     <h4>图层</h4><div id="pt-layer-list"></div>
     <div class="pt-row">
      <button class="btn" id="pt-layer-add">+ 图层</button>
      <button class="btn" id="pt-layer-dup">复制</button>
      <button class="btn" id="pt-layer-del">删除</button>
      <button class="btn" id="pt-layer-up">上移</button>
      <button class="btn" id="pt-layer-down">下移</button>
      <button class="btn" id="pt-layer-merge">向下合并</button>
      <button class="btn" id="pt-layer-clear">清空</button>
     </div>
     <label>图层不透明度 <span id="pt-lopacity-v"></span></label>
     <input type="range" id="pt-lopacity" min="0" max="100" value="100">
     <label>混合模式</label><select id="pt-blend"></select>
     <label>图层缩放 <span id="pt-lscale-v"></span></label>
     <input type="range" id="pt-lscale" min="10" max="300" value="100">
     <h4 style="margin-top:18px">AI 生成</h4>
     <p class="note" id="pt-engine" style="color:#8e8e93"></p>
     <div class="seg" id="pt-ai-mode">
      <button class="btn on" data-mode="txt2img">文生图</button>
      <button class="btn" data-mode="img2img">图生图</button>
      <button class="btn" data-mode="inpaint">局部重绘</button></div>
     <label>画面描述</label>
     <textarea id="pt-prompt" placeholder="例如：一只橘猫坐在窗边看落日，细腻光影"></textarea>
     <label>不要出现</label><input type="text" id="pt-negative" placeholder="模糊、变形">
     <label>风格</label><select id="pt-style"></select>
     <label>步数 <span id="pt-steps-v"></span> · CFG <span id="pt-cfg-v"></span> · 重绘幅度 <span id="pt-denoise-v"></span></label>
     <input type="range" id="pt-steps" min="5" max="60" value="25">
     <input type="range" id="pt-cfg" min="1" max="15" step="0.5" value="7">
     <input type="range" id="pt-denoise" min="5" max="100" value="65">
     <label>随机种子（-1 随机）</label><input type="text" id="pt-seed" value="-1">
     <div class="pt-row">
      <button class="btn" id="pt-mask-toggle">涂抹蒙版</button>
      <button class="btn" id="pt-mask-clear">清除蒙版</button>
      <button class="btn" id="pt-prompt-opt">优化提示词</button>
     </div>
     <button class="btn primary" id="pt-ai-run" style="width:100%">AI 生成到新图层</button>
     <h4 style="margin-top:18px">修图</h4>
     <label>亮度 / 对比度 / 饱和度 / 色相</label>
     <input type="range" id="pt-adj-b" min="-60" max="60" value="0">
     <input type="range" id="pt-adj-c" min="40" max="200" value="100">
     <input type="range" id="pt-adj-s" min="0" max="300" value="100">
     <input type="range" id="pt-adj-h" min="-180" max="180" value="0">
     <div class="pt-row"><button class="btn primary" id="pt-adjust">应用调整</button>
      <button class="btn" data-filter="auto">AI 自动增强</button></div>
     <div class="pt-row" id="pt-filters"></div>
     <div class="pt-row">
      <button class="btn" id="pt-flip-h">水平翻转</button>
      <button class="btn" id="pt-flip-v">垂直翻转</button>
      <button class="btn" id="pt-rotate">旋转90°</button>
      <button class="btn" id="pt-crop-sel">裁剪到选区</button>
      <button class="btn" id="pt-upscale">放大2倍导出</button>
     </div>
    </div>
   </div>
  </div>
 </section>
</main>
<nav id="tabbar"></nav>
<div id="toast" role="status"></div>
<script>
const UI=__UI_JSON__;let lang="__DEFAULT_LANG__",state=null,cat="discover",tool=null,subTool=null,filter="all";
const $=id=>document.getElementById(id),t=k=>(UI[lang]||UI["zh-CN"])[k]||k;
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const NAV=["discover","editor","painter",null,"create","video","image","audio","office",null,"evolve","my_pc"];
const LANGS=[["zh-CN","简体中文"],["en","English"],["ja","日本語"],["ko","한국어"],
["es","Español"],["fr","Français"],["de","Deutsch"],["pt","Português"],["ru","Русский"],["ar","العربية"]];
const toolName=x=>t(x.id)!==x.id?t(x.id):(lang==="zh-CN"?x.name_zh:x.name_en);
let recent=[];try{recent=JSON.parse(localStorage.getItem("las_recent")||"[]")}catch(e){}
function remember(id){recent=[id,...recent.filter(x=>x!==id)].slice(0,8);
 try{localStorage.setItem("las_recent",JSON.stringify(recent))}catch(e){}}
let toastTimer=null;
function toast(msg){const el=$("toast");el.textContent=msg;el.classList.add("show");
 clearTimeout(toastTimer);toastTimer=setTimeout(()=>el.classList.remove("show"),1800)}
const API_BASE=(localStorage.getItem("las_server")||"").replace(/\/$/,"");
async function api(path,body){const r=await fetch(API_BASE+path,{method:body?"POST":"GET",
headers:{"Content-Type":"application/json"},body:body?JSON.stringify(body):undefined});
const d=await r.json();if(!r.ok)throw new Error(d.error||r.status);return d}
function show(view){["home","tool","evolve","pc","editor","painter","mhome","mcreate"].forEach(v=>
$("view-"+v).classList.toggle("hidden",v!==view));
document.querySelector("main").classList.toggle("wide",view==="editor"||view==="painter");
window.scrollTo({top:0})}
function renderChrome(){
 document.title=t("app_name");
 document.documentElement.lang=lang;
 document.documentElement.dir=lang==="ar"?"rtl":"ltr";
 $("appname").textContent=t("app_name");$("alllocal").textContent=t("all_local");
 $("nav").innerHTML=NAV.map(n=>n===null?'<div class="nav-sep"></div>'
  :`<button data-nav="${n}" class="${cat===n?"on":""}">${esc(t(n))}</button>`).join("");
 $("lang").innerHTML=LANGS.map(([c,n])=>`<option value="${c}" ${c===lang?"selected":""}>${n}</option>`).join("");
 $("search").placeholder=t("search_ph");$("back").textContent="‹ "+t("back");
 $("run").textContent=t("run");$("opt").textContent=t("optimize_prompt");
 $("copy").textContent=t("copy");$("good").textContent="👍 "+t("good");
 $("bad").textContent="👎 "+t("bad");$("result-title").textContent=t("result");
 $("run-hint").textContent=t("shortcut_run");
 $("input").placeholder=t("input_ph");$("file").placeholder=t("file_path");
 $("pull").textContent=t("download_model");$("redetect").textContent=t("redetect");
 if($("splash-name")){$("splash-name").textContent=t("app_name");
  $("splash-sub").textContent=t("all_local")}
 renderSideFoot();renderChips();renderTabbar();
 if(!$("view-mhome").classList.contains("hidden"))renderMHome();
 if(!$("view-mcreate").classList.contains("hidden"))renderMCreate();
}
function renderSideFoot(){if(!state)return;const h=state.hardware,e=state.evolve;
 $("hwline").textContent=`${h.gpu} · ${h.vram_gb||0}GB · RAM ${h.ram_gb}GB`;
 $("levelline").textContent=`${t("level")} Lv.${e.level} ${e.name}`;}
function renderChips(){
 const items=[["all",t("all_tools")],["ready",t("ready_only")]];
 if(recent.length)items.push(["recent",t("recent")]);
 $("chips").innerHTML=items.map(([k,n])=>
  `<button class="chip ${filter===k?"on":""}" data-chip="${k}">${esc(n)}</button>`).join("");
}
function go(n){cat=n;
 document.querySelectorAll("[data-nav]").forEach(b=>
  b.classList.toggle("on",b.dataset.nav===n));
 if(n==="editor"){show("editor");renderEditor()}
 else if(n==="painter"){show("painter");renderPainter()}
 else if(n==="evolve"){show("evolve");renderEvolve()}
 else if(n==="my_pc"){show("pc");renderPc()}
 else{show("home");renderGrid()}}
$("nav").addEventListener("click",e=>{
 const b=e.target.closest("[data-nav]");if(b)go(b.dataset.nav)});
$("chips").addEventListener("click",e=>{
 const b=e.target.closest("[data-chip]");if(!b)return;
 filter=b.dataset.chip;renderChips();renderGrid()});
const STATUS_RANK={ready:0,slow_ok:1,need_model:2,need_engine:3,too_heavy:4};
const CAT_COLOR={create:"#0071e3",video:"#7d4aff",image:"#e93d82",audio:"#0a84a3",
office:"#248a3d",tech:"#b25e09",learn:"#5e5ce6"};
function cardHtml(x){const name=toolName(x);
 const glyph=(name.replace(/^AI\s*/i,"").trim()[0]||"A").toUpperCase();
 return `<article class="card" tabindex="0" role="button" data-tool="${x.id}"
  aria-label="${esc(name)}"><div class="card-top">
  <span class="cico" style="--c:${CAT_COLOR[x.category]||"#0071e3"}">${esc(glyph)}</span>
  <h3>${esc(name)}</h3></div>
  <p>${esc(x.desc)}</p><div class="row"><span class="pill ${x.status}">${esc(t(x.status))}</span>
  <span class="btn">${esc(t("open_tool"))}</span></div></article>`}
function renderGrid(){
 $("title").textContent=t(cat==="discover"?"discover":cat);
 $("subtitle").textContent=t("recommended")+" · "+t("all_local");
 if(!state){$("grid").innerHTML=Array.from({length:6},()=>
  '<div class="skel"><i></i><i></i><i></i></div>').join("");return}
 const q=$("search").value.trim().toLowerCase();
 const tools=state.tools.filter(x=>(q||!x.hidden)&&(cat==="discover"||x.category===cat||q)
  &&(filter!=="ready"||x.status==="ready")
  &&(filter!=="recent"||recent.includes(x.id))
  &&(!q||(x.name_zh+x.name_en+x.desc).toLowerCase().includes(q)))
  .sort((a,b)=>(STATUS_RANK[a.status]??9)-(STATUS_RANK[b.status]??9)
   ||(recent.indexOf(a.id)<0?99:recent.indexOf(a.id))
    -(recent.indexOf(b.id)<0?99:recent.indexOf(b.id)));
 $("grid").innerHTML=tools.length?tools.map(x=>cardHtml(x)).join("")
  :`<div class="empty">${esc(t("no_results"))}</div>`;
}
$("grid").addEventListener("click",e=>{
 const c=e.target.closest("[data-tool]");if(c)openTool(c.dataset.tool)});
$("grid").addEventListener("keydown",e=>{
 const c=e.target.closest("[data-tool]");
 if(c&&(e.key==="Enter"||e.key===" ")){e.preventDefault();openTool(c.dataset.tool)}});
const FILE_TOOLS=["cite_guard","ai_label","invoice_helper","contract_review","meeting_assistant","resume_opt","reading_notes","bookkeeping","novel_continue","mistake_book","vocab_cards","paper_assistant"];
function selectSub(id){subTool=state.tools.find(x=>x.id===id)||tool;
 document.querySelectorAll("[data-sub]").forEach(b=>b.classList.toggle("on",b.dataset.sub===subTool.id));
 $("tool-name").textContent=tool.members&&tool.members.length?toolName(tool)+" · "+toolName(subTool):toolName(subTool);
 $("input").placeholder=t(subTool.id+"_hint")!==subTool.id+"_hint"?t(subTool.id+"_hint"):t("input_ph");
 $("tool-desc").textContent=subTool.desc;
 $("tool-note").textContent=subTool.note||"";
 const rec=subTool.recommended_model;
 $("model-line").textContent=rec?`${t("model")}: ${rec.tag} · ${rec.note}`:"";
 $("pull").classList.toggle("hidden",!(subTool.status==="need_model"&&rec));
 $("file").classList.toggle("hidden",!["ffmpeg","whisper","tts","ocr","rembg","upscale","comfy","comfy_video"].includes(subTool.engine)&&!FILE_TOOLS.includes(subTool.id));}
$("subchips").addEventListener("click",e=>{const b=e.target.closest("[data-sub]");if(b)selectSub(b.dataset.sub)});
function openTool(id){remember(id);renderChips();
 if(id==="pro_editor")return go("editor");
 if(id==="pro_painter")return go("painter");
 tool=state.tools.find(x=>x.id===id);show("tool");
 const members=(tool.members||[]).map(mid=>state.tools.find(x=>x.id===mid)).filter(Boolean);
 $("subchips").innerHTML=members.map(m=>`<button class="chip" data-sub="${m.id}">${esc(toolName(m))}</button>`).join("");
 selectSub(members.length?members[0].id:tool.id);
 $("result").textContent="";$("result-wrap").classList.add("hidden");
 ["copy","good","bad"].forEach(i=>$(i).classList.add("hidden"));
 setTimeout(()=>$("input").focus(),30);
}
$("back").onclick=()=>{if(isMobile()){cat=tool&&tool.category?tool.category:"discover";
 mGo("tools")}else go(cat==="discover"?"discover":tool.category)};
let searchTimer=null;
$("search").addEventListener("input",()=>{
 clearTimeout(searchTimer);searchTimer=setTimeout(renderGrid,110)});
$("lang").onchange=e=>{lang=e.target.value;renderChrome();go(cat)};
document.addEventListener("keydown",e=>{
 const typing=/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName);
 if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==="k"){
  e.preventDefault();go("discover");setTimeout(()=>$("search").focus(),30)}
 else if(e.key==="/"&&!typing){e.preventDefault();$("search").focus()}
 else if(e.key==="Escape"){
  if(!$("view-tool").classList.contains("hidden"))$("back").click();
  else if(document.activeElement===$("search")){$("search").value="";renderGrid()}}
 else if((e.ctrlKey||e.metaKey)&&e.key==="Enter"
  &&!$("view-tool").classList.contains("hidden"))$("run").click();
});
function showResult(text){$("result").textContent=text;
 $("result-wrap").classList.remove("hidden")}
function setBusy(busy){["run","opt","pull"].forEach(i=>$(i).disabled=busy);
 $("run").textContent=busy?t("working"):t("run")}
$("opt").onclick=async()=>{try{
 const d=await api("/api/optimize",{prompt:$("input").value,tool:subTool.id});
 $("input").value=d.prompt;$("input").focus()}catch(e){toast(e.message)}};
$("pull").onclick=async()=>{setBusy(true);showResult(t("working"));
 try{const d=await api("/api/pull",{tag:tool.recommended_model.tag});
 showResult(d.status);await load(true)}catch(e){showResult(e.message)}
 finally{setBusy(false)}};
$("run").onclick=async()=>{if($("run").disabled)return;
 setBusy(true);showResult(t("working"));
 try{const d=await api("/api/run",{tool:subTool.id,input:$("input").value,
 file:$("file").value,lang});
 showResult(d.result+(d.model?`\n\n— ${d.model}`:""));
 ["copy","good","bad"].forEach(i=>$(i).classList.remove("hidden"));
 $("result-wrap").scrollIntoView({behavior:"smooth",block:"nearest"});
 }catch(e){showResult(e.message)}finally{setBusy(false)}};
$("copy").onclick=async()=>{try{
 await navigator.clipboard.writeText($("result").textContent);
 toast(t("copied"))}catch(e){toast(e.message)}};
async function feedback(rating){try{
 const d=await api("/api/feedback",{tool:subTool.id,
  prompt:$("input").value,result:$("result").textContent,rating});
 if(d.evolve&&state){state.evolve=d.evolve;renderSideFoot()}
 toast(t("learned"))}catch(e){toast(e.message)}}
$("good").onclick=()=>feedback(1);$("bad").onclick=()=>feedback(-1);
function renderEvolve(){const e=state.evolve;
 $("evo-title").textContent=t("evolve");
 $("evo-sub").textContent=`Lv.${e.level} ${e.name} · ${e.score}`;
 $("evo-stats").innerHTML=[[t("memory"),e.memories],[t("knowledge"),e.knowledge],
 ["反馈",e.feedback],["经验规则",e.rules]].map(([k,v])=>
 `<span class="stat"><b>${v}</b>${esc(k)}</span>`).join("");
 $("mem-title").textContent=t("memory");
 $("mem-list").innerHTML=state.memories.map(m=>"· "+esc(m.text)).join("<br>")||"—";
 $("mem-input").placeholder="记住我的偏好，例如：我做漫剧，喜欢热血风格";
 $("mem-add").textContent="+";$("know-title").textContent=t("knowledge");
 $("know-title-input").placeholder="标题";$("know-input").placeholder="粘贴文档/笔记内容…";
 $("know-add").textContent="+";
 $("evo-note").textContent="记忆、知识和反馈只存在本机，每次生成自动调用，越用越懂你。";
}
$("mem-add").onclick=async()=>{if(!$("mem-input").value.trim())return;
 await api("/api/remember",{text:$("mem-input").value});
 $("mem-input").value="";await load(false);renderEvolve();toast(t("learned"))};
$("know-add").onclick=async()=>{if(!$("know-input").value.trim())return;
 await api("/api/knowledge",
 {title:$("know-title-input").value||"笔记",text:$("know-input").value});
 $("know-input").value="";await load(false);renderEvolve();toast(t("learned"))};
function renderPc(){const h=state.hardware,en=state.engines;
 $("pc-title").textContent=t("my_pc");
 $("pc-body").innerHTML=[h.model,h.cpu,`${h.cpu_cores} 核 · RAM ${h.ram_gb}GB`,
 `${h.gpu} · ${h.vram_gb}GB`,`磁盘可用 ${h.disk_free_gb}GB`,
 `Ollama: ${en.ollama_running?"运行中":"未运行"} · 模型: ${en.ollama_models.join(", ")||"无"}`,
 `ffmpeg: ${en.ffmpeg?"✓":"✗"} · ComfyUI: ${en.comfyui?"✓":"✗"} · Whisper: ${en.whisper?"✓":"✗"}`]
 .map(esc).join("<br>");
 const ip=(state.server||{}).lan_ip||location.hostname;
 const port=location.port||"8766";
 $("phone-connect").innerHTML="<b>📱 手机 App 版（PWA）</b><br>"+
 "1. 家里电脑运行工具箱并保持开机<br>"+
 "2. 手机连同一 WiFi，浏览器打开 <b>http://"+esc(ip)+":"+esc(port)+"/</b><br>"+
 "3. 浏览器菜单「添加到主屏幕」，桌面出现「AI工具箱」图标<br>"+
 "工具在家里电脑运行，手机只是遥控屏；不在家时可用私有网络连回家。";
}
$("redetect").onclick=async()=>{$("redetect").disabled=true;
 try{await load(true);renderPc()}finally{$("redetect").disabled=false}};
// ---------------- 手机 App 版：底部导航 + 聊天式首页 ----------------
const isMobile=()=>matchMedia("(max-width:820px)").matches;
let mtab="home";
const TAB_ICONS={
 home:'<path d="M4 11.5 12 4l8 7.5"/><path d="M6 10v9h12v-9"/>',
 tools:'<rect x="4" y="4" width="7" height="7" rx="2"/><rect x="13" y="4" width="7" height="7" rx="2"/><rect x="4" y="13" width="7" height="7" rx="2"/><rect x="13" y="13" width="7" height="7" rx="2"/>',
 create:'<circle cx="12" cy="12" r="8.5"/><path d="M12 8.5v7M8.5 12h7"/>',
 memory:'<path d="M12 4a5 5 0 0 1 5 5c0 2-1 3.2-1 5H8c0-1.8-1-3-1-5a5 5 0 0 1 5-5Z"/><path d="M9.5 18h5M10.5 21h3"/>',
 me:'<circle cx="12" cy="8.5" r="3.8"/><path d="M4.5 20c1.4-3.4 4.2-5 7.5-5s6.1 1.6 7.5 5"/>'};
function renderTabbar(){
 const tabs=[["home",t("tab_home")],["tools",t("tab_tools")],["create",t("create")],
  ["memory",t("memory")],["me",t("tab_me")]];
 $("tabbar").innerHTML=tabs.map(([k,n])=>
  `<button data-tab="${k}" class="${mtab===k?"on":""}">
   <svg viewBox="0 0 24 24">${TAB_ICONS[k]}</svg>${esc(n)}</button>`).join("");
 const cats=[["discover",t("all_tools")],["create",t("create")],["video",t("video")],
  ["image",t("image")],["audio",t("audio")],["office",t("office")]];
 $("mcats").innerHTML=cats.map(([k,n])=>
  `<button data-mcat="${k}" class="${cat===k?"on":""}">${esc(n)}</button>`).join("");
}
function mGo(tab){mtab=tab;renderTabbar();
 if(tab==="home"){show("mhome");renderMHome()}
 else if(tab==="tools"){if(cat==="editor"||cat==="painter"||cat==="evolve"||cat==="my_pc")cat="discover";
  renderTabbar();show("home");renderGrid()}
 else if(tab==="create"){show("mcreate");renderMCreate()}
 else if(tab==="memory"){cat="evolve";show("evolve");renderEvolve()}
 else if(tab==="me"){cat="my_pc";show("pc");renderPc()}}
$("tabbar").addEventListener("click",e=>{
 const b=e.target.closest("[data-tab]");if(b)mGo(b.dataset.tab)});
$("mcats").addEventListener("click",e=>{
 const b=e.target.closest("[data-mcat]");if(!b)return;
 cat=b.dataset.mcat;renderTabbar();renderGrid()});
const M_FAV=["chat","writing_group","comic_drama","contract_review",
 "invoice_helper","meeting_assistant","bookkeeping","tech_group"];
const M_QUICK=[["写一篇文案","writing_group"],["做一集漫剧","comic_drama"],
 ["审一下合同","contract_review"],["记一笔账","bookkeeping"],["背单词","learning_group"]];
function renderMHome(){
 const h=new Date().getHours();
 $("m-hello").textContent=(h<6?"夜深了":h<12?"早上好":h<14?"中午好":h<18?"下午好":"晚上好")
  +" · "+t("app_name");
 $("m-title").textContent=t("m_ask");
 $("m-ask").placeholder=t("m_ask_ph");
 $("m-comp-hint").textContent=t("all_local");
 $("m-send").setAttribute("aria-label",t("m_send"));
 if(state){const hw=state.hardware,en=state.engines,e=state.evolve;
  $("m-status-text").innerHTML=`<b>${esc(t("m_connected"))}</b><br>`+
   esc(`${hw.gpu} · RAM ${hw.ram_gb}GB · `+
   (en.ollama_running?("Ollama "+(en.ollama_models[0]||"")):"Ollama 未运行")+
   ` · Lv.${e.level} ${e.name}`)}
 $("m-quick").innerHTML=M_QUICK.map(([n,id])=>
  `<button data-mquick="${id}">${esc(n)}</button>`).join("");
 const rec=recent.map(id=>state&&state.tools.find(x=>x.id===id)).filter(Boolean).slice(0,6);
 $("m-recent-wrap").classList.toggle("hidden",!rec.length);
 $("m-recent-title").textContent=t("recent");
 $("m-recent").innerHTML=rec.map(x=>cardHtml(x)).join("");
 $("m-fav-title").textContent=t("m_fav");
 const fav=M_FAV.map(id=>state&&state.tools.find(x=>x.id===id)).filter(Boolean);
 $("m-fav-count").textContent=state?state.tools.filter(x=>!x.hidden).length+"":"";
 $("m-fav").innerHTML=fav.map(x=>cardHtml(x)).join("");
}
$("m-quick").addEventListener("click",e=>{
 const b=e.target.closest("[data-mquick]");if(b)openTool(b.dataset.mquick)});
["m-fav","m-recent"].forEach(id=>$(id).addEventListener("click",e=>{
 const c=e.target.closest("[data-tool]");if(c)openTool(c.dataset.tool)}));
function mSend(){const text=$("m-ask").value.trim();if(!text)return;
 $("m-ask").value="";openTool("chat");$("input").value=text;$("run").click()}
$("m-send").onclick=mSend;
$("m-ask").addEventListener("keydown",e=>{
 if(e.key==="Enter"&&!e.shiftKey){e.preventDefault();mSend()}});
const M_CREATE=[["pro_editor","video"],["pro_painter","image"],
 ["comic_drama","create"],["writing_group","create"],
 ["text2image","image"],["text2video","video"]];
function renderMCreate(){
 $("m-create-title").textContent=t("create");
 $("m-create-sub").textContent=t("recommended")+" · "+t("all_local");
 $("m-create-list").innerHTML=M_CREATE.map(([id])=>{
  const x=state&&state.tools.find(y=>y.id===id);if(!x)return "";
  const name=toolName(x);
  const glyph=(name.replace(/^AI\s*/i,"").trim()[0]||"A").toUpperCase();
  return `<button class="m-big" data-mcreate="${id}">
   <span class="cico" style="--c:${CAT_COLOR[x.category]||"#0071e3"}">${esc(glyph)}</span>
   <span><b>${esc(name)}</b><small>${esc(x.desc)}</small></span>
   <span class="chev">›</span></button>`}).join("");
}
$("m-create-list").addEventListener("click",e=>{
 const b=e.target.closest("[data-mcreate]");if(b)openTool(b.dataset.mcreate)});
function hideSplash(){const s=$("splash");if(!s||s.classList.contains("gone"))return;
 s.classList.add("gone");setTimeout(()=>s.remove(),550)}
async function load(refresh){
 try{state=await api("/api/status"+(refresh?"?refresh=1":""))}
 catch(e){$("grid").innerHTML=`<div class="empty">${esc(e.message)}<br><br>
  <button class="btn" onclick="load(true)">${esc(t("redetect"))}</button></div>`;return}
 renderChrome();if(cat==="evolve")renderEvolve();else if(cat==="my_pc")renderPc();
 else if($("view-tool").classList.contains("hidden"))renderGrid()}
// ---------------- 专业剪辑：多轨时间线 ----------------
const TRACKS=[["overlay","V2 画中画"],["main","V1 主轨"],["text","T1 文字"],
["music","A1 音乐"],["voice","A2 配音"]];
const TRANSITIONS=["none","fade","fadeblack","fadewhite","dissolve","wipeleft",
"wiperight","wipeup","wipedown","slideleft","slideright","slideup","slidedown",
"smoothleft","smoothright","circleopen","circleclose","pixelize","radial"];
const GRADES=["none","vivid","film","warm","cool","mono","vintage","teal_orange","bright","night"];
let proj={name:"我的成片",width:1920,height:1080,fps:30,
 tracks:{main:[],overlay:[],text:[],music:[],voice:[]},
 subtitles:{path:"",size:20,color:"#ffffff",outline:2,margin_v:36},
 master:{loudnorm:true,volume:1},export:{crf:20,codec:"h264",preset:"medium"}};
let bin=[],sel=null,playhead=0,pps=46,playing=false,playTimer=null,previewSrc="";
const uid=()=>"c"+Math.random().toString(36).slice(2,9);
const clipDur=c=>c.text!==undefined&&c.duration!==undefined?Math.max(.1,+c.duration)
 :Math.max(.1,(+c.out-+c.in)/Math.max(.1,+(c.speed||1)));
function layoutMain(){let t=0;proj.tracks.main.forEach((c,i)=>{
 const td=i&&c.transition&&c.transition.type!=="none"
  ?Math.min(+c.transition.duration||0,clipDur(c)-.05,clipDur(proj.tracks.main[i-1])-.05):0;
 c.start=Math.max(0,t-td);t=c.start+clipDur(c)});return t}
function totalDur(){const m=layoutMain();let end=m;
 TRACKS.forEach(([k])=>proj.tracks[k].forEach(c=>end=Math.max(end,(+c.start||0)+clipDur(c))));
 return Math.max(end,1)}
function baseName(p){return String(p||"").split(/[\\/]/).pop()}
function renderEditor(){
 $("ed-title").textContent=t("editor");$("ed-demo").textContent=t("load_demo");
 $("ed-split").textContent=t("split_clip");$("ed-del").textContent=t("delete_clip");
 $("ed-export").textContent=t("export_video");$("bin-title").textContent=t("media_bin");
 $("bin-add").textContent="+ "+t("add_media");$("insp-title").textContent=t("inspector");
 renderBin();renderTimeline();renderInspector();syncPreview(false);
}
function renderBin(){
 $("bin-list").innerHTML=bin.map((m,i)=>`<div class="bin-item">
 ${m.has_video||m.is_image?`<img src="/api/thumb?path=${encodeURIComponent(m.src)}&at=0.5">`:""}
 <div>${esc(baseName(m.src))}<br><span style="color:#8e8e93">${m.duration||0}s ${m.width?m.width+"×"+m.height:""}</span></div>
 <div class="row"><button class="btn" data-add="${i}:main">V1</button>
 <button class="btn" data-add="${i}:overlay">V2</button>
 <button class="btn" data-add="${i}:music">A1</button>
 <button class="btn" data-add="${i}:voice">A2</button></div></div>`).join("")
 ||`<p style="color:#8e8e93;font-size:12px">粘贴素材路径添加，或载入示例工程</p>`;
 document.querySelectorAll("[data-add]").forEach(b=>b.onclick=()=>{
  const[i,tr]=b.dataset.add.split(":");addClip(tr,bin[+i])});
}
function addClip(track,media){
 const c={id:uid(),src:media.src,start:track==="main"?totalDur():playhead,
  in:0,out:media.is_image?3:Math.max(.5,media.duration||3),speed:1,volume:track==="music"?.5:1,
  grade:"none",brightness:0,contrast:1,saturation:1,fade_in:0,fade_out:0,
  transition:{type:"none",duration:.5},scale:.32,x:.66,y:.06,opacity:1};
 proj.tracks[track].push(c);sel={track,id:c.id};renderEditor();
}
function renderTimeline(){
 const total=totalDur(),width=Math.max(600,total*pps+80);
 $("ruler").style.width=width+"px";$("lanes").style.width=width+"px";
 let ticks="";const step=pps>70?1:pps>34?2:5;
 for(let s=0;s<=total;s+=step)ticks+=`<span style="left:${52+s*pps}px">${s}s</span>`;
 $("ruler").innerHTML=ticks;
 $("lanes").innerHTML=TRACKS.map(([k,label])=>`<div class="lane">
  <div class="lane-label">${label}</div>
  <div class="lane-track ${k==="text"?"small":""}" data-lane="${k}">
  ${proj.tracks[k].map(c=>`<div class="clip ${k} ${sel&&sel.id===c.id?"sel":""}"
   data-clip="${k}:${c.id}" style="left:${(+c.start||0)*pps}px;width:${Math.max(26,clipDur(c)*pps)}px">
   <span class="handle hl" data-h="l"></span>${esc(c.text||baseName(c.src))}
   <span class="handle hr" data-h="r"></span></div>`).join("")}
  </div></div>`).join("")+
  `<div class="playhead" style="left:${52+playhead*pps}px"></div>`;
 document.querySelectorAll("[data-clip]").forEach(el=>{
  el.onpointerdown=e=>startDrag(e,el)});
 document.querySelectorAll("[data-lane]").forEach(lane=>{
  lane.ondblclick=e=>{const r=lane.getBoundingClientRect();
   playhead=Math.max(0,(e.clientX-r.left)/pps);syncPreview(true);renderTimeline()}});
 $("ed-time").textContent=`${playhead.toFixed(1)} / ${total.toFixed(1)}s`;
 $("ed-seek").value=Math.round(playhead/total*1000);
}
function findClip(){if(!sel)return null;
 return proj.tracks[sel.track].find(c=>c.id===sel.id)}
function startDrag(e,el){
 const[track,id]=el.dataset.clip.split(":");sel={track,id};
 const clip=findClip(),mode=e.target.dataset.h||"move";
 const x0=e.clientX,start0=+clip.start||0,in0=+clip.in||0,out0=+clip.out||0;
 const dur0=clipDur(clip);
 let raf=0;
 const paintDrag=()=>{raf=0;layoutMain();
  document.querySelectorAll("[data-clip]").forEach(node=>{
   const[tr,cid]=node.dataset.clip.split(":");
   const c=proj.tracks[tr].find(x=>x.id===cid);if(!c)return;
   node.style.left=((+c.start||0)*pps)+"px";
   node.style.width=Math.max(26,clipDur(c)*pps)+"px"});
  const total=totalDur();
  $("ed-time").textContent=`${playhead.toFixed(1)} / ${total.toFixed(1)}s`};
 const move=ev=>{const dt=(ev.clientX-x0)/pps;
  if(mode==="move"&&track!=="main")clip.start=Math.max(0,start0+dt);
  else if(mode==="move"&&track==="main"){
   const idx=proj.tracks.main.indexOf(clip);
   const target=start0+dt;let acc=0,newIdx=idx;
   proj.tracks.main.forEach((c,i)=>{if(target>acc+clipDur(c)/2)newIdx=i;acc+=clipDur(c)});
   if(newIdx!==idx){proj.tracks.main.splice(idx,1);
    proj.tracks.main.splice(newIdx,0,clip)}}
  else if(mode==="l"&&clip.text===undefined){
   clip.in=Math.min(out0-.2,Math.max(0,in0+dt*(clip.speed||1)))}
  else if(mode==="r"){
   if(clip.text!==undefined)clip.duration=Math.max(.2,dur0+dt);
   else clip.out=Math.max(in0+.2,out0+dt*(clip.speed||1))}
  if(!raf)raf=requestAnimationFrame(paintDrag)};
 const up=()=>{removeEventListener("pointermove",move);
  removeEventListener("pointerup",up);if(raf)cancelAnimationFrame(raf);
  renderEditor()};
 addEventListener("pointermove",move);addEventListener("pointerup",up);
 document.querySelectorAll("[data-clip]").forEach(n=>
  n.classList.toggle("sel",n===el));
 renderInspector();e.preventDefault();
}
function field(label,inner){return `<label>${label}</label>${inner}`}
function num(k,v,step,min,max){return `<input type="text" inputmode="decimal" data-k="${k}"
 value="${v??""}" step="${step||.1}" min="${min??""}" max="${max??""}">`}
function renderInspector(){
 const c=findClip(),box=$("inspector");
 if(!c){box.innerHTML=`<p style="color:#8e8e93;font-size:12px">点选时间线片段调属性；
 拖动移动、拖边缘裁剪、双击轨道定位播放头。</p>
 ${field(t("subtitles")+" SRT 路径",`<input type="text" id="sub-path" value="${esc(proj.subtitles.path||"")}">`)}
 ${field("字幕大小",num("sub_size",proj.subtitles.size,1,10,40))}
 <label><input type="checkbox" id="loudnorm" ${proj.master.loudnorm?"checked":""} style="width:auto"> 母带响度标准化</label>
 <button class="btn" id="add-text" style="margin-top:12px;width:100%">+ ${t("add_text")}</button>`;
  $("sub-path").onchange=e=>proj.subtitles.path=e.target.value.trim();
  box.querySelector("[data-k=sub_size]").onchange=e=>proj.subtitles.size=+e.target.value||20;
  $("loudnorm").onchange=e=>proj.master.loudnorm=e.target.checked;
  $("add-text").onclick=()=>{const tc={id:uid(),text:"输入文字",start:playhead,
   duration:3,size:56,color:"#ffffff",bg:"#000000",x:.5,y:.85};
   proj.tracks.text.push(tc);sel={track:"text",id:tc.id};renderEditor()};
  return}
 let html=`<b style="font-size:13px">${esc(c.text||baseName(c.src))}</b>`;
 if(c.text!==undefined){
  html+=field("文字",`<textarea data-k="text">${esc(c.text)}</textarea>`)
   +field("开始(s)",num("start",c.start))+field("时长(s)",num("duration",c.duration))
   +field("字号",num("size",c.size,1,16,160))
   +field("颜色",`<input type="text" data-k="color" value="${esc(c.color)}">`)
   +field("横向位置 0-1",num("x",c.x,.05,0,1))+field("纵向位置 0-1",num("y",c.y,.05,0,1));
 }else{
  html+=field("入点(s)",num("in",c.in))+field("出点(s)",num("out",c.out))
   +field("变速",num("speed",c.speed??1,.25,.1,4))
   +field("音量 0-2",num("volume",c.volume??1,.1,0,2))
   +field("淡入(s)",num("fade_in",c.fade_in??0))+field("淡出(s)",num("fade_out",c.fade_out??0));
  if(sel.track==="main"||sel.track==="overlay"){
   html+=field(t("grade"),`<select data-k="grade">${GRADES.map(g=>
    `<option ${g===c.grade?"selected":""}>${g}</option>`).join("")}</select>`)
   +field("亮度 -0.5~0.5",num("brightness",c.brightness??0,.05,-.5,.5))
   +field("对比度",num("contrast",c.contrast??1,.05,.5,2))
   +field("饱和度",num("saturation",c.saturation??1,.05,0,3));
  }
  if(sel.track==="main"){
   html+=field(t("transition")+"（与上一段）",`<select data-k="tr_type">${TRANSITIONS.map(x=>
    `<option ${x===(c.transition||{}).type?"selected":""}>${x}</option>`).join("")}</select>`)
   +field("转场时长(s)",num("tr_dur",(c.transition||{}).duration||.5,.1,0,3));
  }
  if(sel.track==="overlay"){
   html+=field("开始(s)",num("start",c.start))
   +field("缩放 0.1-1",num("scale",c.scale,.02,.1,1))
   +field("横向位置 0-1",num("x",c.x,.02,0,1))
   +field("纵向位置 0-1",num("y",c.y,.02,0,1))
   +field("透明度 0-1",num("opacity",c.opacity,.05,0,1));
  }
  if(sel.track==="music"||sel.track==="voice")
   html+=field("开始(s)",num("start",c.start));
 }
 box.innerHTML=html;
 box.querySelectorAll("[data-k]").forEach(el=>el.onchange=()=>{
  const k=el.dataset.k;let v=el.value;
  if(k==="tr_type"){c.transition=c.transition||{duration:.5};c.transition.type=v}
  else if(k==="tr_dur"){c.transition=c.transition||{type:"fade"};c.transition.duration=+v||0}
  else if(["text","color","grade"].includes(k))c[k]=v;
  else c[k]=parseFloat(v)||0;
  renderTimeline();syncPreview(true)});
}
function syncPreview(seek){
 layoutMain();
 const c=proj.tracks.main.find(x=>playhead>=(+x.start||0)&&
  playhead<(+x.start||0)+clipDur(x))||proj.tracks.main[0];
 const v=$("preview");
 if(c&&c.src){const url="/api/media?path="+encodeURIComponent(c.src);
  if(previewSrc!==url){previewSrc=url;v.src=url;
   v.poster="/api/thumb?path="+encodeURIComponent(c.src)+"&at=1"}
  if(seek||!playing){try{v.currentTime=(+c.in||0)+
   Math.max(0,playhead-(+c.start||0))*(c.speed||1)}catch(e){}}}
 $("preview-texts").innerHTML=proj.tracks.text
  .filter(x=>playhead>=x.start&&playhead<x.start+clipDur(x))
  .map(x=>`<div class="preview-text" style="left:${x.x*100}%;top:${x.y*100}%;
   color:${esc(x.color)};font-size:${Math.max(14,x.size/2.4)}px">${esc(x.text)}</div>`).join("");
 const total=totalDur();
 $("ed-time").textContent=`${playhead.toFixed(1)} / ${total.toFixed(1)}s`;
 $("ed-seek").value=Math.round(playhead/total*1000);
 const ph=document.querySelector(".playhead");
 if(ph)ph.style.left=(52+playhead*pps)+"px";
}
$("ed-play").onclick=()=>{playing=!playing;$("ed-play").textContent=playing?"⏸":"▶";
 const v=$("preview");
 if(playing){syncPreview(true);v.play().catch(()=>{});
  playTimer=setInterval(()=>{playhead+=.1;
   if(playhead>=totalDur()){playhead=0;$("ed-play").click();return}
   const before=previewSrc;syncPreview(false);
   if(previewSrc!==before){syncPreview(true);v.play().catch(()=>{})}},100)}
 else{v.pause();clearInterval(playTimer)}};
$("ed-seek").oninput=e=>{playhead=totalDur()*e.target.value/1000;syncPreview(true);renderTimeline()};
$("ed-zoom").oninput=e=>{pps=+e.target.value;renderTimeline()};
$("ed-aspect").onchange=e=>{const[w,h]=({"16:9":[1920,1080],"9:16":[1080,1920],
 "1:1":[1080,1080],"4:5":[1080,1350],"21:9":[2560,1080]})[e.target.value];
 proj.width=w;proj.height=h;
 $("preview").style.aspectRatio=w+"/"+h};
$("ed-fps").onchange=e=>proj.fps=+e.target.value;
$("ed-name").onchange=e=>proj.name=e.target.value.trim()||"我的成片";
$("bin-add").onclick=async()=>{const path=$("bin-path").value.trim();if(!path)return;
 try{const m=await api("/api/editor/probe",{path});bin.push(m);
 $("bin-path").value="";renderBin()}catch(e){$("ed-status").textContent=e.message}};
async function loadDemo(){try{$("ed-status").textContent=t("working");
 const d=await api("/api/editor/demo",{});proj=d.project;bin=[];
 const seen=new Set();
 for(const k of["main","overlay","music","voice"])for(const c of proj.tracks[k])
  if(c.src&&!seen.has(c.src)){seen.add(c.src);
   try{bin.push(await api("/api/editor/probe",{path:c.src}))}catch(e){}}
 sel={track:"main",id:proj.tracks.main[0].id};playhead=0;
 $("ed-name").value=proj.name;$("ed-status").textContent="示例工程已载入，点导出成片试试";
 renderEditor()}catch(e){$("ed-status").textContent=e.message}}
$("ed-demo").onclick=loadDemo;
$("ed-del").onclick=()=>{const c=findClip();if(!c)return;
 proj.tracks[sel.track]=proj.tracks[sel.track].filter(x=>x.id!==c.id);
 sel=null;renderEditor()};
$("ed-dup").onclick=()=>{const c=findClip();if(!c)return;
 const copy=JSON.parse(JSON.stringify(c));copy.id=uid();
 copy.start=(+copy.start||0)+clipDur(c);
 proj.tracks[sel.track].push(copy);sel={track:sel.track,id:copy.id};renderEditor()};
$("ed-split").onclick=()=>{const c=findClip();
 if(!c||c.text!==undefined)return;
 const at=playhead-(+c.start||0);
 if(at<=.1||at>=clipDur(c)-.1){$("ed-status").textContent="把播放头移到片段中间再分割";return}
 const cut=(+c.in||0)+at*(c.speed||1);
 const right=JSON.parse(JSON.stringify(c));right.id=uid();right.in=cut;
 right.transition={type:"none",duration:.5};c.out=cut;
 const arr=proj.tracks[sel.track];arr.splice(arr.indexOf(c)+1,0,right);
 sel={track:sel.track,id:right.id};renderEditor()};
$("ed-export").onclick=async()=>{
 proj.name=$("ed-name").value.trim()||"我的成片";
 proj.export={crf:+$("ed-quality").value,codec:$("ed-codec").value,preset:"medium"};
 $("ed-progress-wrap").classList.remove("hidden");
 $("ed-status").textContent="渲染中…多轨转场调色混音一次成片";
 try{const d=await api("/api/editor/render",{project:proj});
  const poll=setInterval(async()=>{try{
   const job=await api("/api/editor/job?id="+d.job);
   $("ed-progress").style.width=Math.round(job.progress*100)+"%";
   if(job.done){clearInterval(poll);
    $("ed-status").textContent=job.error?("导出失败："+job.error)
     :("导出完成："+job.out)}}
  catch(e){clearInterval(poll);$("ed-status").textContent=e.message}},700);
 }catch(e){$("ed-status").textContent=e.message}};
async function aiCall(path,extra){
 $("ed-status").textContent="AI 处理中…";
 try{const d=await api(path,Object.assign({project:proj,
  input:$("ai-input").value},extra||{}));
  if(d.project){proj=d.project;sel=null;playhead=0;renderEditor()}
  $("ed-status").textContent=d.message||"完成";
  if(d.result)$("ed-status").textContent+="\n"+d.result;
  if(d.auto_export)$("ed-export").click();
 }catch(e){$("ed-status").textContent=e.message}}
$("ai-auto").onclick=()=>aiCall("/api/editor/ai-auto");
$("ai-sub").onclick=()=>aiCall("/api/editor/ai-subtitle");
$("ai-voice").onclick=()=>aiCall("/api/editor/ai-voice");
$("ai-comic").onclick=()=>aiCall("/api/editor/ai-comic");

// ---------------- 专业绘画：图层 / 笔刷 / AI 生成 / 修图 ----------------
const PT_TOOLS=[["brush","画笔"],["pencil","铅笔"],["marker","马克笔"],
["watercolor","水彩"],["airbrush","喷枪"],["spray","喷溅"],["eraser","橡皮"],
["clone","克隆"],["smudge","涂抹"],["blur_brush","模糊笔"],["fill","填充"],
["eyedropper","取色"],["line","直线"],["rect","矩形"],["ellipse","椭圆"],
["text","文字"],["move","移动图层"],["select","选区"]];
const PT_BLENDS=[["normal","正常"],["multiply","正片叠底"],["screen","滤色"],
["overlay","叠加"],["darken","变暗"],["lighten","变亮"],["soft-light","柔光"],
["hard-light","强光"],["difference","差值"],["color-dodge","颜色减淡"],
["color-burn","颜色加深"],["hue","色相"],["saturation","饱和度"],
["color","颜色"],["luminosity","明度"]];
const PT_STYLES=[["none","无风格"],["anime","动漫"],["photo","写实照片"],
["ink","水墨"],["oil","油画"],["watercolor","水彩"],["cyberpunk","赛博朋克"],
["pixel","像素"],["comic","漫画"],["3d","3D渲染"]];
const PT_FILTERS=[["blur","模糊"],["sharpen","锐化"],["grayscale","黑白"],
["sepia","复古"],["invert","反相"],["posterize","色调分离"],
["pixelate","像素化"],["vignette","暗角"],["denoise","降噪"],
["temperature","暖色温"],["edges","素描边缘"],["emboss","浮雕"],
["oil","油画感"]];
const PT_PRESETS=[["1024×1024",1024,1024],["1920×1080 横屏",1920,1080],
["1080×1920 竖屏",1080,1920],["1080×1350 小红书",1080,1350],
["2048×2048 高清",2048,2048],["800×600",800,600]];
const PT_SWATCHES=["#000000","#434343","#8e8e93","#ffffff","#ff3b30","#ff9500",
"#ffcc00","#34c759","#00c7be","#0071e3","#5856d6","#af52de","#ff2d55",
"#a2845e","#7d4aff","#0a5cff","#248a3d","#b25e09","#ffd60a","#64d2ff",
"#bf5af2","#ff6482","#30d158","#ac8e68"];
let paint={w:1024,h:1024,layers:[],active:null,tool:"brush",color:"#1d1d1f",
bg:"#ffffff",size:18,opacity:1,hardness:.85,spacing:.12,smooth:.35,
history:[],future:[],aiMode:"txt2img",maskMode:false,sel:null,cloneSrc:null,
zoom:1,recent:[]};
let ptDrawing=null,ptSmoothPt=null,ptLastStamp=null;
function ptStatus(msg){$("pt-status").textContent=msg}
function ptLayerCanvas(){const c=document.createElement("canvas");
 c.width=paint.w;c.height=paint.h;return c}
function ptNewLayer(name,fill){const canvas=ptLayerCanvas();
 if(fill){const x=canvas.getContext("2d");x.fillStyle=fill;
  x.fillRect(0,0,paint.w,paint.h)}
 return{id:uid(),name:name||("图层 "+(paint.layers.length+1)),canvas,
  visible:true,locked:false,opacity:1,blend:"normal",x:0,y:0,scale:1}}
function ptActive(){return paint.layers.find(l=>l.id===paint.active)||paint.layers[paint.layers.length-1]}
function ptSnapshot(){return{w:paint.w,h:paint.h,active:paint.active,
 layers:paint.layers.map(l=>({id:l.id,name:l.name,visible:l.visible,
  locked:l.locked,opacity:l.opacity,blend:l.blend,x:l.x,y:l.y,scale:l.scale,
  data:l.canvas.toDataURL("image/png")}))}}
async function ptRestore(snap){paint.w=snap.w;paint.h=snap.h;paint.layers=[];
 for(const l of snap.layers){const layer=Object.assign({},l,{canvas:ptLayerCanvas()});
  delete layer.data;paint.layers.push(layer);
  if(l.data)await ptDrawData(layer,l.data)}
 paint.active=snap.active;ptClearMask();renderPainter()}
function ptPushHistory(){ptInvalidateThumbs();paint.history.push(ptSnapshot());
 if(paint.history.length>30)paint.history.shift();paint.future=[]}
function ptDrawData(layer,data){return new Promise(res=>{const img=new Image();
 img.onload=()=>{layer.canvas.getContext("2d").drawImage(img,0,0);res()};
 img.onerror=()=>res();img.src=data})}
function ptComposite(){const out=document.createElement("canvas");
 out.width=paint.w;out.height=paint.h;const x=out.getContext("2d");
 for(const l of paint.layers){if(!l.visible)continue;
  x.globalAlpha=l.opacity;
  x.globalCompositeOperation=l.blend==="normal"?"source-over":l.blend;
  x.drawImage(l.canvas,l.x,l.y,paint.w*l.scale,paint.h*l.scale)}
 x.globalAlpha=1;x.globalCompositeOperation="source-over";return out}
function ptStageSize(){const wrap=$("pt-stage").parentElement;
 const avail=Math.min(wrap.clientWidth-28,860);
 const w=Math.max(220,avail*paint.zoom);
 $("pt-stage").style.width=w+"px";
 $("pt-stage").style.aspectRatio=paint.w+"/"+paint.h}
function renderPainter(){
 $("pt-title").textContent=t("painter");
 if(!paint.layers.length){paint.layers=[ptNewLayer("背景","#ffffff"),
  ptNewLayer("图层 1")];paint.active=paint.layers[1].id}
 $("pt-tools").innerHTML=PT_TOOLS.map(([k,n])=>
  `<button class="btn ${paint.tool===k?"on":""}" data-pt-tool="${k}">${n}</button>`).join("");
 document.querySelectorAll("[data-pt-tool]").forEach(b=>b.onclick=()=>{
  paint.tool=b.dataset.ptTool;
  document.querySelectorAll("[data-pt-tool]").forEach(n=>
   n.classList.toggle("on",n===b))});
 $("pt-swatches").innerHTML=PT_SWATCHES.concat(paint.recent).map(c=>
  `<button class="swatch" data-color="${c}" style="background:${c}" title="${c}"></button>`).join("");
 document.querySelectorAll("[data-color]").forEach(b=>b.onclick=()=>ptSetColor(b.dataset.color));
 $("pt-preset").innerHTML=PT_PRESETS.map(([n,w,h],i)=>
  `<option value="${i}">${n}</option>`).join("");
 $("pt-blend").innerHTML=PT_BLENDS.map(([k,n])=>`<option value="${k}">${n}</option>`).join("");
 $("pt-style").innerHTML=PT_STYLES.map(([k,n])=>`<option value="${k}">${n}</option>`).join("");
 $("pt-filters").innerHTML=PT_FILTERS.map(([k,n])=>
  `<button class="btn" data-filter="${k}">${n}</button>`).join("");
 document.querySelectorAll("[data-filter]").forEach(b=>b.onclick=()=>ptApplyFilter(b.dataset.filter));
 const eng=state?state.engines:{};
 $("pt-engine").textContent=(eng.comfyui||eng.sdwebui)
  ?"AI 引擎已连接："+(eng.sdwebui?"Stable Diffusion WebUI":"ComfyUI")
  :"AI 生成需本机 ComfyUI 或 SD WebUI；绘画/图层/修图无需引擎即可用。";
 ptSyncControls();ptRenderLayers();ptStageSize();
 const mask=$("pt-mask"),temp=$("pt-temp");
 [mask,temp].forEach(c=>{if(c.width!==paint.w){c.width=paint.w;c.height=paint.h}});
}
function ptSyncControls(){
 $("pt-color").value=paint.color;$("pt-hex").value=paint.color;
 $("pt-size").value=paint.size;$("pt-size-v").textContent=paint.size+"px";
 $("pt-opacity").value=paint.opacity*100;
 $("pt-opacity-v").textContent=Math.round(paint.opacity*100)+"%";
 $("pt-hard").value=paint.hardness*100;
 $("pt-hard-v").textContent=Math.round(paint.hardness*100)+"%";
 $("pt-spacing").value=paint.spacing*100;
 $("pt-spacing-v").textContent=Math.round(paint.spacing*100)+"%";
 $("pt-smooth").value=paint.smooth*100;
 $("pt-smooth-v").textContent=Math.round(paint.smooth*100)+"%";
 $("pt-steps-v").textContent=$("pt-steps").value;
 $("pt-cfg-v").textContent=$("pt-cfg").value;
 $("pt-denoise-v").textContent=$("pt-denoise").value+"%";
 const l=ptActive();
 if(l){$("pt-lopacity").value=l.opacity*100;
  $("pt-lopacity-v").textContent=Math.round(l.opacity*100)+"%";
  $("pt-blend").value=l.blend;$("pt-lscale").value=l.scale*100;
  $("pt-lscale-v").textContent=Math.round(l.scale*100)+"%"}
 $("pt-mask-toggle").classList.toggle("on",paint.maskMode);
 document.querySelectorAll("#pt-ai-mode .btn").forEach(b=>
  b.classList.toggle("on",b.dataset.mode===paint.aiMode));
}
function ptThumb(l){if(l._thumb)return l._thumb;
 const c=document.createElement("canvas");c.width=88;c.height=88;
 const x=c.getContext("2d");x.fillStyle="#8e8e93";x.fillRect(0,0,88,88);
 const sc=Math.min(88/paint.w,88/paint.h);
 x.drawImage(l.canvas,(88-paint.w*sc)/2,(88-paint.h*sc)/2,paint.w*sc,paint.h*sc);
 l._thumb=c.toDataURL("image/jpeg",.72);return l._thumb}
function ptInvalidateThumbs(){paint.layers.forEach(l=>delete l._thumb)}
function ptRenderLayers(){
 const host=$("pt-layers-host");host.innerHTML="";
 paint.layers.forEach((l,i)=>{l.canvas.style.zIndex=i+1;
  l.canvas.style.display=l.visible?"block":"none";
  l.canvas.style.opacity=l.opacity;
  l.canvas.style.mixBlendMode=l.blend==="normal"?"normal":l.blend;
  l.canvas.style.transform=`translate(${l.x/paint.w*100}%,${l.y/paint.h*100}%) scale(${l.scale})`;
  host.appendChild(l.canvas)});
 $("pt-layer-list").innerHTML=paint.layers.slice().reverse().map(l=>
  `<div class="layer-item ${l.id===paint.active?"sel":""}" data-layer="${l.id}">
   <img src="${ptThumb(l)}" alt="">
   <span class="nm">${esc(l.name)}</span>
   <button class="mini" data-eye="${l.id}" title="显示/隐藏">${l.visible?"👁":"—"}</button>
   <button class="mini" data-lock="${l.id}" title="锁定">${l.locked?"🔒":"○"}</button>
  </div>`).join("");
 document.querySelectorAll("[data-layer]").forEach(el=>el.onclick=e=>{
  if(e.target.dataset.eye||e.target.dataset.lock)return;
  paint.active=el.dataset.layer;
  document.querySelectorAll("[data-layer]").forEach(n=>
   n.classList.toggle("sel",n===el));ptSyncControls()});
 document.querySelectorAll("[data-eye]").forEach(b=>b.onclick=()=>{
  const l=paint.layers.find(x=>x.id===b.dataset.eye);l.visible=!l.visible;
  l.canvas.style.display=l.visible?"block":"none";
  b.textContent=l.visible?"👁":"—"});
 document.querySelectorAll("[data-lock]").forEach(b=>b.onclick=()=>{
  const l=paint.layers.find(x=>x.id===b.dataset.lock);l.locked=!l.locked;
  b.textContent=l.locked?"🔒":"○"});
 ptSyncControls();
}
function ptSetColor(c){paint.color=c;
 if(!paint.recent.includes(c)){paint.recent.unshift(c);paint.recent=paint.recent.slice(0,8)}
 ptSyncControls()}
function ptPoint(e){const r=$("pt-stage").getBoundingClientRect();
 return{x:(e.clientX-r.left)/r.width*paint.w,
        y:(e.clientY-r.top)/r.height*paint.h,
        pressure:e.pressure&&e.pressure>0?e.pressure:1}}
function ptLayerPoint(p,l){return{x:(p.x-l.x)/l.scale,y:(p.y-l.y)/l.scale}}
function ptStamp(ctx,p,pressure){
 const size=Math.max(1,paint.size*(paint.tool==="pencil"?.45:1)*
  (0.35+0.65*pressure));
 const alpha=paint.opacity*(paint.tool==="watercolor"?.28:
  paint.tool==="marker"?.45:paint.tool==="airbrush"?.16:1);
 ctx.save();
 if(paint.tool==="eraser")ctx.globalCompositeOperation="destination-out";
 else if(paint.tool==="watercolor")ctx.globalCompositeOperation="multiply";
 ctx.globalAlpha=alpha;
 if(paint.tool==="spray"||paint.tool==="airbrush"){
  ctx.fillStyle=paint.color;const n=paint.tool==="spray"?26:14;
  for(let i=0;i<n;i++){const a=Math.random()*Math.PI*2,
   d=Math.sqrt(Math.random())*size/2;
   ctx.beginPath();ctx.arc(p.x+Math.cos(a)*d,p.y+Math.sin(a)*d,
    Math.max(.6,size*.035),0,7);ctx.fill()}
 }else if(paint.tool==="clone"&&paint.cloneSrc){
  const l=ptActive(),off=paint.cloneOff||{x:0,y:0};
  ctx.beginPath();ctx.arc(p.x,p.y,size/2,0,7);ctx.clip();
  ctx.drawImage(l.canvas,off.x,off.y);
 }else if(paint.tool==="smudge"||paint.tool==="blur_brush"){
  const l=ptActive();ctx.beginPath();ctx.arc(p.x,p.y,size/2,0,7);ctx.clip();
  ctx.globalAlpha=paint.opacity*.45;
  if(paint.tool==="blur_brush")ctx.filter=`blur(${Math.max(1,size/10)}px)`;
  const d=paint.smudgeDir||{x:2,y:0};
  ctx.drawImage(l.canvas,d.x,d.y);ctx.filter="none";
 }else{
  const g=ctx.createRadialGradient(p.x,p.y,0,p.x,p.y,size/2);
  const hard=Math.max(.02,paint.hardness);
  g.addColorStop(0,paint.color);g.addColorStop(hard,paint.color);
  g.addColorStop(1,paint.color+"00");ctx.fillStyle=g;
  ctx.beginPath();ctx.arc(p.x,p.y,size/2,0,7);ctx.fill();
  if(paint.tool==="pencil"){ctx.globalAlpha=alpha*.7;ctx.fillStyle=paint.color;
   for(let i=0;i<6;i++){ctx.fillRect(p.x+(Math.random()-.5)*size*.7,
    p.y+(Math.random()-.5)*size*.7,1.4,1.4)}}
 }
 ctx.restore();
}
function ptStrokeTo(ctx,p,pressure){
 if(!ptLastStamp){ptStamp(ctx,p,pressure);ptLastStamp=p;return}
 const dist=Math.hypot(p.x-ptLastStamp.x,p.y-ptLastStamp.y);
 const step=Math.max(1,paint.size*paint.spacing);
 if(dist<step)return;
 const n=Math.floor(dist/step);
 for(let i=1;i<=n;i++){const q={x:ptLastStamp.x+(p.x-ptLastStamp.x)*i/n,
  y:ptLastStamp.y+(p.y-ptLastStamp.y)*i/n};ptStamp(ctx,q,pressure)}
 ptLastStamp=p;
}
function ptFloodFill(layer,start){
 const ctx=layer.canvas.getContext("2d");
 const img=ctx.getImageData(0,0,paint.w,paint.h),d=img.data;
 const sx=Math.floor(start.x),sy=Math.floor(start.y);
 if(sx<0||sy<0||sx>=paint.w||sy>=paint.h)return;
 const idx=(sy*paint.w+sx)*4,target=[d[idx],d[idx+1],d[idx+2],d[idx+3]];
 const hex=paint.color.replace("#","");
 const fill=[parseInt(hex.slice(0,2),16),parseInt(hex.slice(2,4),16),
  parseInt(hex.slice(4,6),16),Math.round(paint.opacity*255)];
 if(target.every((v,i)=>Math.abs(v-fill[i])<4))return;
 const tol=42,seen=new Uint8Array(paint.w*paint.h),stack=[[sx,sy]];
 const match=i=>Math.abs(d[i]-target[0])<=tol&&Math.abs(d[i+1]-target[1])<=tol
  &&Math.abs(d[i+2]-target[2])<=tol&&Math.abs(d[i+3]-target[3])<=tol;
 while(stack.length){const[x,y]=stack.pop();
  if(x<0||y<0||x>=paint.w||y>=paint.h)continue;
  const pos=y*paint.w+x;if(seen[pos])continue;seen[pos]=1;
  const i=pos*4;if(!match(i))continue;
  d[i]=fill[0];d[i+1]=fill[1];d[i+2]=fill[2];d[i+3]=fill[3];
  stack.push([x+1,y],[x-1,y],[x,y+1],[x,y-1])}
 ctx.putImageData(img,0,0);
}
function ptPickColor(p){const c=ptComposite().getContext("2d");
 const d=c.getImageData(Math.max(0,Math.min(paint.w-1,Math.floor(p.x))),
  Math.max(0,Math.min(paint.h-1,Math.floor(p.y))),1,1).data;
 const hex="#"+[d[0],d[1],d[2]].map(v=>v.toString(16).padStart(2,"0")).join("");
 ptSetColor(hex);ptStatus("已取色 "+hex)}
function ptClearMask(){const m=$("pt-mask");if(m.width)
 m.getContext("2d").clearRect(0,0,m.width,m.height)}
function ptMaskData(){const src=$("pt-mask"),out=document.createElement("canvas");
 out.width=paint.w;out.height=paint.h;const x=out.getContext("2d");
 x.fillStyle="#000";x.fillRect(0,0,paint.w,paint.h);
 const img=src.getContext("2d").getImageData(0,0,paint.w,paint.h);
 const o=x.getImageData(0,0,paint.w,paint.h);
 for(let i=0;i<img.data.length;i+=4){if(img.data[i+3]>10){
  o.data[i]=o.data[i+1]=o.data[i+2]=255;o.data[i+3]=255}}
 x.putImageData(o,0,0);return out.toDataURL("image/png")}
$("pt-overlay").addEventListener("pointerdown",e=>{
 const p=ptPoint(e),l=ptActive();if(!l)return;
 e.target.setPointerCapture(e.pointerId);
 if(paint.maskMode){ptPushHistory();ptDrawing={kind:"mask"};
  ptLastStamp=null;const ctx=$("pt-mask").getContext("2d");
  const old=paint.color;paint.color="#ff2d55";ptStrokeTo(ctx,p,p.pressure);
  paint.color=old;return}
 if(paint.tool==="eyedropper"){ptPickColor(p);return}
 if(l.locked){ptStatus("图层已锁定，先解锁");return}
 if(paint.tool==="clone"&&e.altKey){paint.cloneSrc=p;
  paint.cloneOff={x:0,y:0};ptStatus("克隆源点已设，开始涂抹复制");return}
 ptPushHistory();
 const lp=ptLayerPoint(p,l);
 if(paint.tool==="fill"){ptFloodFill(l,lp);renderPainter();return}
 if(paint.tool==="text"){const ctx=l.canvas.getContext("2d");
  ctx.save();ctx.globalAlpha=paint.opacity;ctx.fillStyle=paint.color;
  ctx.font=`600 ${Math.max(12,paint.size*2)}px system-ui,"Microsoft YaHei",sans-serif`;
  ctx.fillText($("pt-text").value||"文字",lp.x,lp.y);ctx.restore();
  renderPainter();return}
 ptDrawing={kind:paint.tool,start:p,layerStart:lp,layer:l,
  origX:l.x,origY:l.y};
 ptSmoothPt=lp;ptLastStamp=null;
 if(paint.tool==="clone"&&paint.cloneSrc)
  paint.cloneOff={x:paint.cloneSrc.x-p.x,y:paint.cloneSrc.y-p.y};
 if(!["line","rect","ellipse","move","select"].includes(paint.tool))
  ptStrokeTo(l.canvas.getContext("2d"),lp,p.pressure);
});
$("pt-overlay").addEventListener("pointermove",e=>{
 const p=ptPoint(e);
 $("pt-pos").textContent=`${Math.round(p.x)}, ${Math.round(p.y)} · ${paint.w}×${paint.h}`;
 const cur=$("pt-cursor"),r=$("pt-stage").getBoundingClientRect();
 const d=paint.size/paint.w*r.width;
 cur.style.display="block";cur.style.width=d+"px";cur.style.height=d+"px";
 cur.style.left=(p.x/paint.w*r.width)+"px";cur.style.top=(p.y/paint.h*r.height)+"px";
 if(!ptDrawing)return;
 if(ptDrawing.kind==="mask"){const ctx=$("pt-mask").getContext("2d");
  const old=paint.color;paint.color="#ff2d55";ptStrokeTo(ctx,p,p.pressure);
  paint.color=old;return}
 const l=ptDrawing.layer,lp=ptLayerPoint(p,l);
 if(ptDrawing.kind==="move"){l.x=ptDrawing.origX+(p.x-ptDrawing.start.x);
  l.y=ptDrawing.origY+(p.y-ptDrawing.start.y);ptRenderLayers();return}
 if(["line","rect","ellipse","select"].includes(ptDrawing.kind)){
  const t=$("pt-temp"),ctx=t.getContext("2d");
  ctx.clearRect(0,0,paint.w,paint.h);ctx.save();
  ctx.strokeStyle=paint.tool==="select"?"#ffffff":paint.color;
  ctx.lineWidth=Math.max(1,paint.size/3);ctx.globalAlpha=paint.opacity;
  const a=ptDrawing.start;
  if(ptDrawing.kind==="line"){ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(p.x,p.y);ctx.stroke()}
  else if(ptDrawing.kind==="ellipse"){ctx.beginPath();
   ctx.ellipse((a.x+p.x)/2,(a.y+p.y)/2,Math.abs(p.x-a.x)/2,Math.abs(p.y-a.y)/2,0,0,7);ctx.stroke()}
  else ctx.strokeRect(a.x,a.y,p.x-a.x,p.y-a.y);
  ctx.restore();ptDrawing.end=p;return}
 const k=1-paint.smooth;
 ptSmoothPt={x:ptSmoothPt.x+(lp.x-ptSmoothPt.x)*k,
             y:ptSmoothPt.y+(lp.y-ptSmoothPt.y)*k};
 paint.smudgeDir={x:(lp.x-ptSmoothPt.x)*.3,y:(lp.y-ptSmoothPt.y)*.3};
 ptStrokeTo(l.canvas.getContext("2d"),ptSmoothPt,p.pressure);
});
function ptPointerUp(e){
 if(!ptDrawing)return;
 const d=ptDrawing;ptDrawing=null;ptLastStamp=null;
 if(["line","rect","ellipse"].includes(d.kind)&&d.end){
  const l=d.layer,ctx=l.canvas.getContext("2d"),a=d.layerStart,
   b=ptLayerPoint(d.end,l);
  ctx.save();ctx.strokeStyle=paint.color;ctx.globalAlpha=paint.opacity;
  ctx.lineWidth=Math.max(1,paint.size/3);ctx.lineCap="round";
  if(d.kind==="line"){ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y);ctx.stroke()}
  else if(d.kind==="ellipse"){ctx.beginPath();
   ctx.ellipse((a.x+b.x)/2,(a.y+b.y)/2,Math.abs(b.x-a.x)/2,Math.abs(b.y-a.y)/2,0,0,7);ctx.stroke()}
  else ctx.strokeRect(a.x,a.y,b.x-a.x,b.y-a.y);
  ctx.restore();
 }
 if(d.kind==="select"&&d.end){
  paint.sel={x:Math.min(d.start.x,d.end.x),y:Math.min(d.start.y,d.end.y),
   w:Math.abs(d.end.x-d.start.x),h:Math.abs(d.end.y-d.start.y)};
  const sel=$("pt-sel"),r=$("pt-stage").getBoundingClientRect();
  sel.style.display="block";
  sel.style.left=paint.sel.x/paint.w*r.width+"px";
  sel.style.top=paint.sel.y/paint.h*r.height+"px";
  sel.style.width=paint.sel.w/paint.w*r.width+"px";
  sel.style.height=paint.sel.h/paint.h*r.height+"px";
  ptStatus("已选区，可填充/删除/裁剪到选区");
 }
 const t=$("pt-temp");t.getContext("2d").clearRect(0,0,t.width,t.height);
 renderPainter();
}
$("pt-overlay").addEventListener("pointerup",ptPointerUp);
$("pt-overlay").addEventListener("pointerleave",()=>{$("pt-cursor").style.display="none"});
$("pt-stage").addEventListener("dragover",e=>e.preventDefault());
$("pt-stage").addEventListener("drop",e=>{e.preventDefault();
 const f=e.dataTransfer.files[0];if(f)ptImportFile(f)});
function ptImportFile(file){const url=URL.createObjectURL(file);const img=new Image();
 img.onload=()=>{ptPushHistory();const l=ptNewLayer(file.name.replace(/\.[^.]+$/,""));
  const s=Math.min(paint.w/img.width,paint.h/img.height,1);
  l.canvas.getContext("2d").drawImage(img,(paint.w-img.width*s)/2,
   (paint.h-img.height*s)/2,img.width*s,img.height*s);
  paint.layers.push(l);paint.active=l.id;URL.revokeObjectURL(url);
  renderPainter();ptStatus("已导入为新图层："+file.name)};
 img.src=url}
$("pt-import").onchange=e=>{if(e.target.files[0])ptImportFile(e.target.files[0])};
$("pt-color").oninput=e=>ptSetColor(e.target.value);
$("pt-hex").onchange=e=>{let v=e.target.value.trim();
 if(!v.startsWith("#"))v="#"+v;if(/^#[0-9a-fA-F]{6}$/.test(v))ptSetColor(v)};
$("pt-pick-bg").onclick=()=>{const old=paint.color;ptSetColor(paint.bg);
 paint.bg=old;ptStatus("前景/背景已交换")};
[["pt-size","size",v=>+v],["pt-opacity","opacity",v=>v/100],
 ["pt-hard","hardness",v=>v/100],["pt-spacing","spacing",v=>v/100],
 ["pt-smooth","smooth",v=>v/100]].forEach(([id,key,fn])=>{
 $(id).oninput=e=>{paint[key]=fn(e.target.value);ptSyncControls()}});
["pt-steps","pt-cfg","pt-denoise"].forEach(id=>$(id).oninput=ptSyncControls);
$("pt-zoom").oninput=e=>{paint.zoom=e.target.value/100;ptStageSize()};
$("pt-lopacity").oninput=e=>{const l=ptActive();if(l){l.opacity=e.target.value/100;ptRenderLayers()}};
$("pt-blend").onchange=e=>{const l=ptActive();if(l){l.blend=e.target.value;ptRenderLayers()}};
$("pt-lscale").oninput=e=>{const l=ptActive();if(l){l.scale=e.target.value/100;ptRenderLayers()}};
$("pt-new").onclick=()=>{const[,w,h]=PT_PRESETS[+$("pt-preset").value];
 if(paint.layers.length&&!confirm("新建画布会清空当前画作，继续？"))return;
 paint.w=w;paint.h=h;paint.layers=[ptNewLayer("背景","#ffffff"),ptNewLayer("图层 1")];
 paint.active=paint.layers[1].id;paint.history=[];paint.future=[];paint.sel=null;
 $("pt-sel").style.display="none";ptClearMask();renderPainter();
 ptStatus(`新画布 ${w}×${h}`)};
async function loadPaintDemo(){try{ptStatus("载入示例画…");
 const d=await api("/api/painter/demo",{width:1024,height:1024});
 await ptLoadProject(d.project);ptStatus("示例画已载入：4 个图层，随便改、加笔刷或 AI 重绘");
 }catch(e){ptStatus(e.message)}}
$("pt-demo").onclick=loadPaintDemo;
async function ptLoadProject(proj){paint.w=proj.width;paint.h=proj.height;
 paint.layers=[];
 for(const l of proj.layers){const layer=ptNewLayer(l.name);
  Object.assign(layer,{visible:l.visible!==false,locked:!!l.locked,
   opacity:l.opacity??1,blend:l.blend||"normal",x:l.x||0,y:l.y||0,
   scale:l.scale||1});
  if(l.data)await ptDrawData(layer,l.data);
  else if(l.fill){const x=layer.canvas.getContext("2d");
   x.fillStyle=l.fill;x.fillRect(0,0,paint.w,paint.h)}
  paint.layers.push(layer)}
 paint.active=paint.layers[paint.layers.length-1].id;
 paint.history=[];paint.future=[];$("pt-name").value=proj.name||"我的画作";
 ptClearMask();renderPainter()}
$("pt-layer-add").onclick=()=>{ptPushHistory();const l=ptNewLayer();
 paint.layers.push(l);paint.active=l.id;renderPainter()};
$("pt-layer-dup").onclick=()=>{const l=ptActive();if(!l)return;ptPushHistory();
 const c=ptNewLayer(l.name+" 副本");Object.assign(c,{visible:l.visible,
  opacity:l.opacity,blend:l.blend,x:l.x+16,y:l.y+16,scale:l.scale});
 c.canvas.getContext("2d").drawImage(l.canvas,0,0);
 paint.layers.splice(paint.layers.indexOf(l)+1,0,c);paint.active=c.id;renderPainter()};
$("pt-layer-del").onclick=()=>{if(paint.layers.length<=1)return;ptPushHistory();
 paint.layers=paint.layers.filter(l=>l.id!==paint.active);
 paint.active=paint.layers[paint.layers.length-1].id;renderPainter()};
function ptMoveLayer(dir){const i=paint.layers.findIndex(l=>l.id===paint.active);
 const j=i+dir;if(i<0||j<0||j>=paint.layers.length)return;ptPushHistory();
 [paint.layers[i],paint.layers[j]]=[paint.layers[j],paint.layers[i]];renderPainter()}
$("pt-layer-up").onclick=()=>ptMoveLayer(1);
$("pt-layer-down").onclick=()=>ptMoveLayer(-1);
$("pt-layer-merge").onclick=()=>{const i=paint.layers.findIndex(l=>l.id===paint.active);
 if(i<=0){ptStatus("最底层不能向下合并");return}ptPushHistory();
 const top=paint.layers[i],below=paint.layers[i-1];
 const x=below.canvas.getContext("2d");x.save();x.globalAlpha=top.opacity;
 x.globalCompositeOperation=top.blend==="normal"?"source-over":top.blend;
 x.drawImage(top.canvas,top.x-below.x,top.y-below.y,
  paint.w*top.scale,paint.h*top.scale);x.restore();
 paint.layers.splice(i,1);paint.active=below.id;renderPainter()};
$("pt-layer-clear").onclick=()=>{const l=ptActive();if(!l||l.locked)return;
 ptPushHistory();l.canvas.getContext("2d").clearRect(0,0,paint.w,paint.h);renderPainter()};
$("pt-undo").onclick=async()=>{if(!paint.history.length)return;
 paint.future.push(ptSnapshot());await ptRestore(paint.history.pop())};
$("pt-redo").onclick=async()=>{if(!paint.future.length)return;
 paint.history.push(ptSnapshot());await ptRestore(paint.future.pop())};
function ptDownload(url,name){const a=document.createElement("a");
 a.href=url;a.download=name;a.click()}
$("pt-export").onclick=()=>{const fmt=$("pt-format").value;
 const ext=fmt.split("/")[1].replace("jpeg","jpg");
 ptDownload(ptComposite().toDataURL(fmt,.92),
  ($("pt-name").value.trim()||"painting")+"."+ext);
 ptStatus("已导出 "+ext.toUpperCase()+"（图层已合成）")};
$("pt-save").onclick=()=>{const snap=ptSnapshot();
 snap.name=$("pt-name").value.trim()||"我的画作";
 const blob=new Blob([JSON.stringify(snap)],{type:"application/json"});
 ptDownload(URL.createObjectURL(blob),snap.name+".paint.json");
 ptStatus("工程已保存（含全部图层）")};
$("pt-open").onchange=e=>{const f=e.target.files[0];if(!f)return;
 f.text().then(async txt=>{await ptLoadProject(JSON.parse(txt));
  ptStatus("工程已打开："+f.name)}).catch(err=>ptStatus("打开失败："+err.message))};
document.querySelectorAll("#pt-ai-mode .btn").forEach(b=>b.onclick=()=>{
 paint.aiMode=b.dataset.mode;ptSyncControls();
 if(paint.aiMode==="inpaint")ptStatus("局部重绘：点「涂抹蒙版」涂要重绘的区域")});
$("pt-mask-toggle").onclick=()=>{paint.maskMode=!paint.maskMode;ptSyncControls();
 ptStatus(paint.maskMode?"蒙版模式：涂抹要 AI 重绘的区域":"已退出蒙版模式")};
$("pt-mask-clear").onclick=()=>{ptClearMask();ptStatus("蒙版已清除")};
$("pt-prompt-opt").onclick=async()=>{try{
 const d=await api("/api/optimize",{prompt:$("pt-prompt").value,tool:"text2image"});
 $("pt-prompt").value=d.prompt;ptStatus("提示词已优化（结合你的记忆偏好）")}
 catch(e){ptStatus(e.message)}};
$("pt-ai-run").onclick=async()=>{
 const prompt=$("pt-prompt").value.trim();
 if(!prompt){ptStatus("先写画面描述");return}
 ptStatus("AI 生成中…（本地引擎出图，视模型大小需时）");
 try{const d=await api("/api/painter/ai",{prompt,mode:paint.aiMode,
   negative:$("pt-negative").value,style:$("pt-style").value,
   width:paint.w,height:paint.h,steps:+$("pt-steps").value,
   cfg:+$("pt-cfg").value,seed:parseInt($("pt-seed").value)||-1,
   denoise:$("pt-denoise").value/100,
   init_image:paint.aiMode==="txt2img"?"":ptComposite().toDataURL("image/png"),
   mask:paint.aiMode==="inpaint"?ptMaskData():""});
  ptPushHistory();const l=ptNewLayer("AI 生成");
  await ptDrawData(l,d.image);paint.layers.push(l);paint.active=l.id;
  renderPainter();ptStatus("AI 已生成到新图层（"+d.engine+"），不满意可撤销或再生成");
 }catch(e){ptStatus(e.message)}};
async function ptApplyFilter(name,params){
 const l=ptActive();if(!l||l.locked){ptStatus("图层已锁定");return}
 ptStatus("修图处理中…");
 try{const d=await api("/api/painter/filter",{image:l.canvas.toDataURL("image/png"),
   filter:name,params:params||{}});
  ptPushHistory();l.canvas.getContext("2d").clearRect(0,0,paint.w,paint.h);
  await ptDrawData(l,d.image);renderPainter();ptStatus("已应用："+name);
 }catch(e){ptStatus(e.message)}}
$("pt-adjust").onclick=()=>ptApplyFilter("adjust",
 {brightness:$("pt-adj-b").value/100,contrast:$("pt-adj-c").value/100,
  saturation:$("pt-adj-s").value/100}).then(()=>{
  const hue=+$("pt-adj-h").value;
  if(hue)ptApplyFilter("hue",{degrees:hue})});
function ptTransform(fn){const l=ptActive();if(!l||l.locked)return;ptPushHistory();
 const copy=document.createElement("canvas");copy.width=paint.w;copy.height=paint.h;
 copy.getContext("2d").drawImage(l.canvas,0,0);
 const x=l.canvas.getContext("2d");x.clearRect(0,0,paint.w,paint.h);
 x.save();fn(x);x.drawImage(copy,0,0);x.restore();renderPainter()}
$("pt-flip-h").onclick=()=>ptTransform(x=>{x.translate(paint.w,0);x.scale(-1,1)});
$("pt-flip-v").onclick=()=>ptTransform(x=>{x.translate(0,paint.h);x.scale(1,-1)});
$("pt-rotate").onclick=()=>ptTransform(x=>{x.translate(paint.w/2,paint.h/2);
 x.rotate(Math.PI/2);x.translate(-paint.w/2,-paint.h/2)});
$("pt-crop-sel").onclick=async()=>{if(!paint.sel){ptStatus("先用选区工具框选区域");return}
 ptPushHistory();const s=paint.sel;
 for(const l of paint.layers){const copy=document.createElement("canvas");
  copy.width=paint.w;copy.height=paint.h;
  copy.getContext("2d").drawImage(l.canvas,0,0);
  l.canvas.width=Math.round(s.w);l.canvas.height=Math.round(s.h);
  l.canvas.getContext("2d").drawImage(copy,-s.x-l.x,-s.y-l.y);l.x=0;l.y=0;l.scale=1}
 paint.w=Math.round(s.w);paint.h=Math.round(s.h);paint.sel=null;
 $("pt-sel").style.display="none";renderPainter();ptStatus("已裁剪到选区")};
$("pt-upscale").onclick=async()=>{ptStatus("放大中…");
 try{const d=await api("/api/painter/resize",
  {image:ptComposite().toDataURL("image/png"),scale:2});
  ptDownload(d.image,($("pt-name").value.trim()||"painting")+"-2x.png");
  ptStatus("已导出 2 倍放大图（高质量插值；AI 超分需 Real-ESRGAN）");
 }catch(e){ptStatus(e.message)}};
document.addEventListener("keydown",e=>{
 if($("view-painter").classList.contains("hidden"))return;
 if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==="z"){
  e.preventDefault();(e.shiftKey?$("pt-redo"):$("pt-undo")).click()}
 if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==="s"){
  e.preventDefault();$("pt-save").click()}
});

setInterval(()=>fetch(API_BASE+"/api/ping").catch(()=>{}),4000);
if("serviceWorker" in navigator){navigator.serviceWorker.register("/sw.js").catch(()=>{})}
let installPrompt=null;
window.addEventListener("beforeinstallprompt",e=>{e.preventDefault();
 installPrompt=e;$("install-app").classList.remove("hidden")});
$("install-app").onclick=async()=>{if(installPrompt){installPrompt.prompt();
 await installPrompt.userChoice;installPrompt=null;
 $("install-app").classList.add("hidden")}
 else toast("浏览器菜单里选「添加到主屏幕」")};
renderTabbar();
const _q0=new URLSearchParams(location.search);
if(isMobile()&&!_q0.get("cat")&&!_q0.get("tool")&&!location.hash)mGo("home");
load().then(()=>{const q=new URLSearchParams(location.search);if(q.get("cat"))go(q.get("cat"));if(q.get("q")){$("search").value=q.get("q");renderGrid()}if(q.get("tool"))openTool(q.get("tool"));if(location.hash==="#painter"||q.has("paint")){go("painter");if(q.has("paint"))loadPaintDemo()}else if(location.hash==="#editor"||q.has("demo")){go("editor");if(q.has("demo"))loadDemo()}
 if(isMobile()&&q.get("tab"))mGo(q.get("tab"));
 else if(isMobile()&&mtab==="home"&&!q.get("cat")&&!q.get("tool")&&!location.hash)mGo("home");
 if(!q.has("splash"))setTimeout(hideSplash,650)});
setTimeout(()=>{if(!new URLSearchParams(location.search).has("splash"))hideSplash()},3200);
</script></body></html>
"""
