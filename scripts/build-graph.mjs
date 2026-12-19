import fs from "node:fs";
import path from "node:path";
// Generates dist/graph/: the catalog constellation - an interactive sacred-geometry galaxy
// of every tool in the catalog, with pipelines drawn as animated rail systems.
//
// Layout truth: category centers sit on a phyllotaxis (golden-angle) spiral, relaxed apart
// deterministically at build time; tools sit on nested golden-angle spirals inside their
// category cluster. Positions are baked here - the browser does zero layout work.
// Edges come only from real relations in the data: pipeline backbone rails (first primary
// of each stage to the next), slot alternatives, stage-mates.
// Generated, never hand-maintained: rebuilds with the catalog on every npm run build.

const cat=JSON.parse(fs.readFileSync("catalog/tools.json","utf8"));
const entries=Array.isArray(cat)?cat:cat.tools;

// ---------- pipelines ----------
const pipes=[];
const pdir="pipelines";
if(fs.existsSync(pdir))for(const f of fs.readdirSync(pdir).filter(x=>x.endsWith(".json")&&x!=="index.json")){
 const p=JSON.parse(fs.readFileSync(path.join(pdir,f),"utf8"));
 pipes.push({id:p.id||f.replace(/\.json$/,""),name:p.name||f,stages:p.stages||[]});
}
const ids=new Set(entries.map(e=>e.id));

// ---------- category cluster geometry ----------
const cats=[...new Set(entries.map(e=>e.category))];
const byCat={};
for(const e of entries)(byCat[e.category]??=[]).push(e);
for(const c of cats)byCat[c].sort((a,b)=>(b.featured?1:0)-(a.featured?1:0)||a.id.localeCompare(b.id));

// cluster radius scales with sqrt(count) so density is roughly constant across clusters
const SPACING=21;
const clusterR={};
for(const c of cats)clusterR[c]=SPACING*Math.sqrt(byCat[c].length)+26;

// phyllotaxis for category centers: biggest clusters first so they claim the looser outer spiral
const order=[...cats].sort((a,b)=>byCat[b].length-byCat[a].length);
const GA=Math.PI*(3-Math.sqrt(5)); // golden angle
const center={};
order.forEach((c,i)=>{
 const r=190*Math.sqrt(i+0.5);
 const a=i*GA-Math.PI/2;
 center[c]={x:r*Math.cos(a),y:r*Math.sin(a)};
});

// deterministic relaxation: push overlapping cluster centers apart along their connecting line
for(let iter=0;iter<500;iter++){
 let moved=false;
 for(let i=0;i<order.length;i++)for(let j=i+1;j<order.length;j++){
  const a=center[order[i]],b=center[order[j]];
  const dx=b.x-a.x,dy=b.y-a.y;
  const d=Math.hypot(dx,dy)||0.01;
  const need=(clusterR[order[i]]+clusterR[order[j]])*0.92+110;
  if(d<need){
   const push=(need-d)/2*0.5;
   const ux=dx/d,uy=dy/d;
   a.x-=ux*push;a.y-=uy*push;
   b.x+=ux*push;b.y+=uy*push;
   moved=true;
  }
 }
 if(!moved)break;
}

// ---------- nodes ----------
const SHAPE={
 "agent-skill":"star","agent-tool":"star",
 "repository":"diamond","library":"diamond","framework":"diamond","sdk":"diamond","collection":"diamond","component-library":"diamond",
 "platform":"ellipse","app":"ellipse","website":"ellipse","api":"ellipse",
 "model":"hexagon","dataset":"hexagon","research":"pentagon","example":"tag","gallery":"pentagon","digital-product":"pentagon",
 "utility":"triangle","security-tool":"triangle"
};
const nodes=[];
for(const c of cats){
 const ctr=center[c];
 const list=byCat[c];
 list.forEach((e,i)=>{
  const r=SPACING*Math.sqrt(i+0.6);
  const a=i*GA+ctr.x*0.001; // tiny per-cluster phase shift so spirals don't align into moire
  nodes.push({
   id:e.id,name:e.name,category:c,kind:e.kind,url:e.url,featured:!!e.featured,
   use_when:e.use_when||"",license:e.license||"",
   shape:SHAPE[e.kind]||"ellipse",
   x:Math.round(ctr.x+r*Math.cos(a)),y:Math.round(ctr.y+r*Math.sin(a))
  });
 });
}

