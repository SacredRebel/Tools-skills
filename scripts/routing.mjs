// Routing helpers: validate catalog/routing.json and build the LLM-friendly index files.
import fs from "node:fs";
export const slug=s=>s.toLowerCase().replace(/&/g,"and").replace(/[^a-z0-9]+/g,"-").replace(/^-|-$/g,"");
export function lintRouting(data,routing,schema,exists=p=>fs.existsSync(p)){
 const errs=[],ids=new Set(data.map(t=>t.id)),cats=new Set(schema.categories),rid=new Set();
 if(!routing||typeof routing!=="object")return ["routing.json must be an object"];
 const guide=routing.category_guide||{};
 for(const c of cats){const g=guide[c];if(!g||typeof g.summary!=="string"||g.summary.length<20)errs.push("category_guide missing or too short for '"+c+"'");
  else for(const id of g.start_with||[])if(!ids.has(id))errs.push("category_guide '"+c+"' start_with unknown id "+id)}
 for(const c of Object.keys(guide))if(!cats.has(c))errs.push("category_guide has unknown category '"+c+"'");
 if(!Array.isArray(routing.routes)||!routing.routes.length)errs.push("routes must be a non-empty array");
 for(const r of routing.routes||[]){
  const at="route "+(r&&r.id);
  if(!r||!/^[a-z0-9][a-z0-9-]*$/.test(r.id||"")){errs.push(at+": bad id");continue}
  if(rid.has(r.id))errs.push(at+": duplicate id");rid.add(r.id);
  if(typeof r.intent!=="string"||r.intent.length<10)errs.push(at+": intent too short");
  if(!Array.isArray(r.keywords)||r.keywords.length<3)errs.push(at+": needs 3+ keywords");
  if(!Array.isArray(r.categories)||!r.categories.length||r.categories.some(c=>!cats.has(c)))errs.push(at+": categories must exist in schema.json");
  if(!Array.isArray(r.start_with)||r.start_with.length<2)errs.push(at+": needs 2+ start_with ids");
  for(const id of r.start_with||[])if(!ids.has(id))errs.push(at+": unknown start_with id "+id);
  if(r.workflow&&!exists(r.workflow))errs.push(at+": workflow file not found "+r.workflow);
 }
 const tid=new Set();
 for(const [k,t] of Object.entries(routing.topics||{})){
  const at="topic "+k;
  if(!/^[a-z0-9][a-z0-9-]*$/.test(k))errs.push(at+": bad key");
  if(!t||typeof t.title!=="string"||typeof t.summary!=="string"||t.summary.length<30)errs.push(at+": needs title and summary (30+ chars)");
  if(!t||!Array.isArray(t.match_tags)||t.match_tags.length<2)errs.push(at+": needs 2+ match_tags");
  for(const c of (t&&t.categories)||[])if(!cats.has(c))errs.push(at+": unknown category "+c);
  for(const i of [...((t&&t.include_ids)||[]),...((t&&t.exclude_ids)||[])])if(!ids.has(i))errs.push(at+": unknown id "+i);
  if(t&&Array.isArray(t.match_tags)){const n=topicMembers(data,t).length;if(n<5)errs.push(at+": matches only "+n+" entries (need 5+)")}
 }
 if(!routing.topics||Object.keys(routing.topics).length<8)errs.push("routing.json needs 8+ topics");
 return errs;
}
export const KIND_GROUPS=[
 ["Agent skills and collections",["agent-skill","collection"]],
 ["MCP servers and agent tools",["agent-tool"]],
 ["Frameworks, libraries and SDKs",["framework","library","sdk","component-library"]],
 ["Apps, platforms, APIs and websites",["app","platform","api","website","utility"]],
 ["Models, research and datasets",["model","research","dataset"]],
 ["Learning, examples and other",["repository","example","gallery","digital-product","security-tool"]]];
