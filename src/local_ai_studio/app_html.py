# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-aa82846e-f005999f
"""简约窗口页面：白底、浅灰侧边栏、细分隔线、胶囊按钮，深色自动适配。
无渐变、无毛玻璃、无发光——与软件商店同一视觉语言。"""
from .i18n import UI

HTML = r"""<!DOCTYPE html>
<html lang="__DEFAULT_LANG__"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Local AI Studio</title>
<link rel="icon" href="data:image/svg+xml,__ICON_URI__">
<style>
:root{--bg:#fff;--side:#f5f5f7;--text:#1d1d1f;--muted:#6e6e73;--line:#e5e5e7;
--accent:#0071e3;--pill:#e8e8ed;--ok:#248a3d;--warn:#b25e09;--bad:#d70015}
@media(prefers-color-scheme:dark){:root{--bg:#1c1c1e;--side:#2c2c2e;--text:#f5f5f7;
--muted:#aeaeb2;--line:#3a3a3c;--pill:#3a3a3c}}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,"Segoe UI","Microsoft YaHei",sans-serif;
background:var(--bg);color:var(--text);display:flex;min-height:100vh}
aside{width:228px;background:var(--side);border-right:1px solid var(--line);
padding:18px 14px;display:flex;flex-direction:column;gap:4px;position:sticky;top:0;height:100vh}
.logo{display:flex;gap:10px;align-items:center;padding:2px 8px 14px}
.logo img{width:38px;height:38px;border-radius:9px}.logo b{font-size:15px}
.logo small{display:block;color:var(--muted);font-weight:400;font-size:11px}
nav button{display:flex;width:100%;text-align:left;background:none;border:0;color:var(--text);
padding:8px 10px;border-radius:8px;font-size:14px;cursor:pointer}
nav button.on{background:var(--pill);font-weight:600}
.sidefoot{margin-top:auto;font-size:12px;color:var(--muted);line-height:1.7;padding:0 8px}
select{width:100%;padding:6px;border-radius:8px;border:1px solid var(--line);
background:var(--bg);color:var(--text);margin:8px 0}
main{flex:1;padding:26px 32px;max-width:1080px}
h1{font-size:28px;margin:0 0 4px}.sub{color:var(--muted);margin:0 0 18px;font-size:14px}
.search{width:100%;padding:10px 14px;border:1px solid var(--line);border-radius:10px;
background:var(--side);color:var(--text);font-size:14px;margin-bottom:20px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:14px}
.card{border:1px solid var(--line);border-radius:14px;padding:16px;display:flex;
flex-direction:column;gap:6px}
.card h3{margin:0;font-size:16px}.card p{margin:0;color:var(--muted);font-size:13px;flex:1}
.row{display:flex;justify-content:space-between;align-items:center;gap:8px}
.pill{font-size:11px;padding:3px 9px;border-radius:999px;background:var(--pill);color:var(--muted)}
.pill.ready{color:var(--ok)}.pill.need_model,.pill.need_engine{color:var(--warn)}
.pill.too_heavy{color:var(--bad)}
.btn{background:var(--pill);border:0;color:var(--accent);font-weight:600;
padding:6px 16px;border-radius:999px;cursor:pointer;font-size:13px}
.btn.primary{background:var(--accent);color:#fff}
textarea,input[type=text]{width:100%;padding:11px 13px;border:1px solid var(--line);
border-radius:10px;background:var(--bg);color:var(--text);font-size:14px;margin:8px 0}
textarea{min-height:130px;resize:vertical}
pre{white-space:pre-wrap;background:var(--side);border-radius:12px;padding:16px;
font-family:inherit;font-size:14px;line-height:1.7;min-height:60px}
.hidden{display:none}.note{color:var(--muted);font-size:13px;line-height:1.7}
.stat{display:inline-block;border:1px solid var(--line);border-radius:12px;
padding:12px 18px;margin:0 10px 10px 0}.stat b{font-size:22px;display:block}
main.wide{max-width:none;padding:14px 18px}
.ed{background:#1c1c1e;color:#f5f5f7;border-radius:16px;padding:14px}
.ed .btn{background:#3a3a3c;color:#f5f5f7}.ed .btn.primary{background:var(--accent);color:#fff}
.ed input[type=text],.ed textarea,.ed select{background:#2c2c2e;border:1px solid #48484a;
color:#f5f5f7;border-radius:8px;padding:7px 9px;font-size:13px;width:100%}
.ed label{font-size:12px;color:#aeaeb2;display:block;margin:8px 0 3px}
.ed-toolbar{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-bottom:12px}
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
overflow:hidden;white-space:nowrap;cursor:grab;color:#fff;border:2px solid transparent}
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
@media(max-width:900px){.ed-grid{grid-template-columns:1fr}}
</style></head><body>
<aside>
 <div class="logo"><img src="data:image/svg+xml,__ICON_URI__" alt="">
  <div><b id="appname"></b><small id="alllocal"></small></div></div>
 <nav id="nav"></nav>
 <div class="sidefoot"><div id="hwline"></div><div id="levelline"></div>
 <select id="lang"></select></div>
</aside>
<main>
 <section id="view-home">
  <h1 id="title"></h1><p class="sub" id="subtitle"></p>
  <input class="search" id="search">
  <div class="grid" id="grid"></div>
 </section>
 <section id="view-tool" class="hidden">
  <button class="btn" id="back"></button>
  <h1 id="tool-name" style="margin-top:14px"></h1>
  <p class="sub" id="tool-desc"></p><p class="note" id="tool-note"></p>
  <div class="row"><span class="note" id="model-line"></span>
  <button class="btn hidden" id="pull"></button></div>
  <input type="text" id="file" class="hidden">
  <textarea id="input"></textarea>
  <div class="row" style="justify-content:flex-start">
   <button class="btn primary" id="run"></button>
   <button class="btn" id="opt"></button>
   <button class="btn hidden" id="copy"></button>
   <button class="btn hidden" id="good"></button>
   <button class="btn hidden" id="bad"></button>
  </div>
  <h3 id="result-title"></h3><pre id="result"></pre>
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
</main>
<script>
const UI=__UI_JSON__;let lang="__DEFAULT_LANG__",state=null,cat="discover",tool=null;
const $=id=>document.getElementById(id),t=k=>(UI[lang]||UI["zh-CN"])[k]||k;
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const NAV=["discover","editor","create","video","image","audio","office","evolve","my_pc"];
const LANGS=[["zh-CN","简体中文"],["en","English"],["ja","日本語"],["ko","한국어"],
["es","Español"],["fr","Français"],["de","Deutsch"],["pt","Português"],["ru","Русский"],["ar","العربية"]];
async function api(path,body){const r=await fetch(path,{method:body?"POST":"GET",
headers:{"Content-Type":"application/json"},body:body?JSON.stringify(body):undefined});
const d=await r.json();if(!r.ok)throw new Error(d.error||r.status);return d}
function show(view){["home","tool","evolve","pc","editor"].forEach(v=>
$("view-"+v).classList.toggle("hidden",v!==view));
document.querySelector("main").classList.toggle("wide",view==="editor")}
function renderChrome(){
 document.documentElement.lang=lang;
 document.documentElement.dir=lang==="ar"?"rtl":"ltr";
 $("appname").textContent=t("app_name");$("alllocal").textContent=t("all_local");
 $("nav").innerHTML=NAV.map(n=>`<button data-nav="${n}" class="${cat===n?"on":""}">${esc(t(n))}</button>`).join("");
 document.querySelectorAll("[data-nav]").forEach(b=>b.onclick=()=>go(b.dataset.nav));
 $("lang").innerHTML=LANGS.map(([c,n])=>`<option value="${c}" ${c===lang?"selected":""}>${n}</option>`).join("");
 $("search").placeholder=t("search_ph");$("back").textContent="‹ "+t("back");
 $("run").textContent=t("run");$("opt").textContent=t("optimize_prompt");
 $("copy").textContent=t("copy");$("good").textContent="👍 "+t("good");
 $("bad").textContent="👎 "+t("bad");$("result-title").textContent=t("result");
 $("input").placeholder=t("input_ph");$("file").placeholder=t("file_path");
 $("pull").textContent=t("download_model");$("redetect").textContent=t("redetect");
 if(state){const h=state.hardware,e=state.evolve;
  $("hwline").textContent=`${h.gpu} · ${h.vram_gb||0}GB · RAM ${h.ram_gb}GB`;
  $("levelline").textContent=`${t("level")} Lv.${e.level} ${e.name}`;}
}
function go(n){cat=n;renderChrome();
 if(n==="editor"){show("editor");renderEditor()}
 else if(n==="evolve"){show("evolve");renderEvolve()}
 else if(n==="my_pc"){show("pc");renderPc()}
 else{show("home");renderGrid()}}
function renderGrid(){
 $("title").textContent=t(cat==="discover"?"discover":cat);
 $("subtitle").textContent=t("recommended")+" · "+t("all_local");
 const q=$("search").value.trim().toLowerCase();
 const tools=state.tools.filter(x=>(cat==="discover"||x.category===cat)&&
  (!q||(x.name_zh+x.name_en+x.desc).toLowerCase().includes(q)));
 $("grid").innerHTML=tools.map(x=>`<div class="card"><h3>${esc(lang==="zh-CN"?x.name_zh:x.name_en)}</h3>
 <p>${esc(x.desc)}</p><div class="row"><span class="pill ${x.status}">${esc(t(x.status))}</span>
 <button class="btn" data-tool="${x.id}">${esc(t("open_tool"))}</button></div></div>`).join("");
 document.querySelectorAll("[data-tool]").forEach(b=>b.onclick=()=>openTool(b.dataset.tool));
}
function openTool(id){tool=state.tools.find(x=>x.id===id);show("tool");
 $("tool-name").textContent=lang==="zh-CN"?tool.name_zh:tool.name_en;
 $("tool-desc").textContent=tool.desc;
 $("tool-note").textContent=tool.note||"";
 const rec=tool.recommended_model;
 $("model-line").textContent=rec?`${t("model")}: ${rec.tag} · ${rec.note}`:"";
 $("pull").classList.toggle("hidden",!(tool.status==="need_model"&&rec));
 $("file").classList.toggle("hidden",!["ffmpeg","whisper","tts","ocr","rembg","upscale","comfy","comfy_video"].includes(tool.engine));
 $("result").textContent="";["copy","good","bad"].forEach(i=>$(i).classList.add("hidden"));
}
$("back").onclick=()=>go(cat==="discover"?"discover":tool.category);
$("search").oninput=renderGrid;
$("lang").onchange=e=>{lang=e.target.value;renderChrome();go(cat)};
$("opt").onclick=async()=>{const d=await api("/api/optimize",{prompt:$("input").value,tool:tool.id});
 $("input").value=d.prompt};
$("pull").onclick=async()=>{$("result").textContent=t("working");
 try{const d=await api("/api/pull",{tag:tool.recommended_model.tag});
 $("result").textContent=d.status;await load()}catch(e){$("result").textContent=e.message}};
$("run").onclick=async()=>{$("result").textContent=t("working");
 try{const d=await api("/api/run",{tool:tool.id,input:$("input").value,
 file:$("file").value,lang});
 $("result").textContent=d.result+(d.model?`\n\n— ${d.model}`:"");
 ["copy","good","bad"].forEach(i=>$(i).classList.remove("hidden"));
 }catch(e){$("result").textContent=e.message}};
$("copy").onclick=()=>navigator.clipboard.writeText($("result").textContent);
async function feedback(rating){await api("/api/feedback",{tool:tool.id,
 prompt:$("input").value,result:$("result").textContent,rating});
 $("result").textContent+="\n\n"+t("learned");await load(false)}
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
$("mem-add").onclick=async()=>{await api("/api/remember",{text:$("mem-input").value});
 $("mem-input").value="";await load(false);renderEvolve()};
$("know-add").onclick=async()=>{await api("/api/knowledge",
 {title:$("know-title-input").value||"笔记",text:$("know-input").value});
 $("know-input").value="";await load(false);renderEvolve()};
function renderPc(){const h=state.hardware,en=state.engines;
 $("pc-title").textContent=t("my_pc");
 $("pc-body").innerHTML=[h.model,h.cpu,`${h.cpu_cores} 核 · RAM ${h.ram_gb}GB`,
 `${h.gpu} · ${h.vram_gb}GB`,`磁盘可用 ${h.disk_free_gb}GB`,
 `Ollama: ${en.ollama_running?"运行中":"未运行"} · 模型: ${en.ollama_models.join(", ")||"无"}`,
 `ffmpeg: ${en.ffmpeg?"✓":"✗"} · ComfyUI: ${en.comfyui?"✓":"✗"} · Whisper: ${en.whisper?"✓":"✗"}`]
 .map(esc).join("<br>");
}
$("redetect").onclick=async()=>{await load(true);renderPc()};
async function load(refresh){state=await api("/api/status"+(refresh?"?refresh=1":""));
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
  renderTimeline()};
 const up=()=>{removeEventListener("pointermove",move);
  removeEventListener("pointerup",up);renderEditor()};
 addEventListener("pointermove",move);addEventListener("pointerup",up);
 renderTimeline();renderInspector();e.preventDefault();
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

setInterval(()=>fetch("/api/ping").catch(()=>{}),4000);
load().then(()=>{const q=new URLSearchParams(location.search);if(location.hash==="#editor"||q.has("demo")){go("editor");if(q.has("demo"))loadDemo()}});
</script></body></html>
"""