// ---------- edges: only true relations ----------
const edges=[];const seen=new Set();
const edge=(a,b,type,pipe)=>{
 if(!ids.has(a)||!ids.has(b)||a===b)return;
 const k=[a,b].sort().join("|")+type;
 if(seen.has(k))return;seen.add(k);
 edges.push({source:a,target:b,type,pipeline:pipe});
};
const railEdges=[];
for(const p of pipes){
 const primByStage=[];
 for(const st of p.stages){
  const primaries=new Set();
  for(const slot of st.slots||[]){
   if(slot.primary&&ids.has(slot.primary)){primaries.add(slot.primary);
    for(const alt of slot.alternatives||[])edge(slot.primary,alt,"alternative",p.id);
   }
  }
  primByStage.push([...primaries]);
 }
 // the rail backbone: one directed thread through the stages, first primary to first primary
 const backbone=primByStage.map(sp=>[sp[0]||null,sp.slice(1)]);
 for(let i=0;i<backbone.length-1;i++){
  const a=backbone[i][0],b=backbone[i+1][0];
  if(a&&b){
   const k=[a,b].sort().join("|")+"rail";
   if(!seen.has(k)){
    seen.add(k);
    edges.push({source:a,target:b,type:"rail",pipeline:p.id,stage:i});
    railEdges.push(edges[edges.length-1]);
   }
  }
 }
 // spokes: stage-mates hang off the backbone primary
 for(const [first,mates] of backbone){
  if(!first)continue;
  for(const o of mates)edge(first,o,"stage-mate",p.id);
 }
}

// pipeline metadata with stage-column layout positions for the rail view
const pipeMeta=pipes.map(p=>({
 id:p.id,name:p.name,
 stages:p.stages.map((st,si)=>({
  id:st.id,title:st.title||st.id,
  tools:[...new Set((st.slots||[]).flatMap(s=>[s.primary,...(s.alternatives||[])]).filter(x=>x&&ids.has(x)))],
  colX:si*235,
  slots:(st.slots||[]).map(sl=>({need:sl.need,primary:sl.primary,alternatives:(sl.alternatives||[]).filter(x=>ids.has(x))})).filter(sl=>ids.has(sl.primary))
 }))
}));

// ---------- colors: jewel tones, adjacent categories harmonized ----------
const catSorted=[...cats].sort();
const catColor={};
catSorted.forEach((c,i)=>{
 const hue=Math.round((i*137.508)%360); // golden-angle hue stepping - maximal separation between neighbors
 catColor[c]=`hsl(${hue},72%,62%)`;
});

const data={
 nodes,edges,
 categories:catSorted.map(c=>({name:c,color:catColor[c],count:byCat[c].length,x:Math.round(center[c].x),y:Math.round(center[c].y)})),
 pipelines:pipeMeta,
 generated:new Date().toISOString().slice(0,10)
};

fs.mkdirSync("dist/graph",{recursive:true});
fs.writeFileSync("dist/graph/catalog-graph.json",JSON.stringify(data));

