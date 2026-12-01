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
 return errs;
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
 fs.writeFileSync(outDir+"/catalog/routing.json",JSON.stringify(routing,null,1));
 const L=["# Tools & Skills: full index for LLMs","","Total resources: "+data.length+". Source of truth: /catalog/tools.json. Start with the ROUTES section, then open one category file only if needed.","","## ROUTES (intent -> where to look)",""];
 const name=Object.fromEntries(data.map(t=>[t.id,t]));
 for(const r of routing.routes){L.push("- **"+r.intent+"** (keywords: "+r.keywords.join(", ")+")");L.push("  - start with: "+r.start_with.map(i=>name[i].name+" <"+name[i].url+">").join("; "));L.push("  - categories: "+r.categories.join(", ")+(r.workflow?"; workflow: /"+r.workflow:"")+(r.cautions?"; caution: "+r.cautions:""))}
 L.push("","## CATEGORIES","");
 for(const c of categories){L.push("### "+c.category+" ("+c.count+") - "+c.summary,"file: "+c.file,"");
  for(const t of byCat[c.category].filter(t=>t.featured||c.start_with.includes(t.id)))L.push("- "+t.name+" <"+t.url+"> - "+t.use_when);L.push("")}
 fs.writeFileSync(outDir+"/llms-full.txt",L.join("\n"));
}
