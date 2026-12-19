import fs from "node:fs";
import path from "node:path";
// Generates dist/graph/: an interactive constellation of the catalog.
// Nodes are catalog entries clustered by category on a circle; edges are the true relations
// that exist in the data: pipeline rails (stage-to-stage primaries) and slot alternatives.
// Positions are computed here at build time - the browser does zero layout work.
// Generated, never hand-maintained: rebuilds with the catalog on every npm run build.

const cat=JSON.parse(fs.readFileSync("catalog/tools.json","utf8"));
const entries=Array.isArray(cat)?cat:cat.tools;

// collect pipelines
const pipes=[];
const pdir="pipelines";
if(fs.existsSync(pdir))for(const f of fs.readdirSync(pdir).filter(x=>x.endsWith(".json")&&x!=="index.json")){
 const p=JSON.parse(fs.readFileSync(path.join(pdir,f),"utf8"));
 pipes.push({id:p.id||f.replace(/\.json$/,""),name:p.name||f,stages:p.stages||[]});
}

const ids=new Set(entries.map(e=>e.id));
const cats=[...new Set(entries.map(e=>e.category))].sort();
const R=1000; // category circle radius
const center={};
cats.forEach((c,i)=>{
 const a=(i/cats.length)*2*Math.PI-Math.PI/2;
 center[c]={x:R*Math.cos(a),y:R*Math.sin(a),angle:a};
});

// entries grouped by category, placed on a spiral around their category center
const nodes=[];
const byCat={};
for(const e of entries)(byCat[e.category]??=[]).push(e);
for(const c of cats){
 const list=byCat[c].sort((a,b)=>(b.featured?1:0)-(a.featured?1:0)||a.id.localeCompare(b.id));
 const ctr=center[c];
 const golden=Math.PI*(3-Math.sqrt(5));
 list.forEach((e,i)=>{
  const r=8+26*Math.sqrt(i+1); // tighter cluster for small categories
  const a=i*golden;
  nodes.push({
   id:e.id,name:e.name,category:c,kind:e.kind,url:e.url,featured:!!e.featured,
   use_when:e.use_when||"",license:e.license||"",
   x:Math.round(ctr.x+r*Math.cos(a)),y:Math.round(ctr.y+r*Math.sin(a))
  });
 });
}

// edges from pipelines only - the honest relations in the data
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
   // slot-mates: primaries and alternatives of one slot relate loosely - skip, alternatives suffice
  }
  primByStage.push([...primaries]);
 }
 // the rail backbone: one thread through the stages - first primary of each stage to the next.
 // slot alternatives and stage-mates hang off the backbone as short spokes, so the graph reads as a rail, not a web.
 const backbone=[];
 for(const stagePrim of primByStage){backbone.push(stagePrim[0]?[stagePrim[0],stagePrim.slice(1)]:[null,[]])}
 for(let i=0;i<backbone.length-1;i++){
  const a=backbone[i][0],b=backbone[i+1][0];
  if(a&&b&&!seen.has([a,b].sort().join("|")+"rail")){
   seen.add([a,b].sort().join("|")+"rail");
   edges.push({source:a,target:b,type:"rail",pipeline:p.id,stage:i});
   railEdges.push(edges[edges.length-1]);
  }
 }
 // spokes: within a stage, the backbone primary connects to its stage-mates (thin context, not the rail itself)
 for(const [first,mates] of backbone){
  if(!first)continue;
  for(const o of mates)edge(first,o,"stage-mate",p.id);
 }
}

// pipeline metadata for the viewer: ordered stages with their slot tool ids
const pipeMeta=pipes.map(p=>({
 id:p.id,name:p.name,
 stages:p.stages.map((st,si)=>({
  id:st.id,title:st.title||st.id,
  tools:[...new Set((st.slots||[]).flatMap(s=>[s.primary,...(s.alternatives||[])]).filter(x=>x&&ids.has(x)))],
  // stage-column layout for the pipeline view: columns left to right, tools stacked per slot order
  colX:si*320,
  slots:(st.slots||[]).map(sl=>({need:sl.need,primary:sl.primary,alternatives:(sl.alternatives||[]).filter(x=>ids.has(x))})).filter(sl=>ids.has(sl.primary))
 }))
}));

const catColors={};
cats.forEach((c,i)=>catColors[c]=`hsl(${Math.round((i/cats.length)*360)},65%,60%)`);

const data={nodes,edges,categories:cats.map(c=>({name:c,color:catColors[c],count:byCat[c].length,x:Math.round(center[c].x),y:Math.round(center[c].y)})),pipelines:pipeMeta,generated:new Date().toISOString().slice(0,10)};

fs.mkdirSync("dist/graph",{recursive:true});
fs.writeFileSync("dist/graph/catalog-graph.json",JSON.stringify(data));