// ---------- self-contained viewer ----------
const html=`<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Tools &amp; Skills constellation</title>
<style>
html,body{margin:0;height:100%;overflow:hidden;font:13px/1.45 system-ui,sans-serif;color:#cfd6e4}
#wrap{position:absolute;inset:0;background:
 radial-gradient(ellipse 900px 500px at 20% 15%,#1a103035,transparent),
 radial-gradient(ellipse 700px 500px at 85% 80%,#0a1a2a40,transparent),
 radial-gradient(ellipse 500px 400px at 70% 20%,#101a3560,transparent),
 #05060d}
#stars{position:absolute;inset:0;pointer-events:none;opacity:.8}
#cy{position:absolute;inset:0}
#ui{position:absolute;top:0;left:0;right:0;padding:12px 16px;display:flex;gap:10px;align-items:center;z-index:5;pointer-events:none;
 background:linear-gradient(#05060de8,#05060d00)}
#ui>*{pointer-events:auto}
.title{color:#fff;font-weight:700;letter-spacing:.4px;text-shadow:0 0 18px #7a5cff55}
select,input{background:#0d1020cc;border:1px solid #2a2f45;color:#dfe6f3;border-radius:8px;padding:6px 10px;font-size:12.5px;backdrop-filter:blur(6px)}
input{width:190px}
input:focus,select:focus{outline:none;border-color:#f0c96a88}
.chk{display:flex;align-items:center;gap:5px;color:#8b93ad;font-size:12px;cursor:pointer;user-select:none}
.chk input{width:auto;margin:0}
#stats{color:#8b93ad;font-size:11.5px;margin-left:auto;text-align:right;line-height:1.3}
#panel{position:absolute;right:0;top:0;bottom:0;width:340px;background:#0a0c18d9;backdrop-filter:blur(12px);border-left:1px solid #232842;padding:20px 18px;transform:translateX(102%);transition:transform .28s cubic-bezier(.2,.8,.2,1);overflow-y:auto;z-index:6;box-shadow:-20px 0 60px #00000066}
#panel.open{transform:none}
#panel h2{margin:0 0 4px;font-size:18px;color:#fff}
#panel .muted{color:#8b93ad;font-size:12px}
#panel a{color:#7db3ff;text-decoration:none;word-break:break-all}
#panel .sec{margin-top:14px;font-size:12.5px}
#panel .rel{cursor:pointer;color:#a8c6fa;display:block;padding:2px 0}
#panel .rel:hover{color:#fff}
#legend{position:absolute;left:0;bottom:0;max-height:46%;overflow-y:auto;background:#0a0c18cc;border-top-right-radius:12px;padding:9px 11px;z-index:5;font-size:11.5px;backdrop-filter:blur(8px);border-top:1px solid #1c2138;border-right:1px solid #1c2138}
#legend div{cursor:pointer;padding:1.5px 5px;border-radius:5px;white-space:nowrap;color:#aeb6cc}
#legend div:hover{background:#1a1e33;color:#fff}
.dot{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:6px}
#hint{position:absolute;bottom:10px;right:12px;color:#565e78;font-size:11px;z-index:4}
</style></head><body>
<div id="wrap"><div id="stars"></div><div id="cy"></div></div>
<div id="ui">
 <span class="title">TOOLS &amp; SKILLS CONSTELLATION</span>
 <select id="pipe"><option value="">constellation view</option></select>
 <select id="kind"><option value="">all kinds</option></select>
 <input id="q" placeholder="search tools&hellip;  ( / )">
 <label class="chk"><input type="checkbox" id="feat">featured only</label>
 <span id="stats"></span>
</div>
<div id="panel"></div>
<div id="legend"></div>
<div id="hint">scroll to zoom · drag to pan · click a tool</div>
<script src="https://cdn.jsdelivr.net/npm/cytoscape@3.30.4/dist/cytoscape.min.js"></script>
<script>
const DATA=__GRAPH_DATA__;

// starfield: deterministic tiny stars as a generated background
(()=>{const cv=document.createElement("canvas");cv.width=cv.height=240;const g=cv.getContext("2d");
 let seed=42;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
 for(let i=0;i<130;i++){const x=rnd()*240,y=rnd()*240,r=rnd()<.9?.5:1,a=.25+rnd()*.6;
  g.fillStyle="rgba("+(180+rnd()*75|0)+","+(180+rnd()*60|0)+",255,"+a+")";g.fillRect(x,y,r,r)}
 document.getElementById("stars").style.background="url("+cv.toDataURL()+")";
 document.getElementById("stars").style.backgroundSize="240px 240px";
})();

const els=[];
for(const n of DATA.nodes)els.push({data:{id:n.id,label:n.name,...n},position:{x:n.x,y:n.y}});
for(const e of DATA.edges)els.push({data:{...e,id:e.source+"~"+e.target+"~"+e.type}});
// floating category labels
for(const c of DATA.categories)els.push({data:{id:"__cat_"+c.name,label:c.name.replaceAll("&","&"),catlabel:true,x:c.x,y:c.y},position:{x:c.x,y:c.y},classes:"cat-label"});

const catColor={};for(const c of DATA.categories)catColor[c.name]=c.color;
const cy=cytoscape({container:document.getElementById("cy"),elements:els,
 style:[
  {selector:"node[catlabel]",style:{label:"data(label)","font-size":17,"font-weight":"bold",color:"#e8ecf8","text-opacity":.9,width:1,height:1,"background-opacity":0,events:"no","text-background-color":"#05060d","text-background-opacity":.55,"text-background-padding":4}},
  {selector:"node[shape]",style:{width:e=>e.data("featured")?13:7,height:e=>e.data("featured")?13:7,shape:"data(shape)","background-color":e=>catColor[e.data("category")]||"#888","border-width":0,label:""}},
  {selector:"node[featured]",style:{"ghost":"yes","ghost-offset-x":0,"ghost-offset-y":0,"ghost-opacity":.35}},
  {selector:"edge",style:{width:1,"line-color":"#39406b","opacity":.22,"curve-style":"haystack"}},
  {selector:".showlabels",style:{label:"data(label)","font-size":9,color:"#aeb8d4","text-valign":"bottom","text-margin-y":6,"text-background-color":"#05060d","text-background-opacity":.65,"text-background-padding":1.5}},
  {selector:".dim",style:{opacity:.06,events:"no"}},
  {selector:".faded-edge",style:{opacity:.02,events:"no"}},
  {selector:".hit",style:{"border-width":2.5,"border-color":"#fff"}},
  {selector:".sel",style:{"border-width":3,"border-color":"#ffffff"}},
  {selector:".hov",style:{"border-width":2,"border-color":"#fff","border-opacity":.8}},
  {selector:".hov-edge",style:{"line-color":"#8fa8e8","opacity":.6,width:1.5}},
  {selector:".rail",style:{"line-color":"#f0c96a","opacity":1,width:3.2,"curve-style":"bezier","target-arrow-shape":"triangle","target-arrow-color":"#f0c96a","arrow-scale":1.4}},
  {selector:".spoke",style:{"line-color":"#4a5578","opacity":.5,width:1}},
  {selector:".alt",style:{"line-color":"#5a8acf","opacity":.55,width:1.5}},
  {selector:".stage-label",style:{"background-opacity":0,label:"data(label)",color:"#f0c96a","font-size":24,"font-weight":"bold","text-valign":"center","text-background-color":"#05060d","text-background-opacity":.55,"text-background-padding":5,width:1,height:1,events:"no"}},
  {selector:".prim",style:{"border-color":"#f0c96a","border-width":3}},
  {selector:".pipe-node",style:{label:"data(label)",color:"#d5def2","font-size":12,"text-valign":"bottom","text-margin-y":7,"text-background-color":"#05060d","text-background-opacity":.7,"text-background-padding":2}},
  {selector:".pipe-node",style:{width:9,height:9}},{selector:".pipe-node.prim",style:{width:14,height:14}}
 ],
 layout:{name:"preset"},wheelSensitivity:.25,minZoom:.015,maxZoom:10,hideEdgesOnViewport:true,pixelRatio:1});
document.getElementById("stats").innerHTML=DATA.nodes.length+" tools · "+DATA.edges.length+" relations<br>"+DATA.categories.length+" categories · "+DATA.pipelines.length+" pipelines";

// ---------- zoom-dependent labels (constellation mode only) ----------
let zoomTimer=null;
cy.on("zoom",()=>{clearTimeout(zoomTimer);zoomTimer=setTimeout(()=>{
 if(document.getElementById("pipe").value)return; // pipeline view labels its own nodes
 const z=cy.zoom();
 cy.nodes("[shape]").removeClass("showlabels");
 if(z>1.05)cy.nodes("[shape]").addClass("showlabels");
 else if(z>0.45)cy.nodes("[shape][?featured]").addClass("showlabels");
},140)});

// ---------- entrance bloom ----------
function entranceBloom(){
 cy.fit(undefined,90);
 cy.zoom({level:cy.zoom()*0.6,renderedPosition:{x:cy.width()/2,y:cy.height()/2}});
 cy.animate({zoom:{level:cy.zoom()/0.6,renderedPosition:{x:cy.width()/2,y:cy.height()/2}}},{duration:900,easing:"ease-out",complete:()=>{if(!document.getElementById("pipe").value)cy.fit(undefined,90)}});
}
if(!new URLSearchParams(location.hash.slice(1)).get("pipeline"))entranceBloom();
else cy.fit(undefined,90);

// ---------- state: url hash ----------
function writeHash(){
 const p=new URLSearchParams();
 const pv=document.getElementById("pipe").value,q=document.getElementById("q").value.trim(),k=document.getElementById("kind").value;
 if(pv)p.set("pipeline",pv);if(q)p.set("q",q);if(k)p.set("kind",k);
 if(document.getElementById("feat").checked)p.set("featured","1");
 history.replaceState(null,"","#"+p.toString());
}

// ---------- filters ----------
function applyFilters(){
 const k=document.getElementById("kind").value;
 const feat=document.getElementById("feat").checked;
 cy.nodes("[shape]").removeClass("dim");
 if(!k&&!feat){writeHash();return}
 cy.nodes("[shape]").forEach(n=>{
  if(k&&n.data("kind")!==k)n.addClass("dim");
  else if(feat&&!n.data("featured"))n.addClass("dim");
 });
 writeHash();
}
// kinds dropdown
const kinds=[...new Set(DATA.nodes.map(n=>n.kind))].sort();
for(const k of kinds){const o=document.createElement("option");o.value=k;o.textContent=k;document.getElementById("kind").appendChild(o)}
document.getElementById("kind").onchange=applyFilters;
document.getElementById("feat").onchange=applyFilters;

// ---------- search ----------
const qinput=document.getElementById("q");
qinput.oninput=()=>{
 cy.nodes().removeClass("hit");
 const q=qinput.value.trim().toLowerCase();writeHash();
 if(q.length<2)return;
 const hits=[];
 cy.nodes("[shape]").forEach(n=>{if((n.data("name")+" "+n.id+" "+n.data("kind")+" "+n.data("category")).toLowerCase().includes(q)){n.addClass("hit");hits.push(n)}});
 if(hits.length&&hits.length<=8){cy.fit(cy.collection(hits),120)}
};
document.addEventListener("keydown",e=>{
 if(e.key==="/"&&document.activeElement!==qinput){e.preventDefault();qinput.focus()}
 if(e.key==="Escape"){document.getElementById("panel").classList.remove("open");cy.nodes().removeClass("sel")}
});

// ---------- hover spotlight ----------
cy.on("mouseover","node[shape]",ev=>{
 if(document.getElementById("pipe").value)return;
 const n=ev.target;n.addClass("hov");
 n.connectedEdges().forEach(e=>e.addClass("hov-edge"));
 n.neighborhood("node[shape]").forEach(x=>x.addClass("hov"));
});
cy.on("mouseout","node[shape]",ev=>{
 cy.nodes().removeClass("hov");cy.edges().removeClass("hov-edge");
});

// ---------- click panel ----------
const panel=document.getElementById("panel");
function esc(s){return s.replace(/</g,"&lt;")}
cy.on("tap","node[shape]",ev=>{
 const n=ev.target;cy.nodes().removeClass("sel");n.addClass("sel");
 const d=n.data();
 const pipes=DATA.pipelines.map(p=>({p,stages:p.stages.filter(st=>st.tools.includes(d.id))})).filter(x=>x.stages.length);
 const rels=[];
 cy.edges().forEach(e=>{
  if(e.data("source")===d.id)rels.push({id:e.data("target"),type:e.data("type"),dir:"out"});
  else if(e.data("target")===d.id)rels.push({id:e.data("source"),type:e.data("type"),dir:"in"});
 });
 const relHtml=rels.slice(0,14).map(r=>{
  const t=DATA.nodes.find(x=>x.id===r.id);if(!t)return"";
  const kind=r.type==="rail"?"next on the rail":r.type==="alternative"?"alternative":r.type==="stage-mate"?"same stage":"related";
  return "<span class='rel' data-id='"+t.id+"'>"+(r.dir==="out"?"→":"←")+" "+t.name+" <span class='muted'>· "+kind+"</span></span>";
 }).join("");
 panel.innerHTML="<h2>"+esc(d.name)+"</h2><div class='muted'>"+d.category+" · "+d.kind+(d.license?" · "+d.license:"")+(d.featured?" · ★ featured":"")+"</div>"
  +"<div class='sec'><a href='"+d.url+"' target='_blank' rel='noopener'>"+d.url+"</a></div>"
  +(d.use_when?"<div class='sec'><strong>Use when</strong><br>"+esc(d.use_when)+"</div>":"")
  +(pipes.length?"<div class='sec'><strong>In pipelines</strong><br>"+pipes.map(x=>x.p.id+": "+x.stages.map(s=>s.title).join(", ")).join("<br>")+"</div>":"")
  +(relHtml?"<div class='sec'><strong>Relations</strong>"+relHtml+"</div>":"")
  +"<div class='sec muted'>id: "+d.id+"</div>";
 panel.classList.add("open");
 panel.querySelectorAll(".rel").forEach(el=>el.onclick=()=>{
  const t=cy.getElementById(el.dataset.id);
  if(t&&t.length){cy.animate({center:{eles:t},zoom:Math.max(cy.zoom(),1.2)},{duration:400});t.emit("tap")}
 });
});
cy.on("tap",ev=>{if(ev.target===cy){panel.classList.remove("open");cy.nodes().removeClass("sel")}});

// ---------- legend ----------
const lg=document.getElementById("legend");
for(const c of DATA.categories){
 const d=document.createElement("div");
 d.innerHTML="<span class='dot' style='background:"+c.color+"'></span>"+c.name+" ("+c.count+")";
 d.onclick=()=>{const ids2=new Set(DATA.nodes.filter(n=>n.category===c.name).map(n=>n.id));cy.animate({fit:{eles:cy.nodes().filter(n=>ids2.has(n.id())),padding:90},duration:450})};
 lg.appendChild(d);
}

// ---------- pipeline rail view ----------
const sel=document.getElementById("pipe");
for(const p of DATA.pipelines){const o=document.createElement("option");o.value=p.id;o.textContent="pipeline: "+p.id;sel.appendChild(o)}
sel.onchange=()=>{
 cy.elements().removeClass("rail alt pipe-node dim prim spoke faded-edge showlabels");
 cy.nodes(".stage-label").remove();
 writeHash();
 const p=DATA.pipelines.find(x=>x.id===sel.value);
 if(!p){
  cy.nodes("[catlabel]").style("display","element");
  cy.nodes().forEach(n=>{const d=DATA.nodes.find(x=>x.id===n.id());if(d)n.animate({position:{x:d.x,y:d.y}},{duration:600,easing:"ease-in-out-cubic"})});
  setTimeout(()=>cy.fit(undefined,90),620);
  applyFilters();
  return;
 }
 cy.nodes("[catlabel]").style("display","none");
 const inPipe=new Set();for(const st of p.stages)for(const t of st.tools)inPipe.add(t);
 let maxRows=0;const layout={};
 for(const st of p.stages){
  const rows=[];const placed=new Set();
  for(const sl of st.slots){rows.push({id:sl.primary,prim:true});placed.add(sl.primary);for(const a of sl.alternatives){rows.push({id:a,prim:false});placed.add(a)}}
  for(const t of st.tools)if(!placed.has(t)){rows.push({id:t,prim:false});placed.add(t)}
  maxRows=Math.max(maxRows,rows.length);
  rows.forEach((r,i)=>layout[r.id]={x:st.colX,y:i*58-(rows.length*58)/2,prim:r.prim});
 }
 for(const st of p.stages){
  cy.add({data:{id:"__lbl_"+st.id,label:st.title},position:{x:st.colX,y:-(maxRows*58)/2-120},classes:"stage-label"});
 }
 cy.nodes().forEach(n=>{
  if(n.hasClass("stage-label")||n.data("catlabel"))return;
  if(!inPipe.has(n.id())){n.addClass("dim");return}
  const t=layout[n.id()];
  n.addClass("pipe-node");if(t&&t.prim)n.addClass("prim");
  if(t)n.animate({position:{x:t.x,y:t.y}},{duration:750,easing:"ease-in-out-cubic"});
 });
 cy.edges().forEach(e=>{
  if(e.data("pipeline")===p.id){
   if(e.data("type")==="rail")e.addClass("rail");
   else if(e.data("type")==="stage-mate")e.addClass("spoke");
   else e.addClass("alt");
  }else e.addClass("faded-edge");
 });
 setTimeout(()=>{
  cy.nodes().forEach(n=>{const t=layout[n.id()];if(t)n.position({x:t.x,y:t.y})});
  const visible=cy.nodes().filter(n=>inPipe.has(n.id())||n.hasClass("stage-label"));
  cy.fit(visible,120);
 },820);
};

// ---------- restore state from hash ----------
(()=>{
 const p=new URLSearchParams(location.hash.slice(1));
 if(p.get("kind")){document.getElementById("kind").value=p.get("kind")}
 if(p.get("featured"))document.getElementById("feat").checked=true;
 if(p.get("q")){qinput.value=p.get("q");qinput.dispatchEvent(new Event("input"))}
 if(p.get("pipeline")){sel.value=p.get("pipeline");sel.dispatchEvent(new Event("change"))}
 if(p.get("kind")||p.get("featured"))applyFilters();
})();
</script></body></html>`;

fs.writeFileSync("dist/graph/index.html",html.replaceAll("__GRAPH_DATA__",JSON.stringify(data).replace(/</g,"\\u003c")));
console.log("graph: "+nodes.length+" nodes, "+edges.length+" edges ("+railEdges.length+" rail), "+pipes.length+" pipelines -> dist/graph/");
