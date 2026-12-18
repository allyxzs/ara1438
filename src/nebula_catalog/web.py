"""Trilingual web UI: gas-cloud cards over a dark premium dashboard."""
PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1438 — Nebula Catalog</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:#080b18;color:#eef2ff}
.wrap{max-width:1180px;margin:auto;padding:22px}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
h1{font-size:clamp(28px,5vw,46px);margin:4px 0}.accent{color:#f472b6}
.pills{display:flex;gap:8px;flex-wrap:wrap}
button{border:1px solid #f472b6;background:#161c36;color:#eef2ff;border-radius:999px;padding:9px 16px;cursor:pointer}
button.on{background:#f472b6;color:#160a12;font-weight:700}
.panel{background:rgba(24,28,52,.72);backdrop-filter:blur(14px);border:1px solid #39406b;border-radius:24px;padding:18px;margin:18px 0}
.controls{display:flex;flex-wrap:wrap;gap:16px;align-items:end}
label{display:flex;flex-direction:column;gap:6px;font-size:14px;color:#c4cbe8}
input,select{background:#0d1228;color:#fff;border:1px solid #39406b;border-radius:12px;padding:10px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.card{position:relative;overflow:hidden;border-radius:26px;padding:20px;background:linear-gradient(150deg,#1b2040,#10142a);border:1px solid #39406b;min-height:210px}
.cloud{position:absolute;inset:-40px;background:radial-gradient(circle at 30% 35%,rgba(244,114,182,.55),transparent 55%),radial-gradient(circle at 72% 60%,rgba(167,139,250,.45),transparent 55%),radial-gradient(circle at 55% 20%,rgba(249,168,212,.35),transparent 50%);filter:blur(18px)}
.card>*{position:relative}.score{font-size:44px;font-weight:800;color:#f9a8d4}
.meta{color:#c4cbe8;font-size:14px;line-height:1.55}.tag{display:inline-block;border:1px solid #f472b6;border-radius:999px;padding:2px 10px;font-size:12px}
.big{font-size:clamp(30px,6vw,54px);font-weight:800}
</style></head><body><div class="wrap">
<header><div><div class="accent">ARA 1438 · 127.0.0.1:14380</div><h1 data-i="title"></h1><div data-i="sub"></div></div>
<nav class="pills" id="langs"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<section class="panel"><div class="controls">
<label><span data-i="maxmag"></span><input id="maxmag" type="number" step="0.5" value="8"></label>
<label><span data-i="aperture"></span><input id="aperture" type="number" step="10" value="100"></label>
<label><span data-i="type"></span><select id="type"><option value="" data-i="all"></option><option>emission</option><option>planetary</option><option>reflection</option><option>dark</option><option>supernova-remnant</option></select></label>
<button id="go" class="on" data-i="search"></button>
<div><div class="big" id="count">–</div><div data-i="found"></div></div>
</div><p class="meta" id="msg"></p></section>
<main class="grid" id="grid"></main>
<footer class="panel meta" data-i="note"></footer>
</div><script>
const I18N={
en:{
"title":"Nebula Catalog","sub":"Nebulae and deep-sky objects, scored for your telescope","maxmag":"Max magnitude","aperture":"Aperture (mm)","type":"Type","all":"All types","search":"Search catalog","found":"objects found","note":"Catalog values are rounded reference figures for planning a night out; check a current atlas for precise ephemerides.","score":"visibility","mag":"mag","size":"size","dist":"distance","ly":"ly","arcmin":"arcmin","loading":"Loading…","error":"Could not reach the local API.","brightest":"Brightest"
},
pt:{
"title":"Catálogo de Nebulosas","sub":"Nebulosas e objetos de céu profundo, pontuados para o seu telescópio","maxmag":"Magnitude máxima","aperture":"Abertura (mm)","type":"Tipo","all":"Todos os tipos","search":"Buscar no catálogo","found":"objetos encontrados","note":"Os valores do catálogo são referências arredondadas para planejar a noite; confira um atlas atual para efemérides precisas.","score":"visibilidade","mag":"mag","size":"tamanho","dist":"distância","ly":"anos-luz","arcmin":"min de arco","loading":"Carregando…","error":"Não foi possível falar com a API local.","brightest":"Mais brilhante"
},
es:{
"title":"Catálogo de Nebulosas","sub":"Nebulosas y objetos de cielo profundo, puntuados para tu telescopio","maxmag":"Magnitud máxima","aperture":"Apertura (mm)","type":"Tipo","all":"Todos los tipos","search":"Buscar en el catálogo","found":"objetos encontrados","note":"Los valores del catálogo son referencias redondeadas para planificar la noche; consulta un atlas actual para efemérides precisas.","score":"visibilidad","mag":"mag","size":"tamaño","dist":"distancia","ly":"años luz","arcmin":"min de arco","loading":"Cargando…","error":"No se pudo contactar la API local.","brightest":"Más brillante"
}};
let lang=localStorage.getItem("ara1438-lang")||"en"; if(!I18N[lang])lang="en";
let rows=[];
function t(k){return I18N[lang][k]||k}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i]").forEach(e=>e.textContent=t(e.dataset.i));
 document.querySelectorAll("#langs button").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang)); render();}
function render(){document.getElementById("count").textContent=rows.length;
 document.getElementById("grid").innerHTML=rows.map(r=>`<article class="card"><div class="cloud"></div>
 <span class="tag">${r.type}</span><h3>${r.name}</h3><div class="score">${r.visibility.toFixed(0)}</div>
 <div class="meta">${t("score")} · ${r.constellation}<br>${t("mag")} ${r.mag} · ${t("size")} ${r.size_arcmin} ${t("arcmin")} (${r.size_class})<br>${t("dist")} ${r.distance_ly} ${t("ly")}</div></article>`).join("");}
async function search(){document.getElementById("msg").textContent=t("loading");
 try{const body={max_mag:+document.getElementById("maxmag").value,aperture_mm:+document.getElementById("aperture").value,type:document.getElementById("type").value||null};
 const r=await fetch("/api/catalog",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(body)});
 const d=await r.json(); rows=d.objects||[];
 document.getElementById("msg").textContent=d.summary&&d.summary.brightest?t("brightest")+": "+d.summary.brightest:""; render();
 }catch(e){document.getElementById("msg").textContent=t("error")}}
document.querySelectorAll("#langs button").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1438-lang",lang);apply();});
document.getElementById("go").onclick=search;
apply(); search();
</script></body></html>
"""
