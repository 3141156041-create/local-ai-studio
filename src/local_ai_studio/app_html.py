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
</main>
<script>
const UI=__UI_JSON__;let lang="__DEFAULT_LANG__",state=null,cat="discover",tool=null;
const $=id=>document.getElementById(id),t=k=>(UI[lang]||UI["zh-CN"])[k]||k;
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const NAV=["discover","create","video","image","audio","office","evolve","my_pc"];
const LANGS=[["zh-CN","简体中文"],["en","English"],["ja","日本語"],["ko","한국어"],
["es","Español"],["fr","Français"],["de","Deutsch"],["pt","Português"],["ru","Русский"],["ar","العربية"]];
async function api(path,body){const r=await fetch(path,{method:body?"POST":"GET",
headers:{"Content-Type":"application/json"},body:body?JSON.stringify(body):undefined});
const d=await r.json();if(!r.ok)throw new Error(d.error||r.status);return d}
function show(view){["home","tool","evolve","pc"].forEach(v=>
$("view-"+v).classList.toggle("hidden",v!==view))}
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
 if(n==="evolve"){show("evolve");renderEvolve()}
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
setInterval(()=>fetch("/api/ping").catch(()=>{}),4000);
load();
</script></body></html>
"""