export function topicMembers(data,t){
 const tags=new Set(t.match_tags),inc=new Set(t.include_ids||[]),exc=new Set(t.exclude_ids||[]);
 return data.filter(e=>!exc.has(e.id)&&(inc.has(e.id)||e.tags.some(x=>tags.has(x))));
}
const one=x=>String(x).replace(/\s+/g," ").trim();
const uw=x=>one(x).replace(/^use (it )?when:?\s*/i,"");
const lic=e=>e.license&&!/^(NOASSERTION|other)$/i.test(e.license)?", "+e.license:"";
const line=e=>"- **"+one(e.name)+"** ("+e.kind+lic(e)+") "+one(e.description)+" _Use when:_ "+uw(e.use_when)+" <"+e.url+"> `id:"+e.id+"`";
function grouped(list){
 const out=[];
 for(const [label,kinds] of KIND_GROUPS){
  const g=list.filter(e=>kinds.includes(e.kind)).sort((a,b)=>Number(b.featured)-Number(a.featured)||a.name.localeCompare(b.name));
  if(g.length){out.push("### "+label+" ("+g.length+")","");for(const e of g)out.push(line(e));out.push("")}
 }
 return out;
}
const SPLIT=70;
const gslug=l=>l.toLowerCase().replace(/[^a-z0-9]+/g,"-").replace(/^-|-$/g,"");
const brief=e=>"- **"+one(e.name)+"** ("+e.kind+"): "+uw(e.use_when).slice(0,150)+" `id:"+e.id+"`";
// Returns {lines, extra:{path:content}}; big lists keep a compact index here and full detail in per-group files.
function body(list,dirRel,title,files){
 if(list.length<=SPLIT)return grouped(list);
 const out=["Large list ("+list.length+" entries): every entry is listed below in brief. Open the group file for full descriptions of any candidate.",""];
 for(const [label,kinds] of KIND_GROUPS){
  const g=list.filter(e=>kinds.includes(e.kind)).sort((a,b)=>Number(b.featured)-Number(a.featured)||a.name.localeCompare(b.name));
  if(!g.length)continue;
  const f=dirRel+"/"+gslug(label)+".md";
  out.push("### "+label+" ("+g.length+") - full detail: ["+f.split("/").slice(-2).join("/")+"]("+f.split("/").slice(-2).join("/")+")","");
  for(const e of g)out.push(brief(e));out.push("");
  files[f]=["# "+title+": "+label,"","Full detail for "+g.length+" entries. Back to the index: [../"+dirRel.split("/").pop()+".md](../"+dirRel.split("/").pop()+".md)","",...PROTOCOL_SHORT,...g.map(line),""].join("\n");
 }
 return out;
}
const PROTOCOL_SHORT=["Shortlist 1-3 per need, then name what you rejected in the TOOL PLAN (see ROUTER.md).",""];
const PROTOCOL=[
"## How to use this file (do not skip)","",
"1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).",
"2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.",
"3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.",
"4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.",
"5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.",
"6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.",
"7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.",""];
export function buildRoutingDocs(data,routing,schema){
 const files={},byCat={},name=Object.fromEntries(data.map(t=>[t.id,t]));
 for(const t of data)(byCat[t.category]??=[]).push(t);
 const cats=Object.keys(byCat).sort();
 const topicKeys=Object.keys(routing.topics||{});
 const topicsFor=c=>topicKeys.filter(k=>(routing.topics[k].categories||[]).includes(c));
 for(const c of cats){
  const g=routing.category_guide[c],list=byCat[c],L=[];
  L.push("# Category: "+c,"",g.summary,"","- Entries: "+list.length+" | Featured: "+list.filter(e=>e.featured).length,"- Related topics (cross-category, read these too when they match): "+(topicsFor(c).map(k=>"[`"+k+"`](../topics/"+k+".md)").join(", ")||"none"),"- Router: [ROUTER.md](../ROUTER.md)","");
  L.push(...PROTOCOL);
  L.push("## Shortlist: featured picks (read first)","");
  for(const e of list.filter(e=>e.featured).sort((a,b)=>a.name.localeCompare(b.name)))L.push(line(e));
  if(!list.some(e=>e.featured))L.push("(none flagged; scan the full list)");
  L.push("","## Full list by group (every entry in this category)","");
  L.push(...body(list,"categories/"+slug(c),c,files));
  files["categories/"+slug(c)+".md"]=L.join("\n");
 }
 for(const k of topicKeys){
  const t=routing.topics[k],list=topicMembers(data,t),L=[];
  L.push("# Topic: "+t.title,"",t.summary,"","- Entries: "+list.length+" across "+new Set(list.map(e=>e.category)).size+" categories","- Categories to also check: "+((t.categories||[]).map(c=>"[`"+c+"`](../categories/"+slug(c)+".md)").join(", ")||"none"),"- Router: [ROUTER.md](../ROUTER.md)","");
  if(t.start_here&&t.start_here.length){L.push("## Start here (editor's picks for this topic)","");for(const i of t.start_here)L.push(line(name[i]));L.push("")}
  if(t.workflow)L.push("Step-by-step guide: [`"+t.workflow+"`](../"+"../"+t.workflow+")","");
  if(t.cautions)L.push("**Cautions:** "+t.cautions,"");
  L.push(...PROTOCOL);
  L.push("## Everything tagged for this topic","");
  L.push(...body(list,"topics/"+k,t.title,files));
  files["topics/"+k+".md"]=L.join("\n");
 }
 const R=["# ROUTER: start here (for any LLM or agent)","","This repo is a catalog of "+data.length+" tools, skills, MCP servers, repos and sites in "+cats.length+" categories. Do not read `catalog/tools.json` first. Route in 3 steps.","",
 "## Step 1: classify the task","",
 "Pick ALL topics and categories that apply. Tasks often span several (for example motion video with sound = `motion` + `video-editing-and-clipping` + `audio-and-music`).","",
 "## Step 2: open the matching files","",
 "- Topic files (`routing/topics/<topic>.md`) collect every relevant entry across categories for one kind of job. Use them first when a topic matches.",
 "- Category files (`routing/categories/<category>.md`) list every entry in one category with description and when to use it.",
 "- Each file starts with a reading protocol and ends with the full list. Follow the protocol, then output a TOOL PLAN.","",
 "## Topics","","| Topic | What it covers | Entries | File |","|---|---|---|---|"];
 for(const k of topicKeys){const t=routing.topics[k];R.push("| `"+k+"` | "+one(t.title)+": "+one(t.summary).slice(0,140)+" | "+topicMembers(data,t).length+" | [topics/"+k+".md](topics/"+k+".md) |")}
 R.push("","## Categories","","| Category | Entries | What it covers | File |","|---|---|---|---|");
 for(const c of cats)R.push("| "+c+" | "+byCat[c].length+" | "+one(routing.category_guide[c].summary).slice(0,140)+" | [categories/"+slug(c)+".md](categories/"+slug(c)+".md) |");
 R.push("","## Step 3: answer with a TOOL PLAN","","```","TASK NEEDS: 1) ... 2) ...","FILES READ: topics/..., categories/...","TOOL PLAN:","need | chosen tool (url) | why it fits | how to use it here | fallback","CONSIDERED AND REJECTED: tool - reason; tool - reason","RISKS / CAUTIONS: licence, cost, consent, security","```","",
 "## Worked example: \"I need to create some motion\"","",
 "1. Open `topics/motion.md` and `categories/video-and-motion.md`; also `categories/creative-coding.md` if the output is a web animation.",
 "2. Needs: motion principles, render engine, animation library, sound, export. Pick one skill that teaches timing and easing, one renderer (Remotion or HyperFrames), one library if needed, an audio tool for sync, ffmpeg to finish.",
 "3. Output the TOOL PLAN and name rejected alternatives. Then start using the chosen tools.","",
 "## Safety rules for every task","",
 "- Do not install, pay, sign up, publish or run third-party code without the user's approval.",
 "- Obey each entry's cautions (consent for calls and recordings, FTC disclosure, licences, scraping terms).",
 "- Never put keys, tokens or personal data into this repo or into prompts.",
 "- `unverified-active` means curated, not audited. Check upstream docs.","");
 files["ROUTER.md"]=R.join("\n");
 return files;
}
export function writeRoutingDocs(data,routing,schema,dir){
 const files=buildRoutingDocs(data,routing,schema);
 fs.rmSync(dir+"/categories",{recursive:true,force:true});fs.rmSync(dir+"/topics",{recursive:true,force:true});
 for(const [f,c] of Object.entries(files)){fs.mkdirSync(dir+"/"+f.split("/").slice(0,-1).join("/"),{recursive:true});fs.writeFileSync(dir+"/"+f,c+"\n")}
 return files;
}
const compact=t=>({id:t.id,name:t.name,url:t.url,category:t.category,kind:t.kind,tags:t.tags,summary:t.description.length>140?t.description.slice(0,137)+"...":t.description,use_when:t.use_when,featured:!!t.featured});
export function buildIndexes(data,routing,schema,outDir){
 fs.mkdirSync(outDir+"/catalog/by-category",{recursive:true});
 const byCat={};for(const t of data)(byCat[t.category]??=[]).push(t);
 const cats=Object.keys(byCat).sort();
 const categories=cats.map(c=>({category:c,slug:slug(c),count:byCat[c].length,summary:routing.category_guide[c].summary,start_with:routing.category_guide[c].start_with||[],file:"/catalog/by-category/"+slug(c)+".json"}));
 fs.writeFileSync(outDir+"/catalog/categories.json",JSON.stringify({version:1,total:data.length,categories},null,1));
 for(const c of cats)fs.writeFileSync(outDir+"/catalog/by-category/"+slug(c)+".json",JSON.stringify(byCat[c],null,1));
 fs.writeFileSync(outDir+"/catalog/index.json",JSON.stringify(data.map(compact)));
 fs.writeFileSync(outDir+"/catalog/featured.json",JSON.stringify(data.filter(t=>t.featured).map(compact),null,1));
 const pub=JSON.parse(JSON.stringify(routing));for(const [k,t] of Object.entries(pub.topics||{}))t.count=topicMembers(data,routing.topics[k]).length;
 fs.writeFileSync(outDir+"/catalog/routing.json",JSON.stringify(pub,null,1));
 const L=["# Tools & Skills: full index for LLMs","","Total resources: "+data.length+". Source of truth: /catalog/tools.json. Start with the ROUTES section, then open one category file only if needed.","","## ROUTES (intent -> where to look)",""];
 const name=Object.fromEntries(data.map(t=>[t.id,t]));
 for(const r of routing.routes){L.push("- **"+r.intent+"** (keywords: "+r.keywords.join(", ")+")");L.push("  - start with: "+r.start_with.map(i=>name[i].name+" <"+name[i].url+">").join("; "));L.push("  - categories: "+r.categories.join(", ")+(r.workflow?"; workflow: /"+r.workflow:"")+(r.cautions?"; caution: "+r.cautions:""))}
 L.push("","## CATEGORIES","");
 for(const c of categories){L.push("### "+c.category+" ("+c.count+") - "+c.summary,"file: "+c.file,"");
  for(const t of byCat[c.category].filter(t=>t.featured||c.start_with.includes(t.id)))L.push("- "+t.name+" <"+t.url+"> - "+t.use_when);L.push("")}
 fs.writeFileSync(outDir+"/llms-full.txt",L.join("\n"));
}