// self-contained viewer - cytoscape from jsDelivr, positions are preset so no layout cost
const html=`<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Tools &amp; Skills constellation</title>
<style>
html,body{margin:0;height:100%;background:#07080f;color:#cfd6e4;font:13px/1.45 system-ui,sans-serif;overflow:hidden}
#cy{position:absolute;inset:0}
#ui{position:absolute;top:0;left:0;right:0;padding:10px 14px;display:flex;gap:10px;align-items:center;background:linear-gradient(#07080fee,#07080f00);pointer-events:none;z-index:5}
#ui>*{pointer-events:auto}
select,input{background:#12142a;border:1px solid #2a2f45;color:#dfe6f3;border-radius:8px;padding:6px 10px;font-size:13px}
input{width:200px}
#panel{position:absolute;right:0;top:0;bottom:0;width:330px;background:#0c0e1acc;backdrop-filter:blur(8px);border-left:1px solid #232842;padding:18px 16px;transform:translateX(100%);transition:transform .25s;overflow-y:auto;z-index:6}
#panel.open{transform:none}
#panel h2{margin:0 0 4px;font-size:17px;color:#fff}
#panel .muted{color:#8b93ad;font-size:12px}
#panel a{color:#7db3ff;text-decoration:none;word-break:break-all}
#panel .sec{margin-top:14px}
#legend{position:absolute;left:0;bottom:0;max-height:45%;overflow-y:auto;background:#0c0e1acc;border-top-right-radius:10px;padding:8px 10px;z-index:5;font-size:11.5px}
#legend div{cursor:pointer;padding:1px 4px;border-radius:4px;white-space:nowrap}
#legend div:hover{background:#1a1e33}
.dot{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:6px}
#stats{color:#8b93ad;font-size:12px;margin-left:auto}
</style></head><body>
<div id="cy"></div>
<div id="ui">
 <strong style="color:#fff">Tools &amp; Skills constellation</strong>
 <select id="pipe"><option value="">all relations</option></select>
 <input id="q" placeholder="search tools&hellip;">
 <span id="stats"></span>
</div>
<div id="panel"></div>
<div id="legend"></div>
<script src="https://cdn.jsdelivr.net/npm/cytoscape@3.30.4/dist/cytoscape.min.js"></script>
<script>
const DATA=__GRAPH_DATA__;
const els=[];
for(const n of DATA.nodes)els.push({data:{id:n.id,label:n.name,...n},position:{x:n.x,y:n.y}});
for(const e of DATA.edges)els.push({data:{...e,id:e.source+"-"+e.target+"-"+e.type}});
const catColor={};for(const c of DATA.categories)catColor[c.name]=c.color;
const cy=cytoscape({container:document.getElementById("cy"),elements:els,
 style:[
  {selector:"node",style:{width:e=>e.data("featured")?9:5,height:e=>e.data("featured")?9:5,"background-color":e=>catColor[e.data("category")]||"#888","border-width":0,label:""}},
  {selector:"edge",style:{width:1,"line-color":"#2a3050","opacity":.28,"curve-style":"haystack"}},
  {selector:".rail",style:{"line-color":"#f0c96a","opacity":.85,width:2.5}},
  {selector:".alt",style:{"line-color":"#5a8acf","opacity":.5,width:1.5}},
  {selector:".spoke",style:{"line-color":"#4a5578","opacity":.45,width:1}},
  {selector:".pipe-node",style:{"border-width":2,"border-color":"#f0c96a",width:11,height:11}},
  {selector:".dim",style:{opacity:.07}},
  {selector:".hit",style:{"border-width":3,"border-color":"#fff",width:12,height:12}},
  {selector:".sel",style:{"border-width":3,"border-color":"#ffffff"}},
  {selector:".stage-label",style:{"background-opacity":0,label:"data(label)",color:"#f0c96a","font-size":26,"text-valign":"center",width:1,height:1,events:"no"}},
  {selector:".prim",style:{"border-color":"#f0c96a","border-width":3}},
  {selector:".pipe-node:not(.prim)",style:{width:8,height:8}},
  {selector:".pipe-node",style:{label:"data(label)",color:"#c8d2ea","font-size":11,"text-valign":"bottom","text-margin-y":7,"text-background-color":"#07080f","text-background-opacity":.7,"text-background-padding":2}}
 ],
 layout:{name:"preset"},wheelSensitivity:.2,minZoom:.02,maxZoom:8});
document.getElementById("stats").textContent=DATA.nodes.length+" tools · "+DATA.edges.length+" relations · generated "+DATA.generated;

// pipeline selector
const sel=document.getElementById("pipe");
for(const p of DATA.pipelines){const o=document.createElement("option");o.value=p.id;o.textContent="pipeline: "+p.id;sel.appendChild(o)}
sel.onchange=()=>{
 cy.elements().removeClass("rail alt pipe-node dim prim");
 cy.nodes(".stage-label").remove();
 const p=DATA.pipelines.find(x=>x.id===sel.value);
 if(!p){
  // back to the constellation
  cy.nodes().forEach(n=>{const d=DATA.nodes.find(x=>x.id===n.id());if(d)n.animate({position:{x:d.x,y:d.y}},{duration:500})});
  setTimeout(()=>cy.fit(undefined,80),520);
  return;
 }
 const inPipe=new Set();for(const st of p.stages)for(const t of st.tools)inPipe.add(t);
 // stage-column layout: primaries then alternatives per slot, stacked inside the stage column
 let maxRows=0;const layout={};
 for(const st of p.stages){
  const rows=[];
  for(const sl of st.slots){rows.push({id:sl.primary,prim:true});for(const a of sl.alternatives)rows.push({id:a,prim:false})}
  maxRows=Math.max(maxRows,rows.length);
  rows.forEach((r,i)=>layout[r.id]={x:st.colX,y:i*52-(rows.length*52)/2,prim:r.prim});
 }
 for(const st of p.stages){
  cy.add({data:{id:"__lbl_"+st.id,label:st.title},position:{x:st.colX,y:-(maxRows*52)/2-110},classes:"stage-label"});
 }
 cy.nodes().forEach(n=>{
  if(n.hasClass("stage-label"))return;
  if(!inPipe.has(n.id())){n.addClass("dim");return}
  const t=layout[n.id()];
  n.addClass("pipe-node");if(t&&t.prim)n.addClass("prim");
  if(t)n.animate({position:{x:t.x,y:t.y}},{duration:600});
 });
 cy.edges().forEach(e=>{
  if(e.data("pipeline")===p.id){
   if(e.data("type")==="rail")e.addClass("rail");else if(e.data("type")==="stage-mate")e.addClass("spoke");else e.addClass("alt");
  }else e.addClass("dim");
 });
 setTimeout(()=>cy.fit(undefined,120),650);
};

// search
document.getElementById("q").oninput=ev=>{
 cy.nodes().removeClass("hit");
 const q=ev.target.value.trim().toLowerCase();if(q.length<2)return;
 cy.nodes().forEach(n=>{if((n.data("name")+" "+n.id+" "+n.data("kind")+" "+n.data("category")).toLowerCase().includes(q))n.addClass("hit")});
};

// click panel
const panel=document.getElementById("panel");
cy.on("tap","node",ev=>{
 const n=ev.target;cy.nodes().removeClass("sel");n.addClass("sel");
 const d=n.data();
 const pipes=DATA.pipelines.map(p=>({p,stages:p.stages.filter(st=>st.tools.includes(d.id))})).filter(x=>x.stages.length);
 panel.innerHTML="<h2>"+d.name+"</h2><div class='muted'>"+d.category+" · "+d.kind+(d.license?" · "+d.license:"")+(d.featured?" · featured":"")+"</div>"
  +"<div class='sec'><a href='"+d.url+"' target='_blank' rel='noopener'>"+d.url+"</a></div>"
  +(d.use_when?"<div class='sec'><strong>Use when</strong><br>"+d.use_when.replace(/</g,"&lt;")+"</div>":"")
  +(pipes.length?"<div class='sec'><strong>In pipelines</strong><br>"+pipes.map(x=>x.p.name+": "+x.stages.map(s=>s.title).join(", ")).join("<br>")+"</div>":"")
  +"<div class='sec muted'>id: "+d.id+"</div>";
 panel.classList.add("open");
});
cy.on("tap",ev=>{if(ev.target===cy){panel.classList.remove("open");cy.nodes().removeClass("sel")}});

// legend
const lg=document.getElementById("legend");
for(const c of DATA.categories){
 const d=document.createElement("div");
 d.innerHTML="<span class='dot' style='background:"+c.color+"'></span>"+c.name+" ("+c.count+")";
 d.onclick=()=>{const ids=new Set(DATA.nodes.filter(n=>n.category===c.name).map(n=>n.id));cy.animate({fit:{eles:cy.nodes().filter(n=>ids.has(n.id())),padding:60},duration:400})};
 lg.appendChild(d);
}
</script></body></html>`;

fs.writeFileSync("dist/graph/index.html",html.replaceAll("__GRAPH_DATA__",JSON.stringify(data).replace(/</g,"\\u003c")));
console.log("graph: "+nodes.length+" nodes, "+edges.length+" edges ("+railEdges.length+" rail), "+pipes.length+" pipelines -> dist/graph/");
