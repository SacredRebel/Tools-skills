import fs from "node:fs";
// The mechanical half of the ICM walk test: can a cold agent orient from the files alone?
// The judgment half (does the routing actually make sense) stays a human/agent ritual.
const NL=String.fromCharCode(10);
let fails=[];
const need=(cond,msg)=>{if(!cond)fails.push(msg)};
const lines=(f)=>fs.readFileSync(f,"utf8").split(NL).length;
const count=(hay,needle)=>hay.split(needle).length-1;

need(fs.existsSync("AGENTS.md"),"AGENTS.md missing at root");
if(fs.existsSync("AGENTS.md")){
 need(lines("AGENTS.md")<=160,"AGENTS.md is "+lines("AGENTS.md")+" lines - entry files route, they do not hold content (budget 160)");
 need(fs.readFileSync("AGENTS.md","utf8").includes("routing/ROUTER.md"),"AGENTS.md does not point at routing/ROUTER.md - the entry-to-router chain is broken");
}
need(fs.existsSync("llms.txt"),"llms.txt missing");
need(fs.existsSync("routing/ROUTER.md"),"routing/ROUTER.md missing");
if(fs.existsSync("routing/ROUTER.md")){
 const n=count(fs.readFileSync("routing/ROUTER.md","utf8"),"topics/");
 need(n>=3,"ROUTER.md links fewer than 3 topics - a cold agent cannot branch from it");
}
for(const d of ["catalog","routing","pipelines","workflows","research-briefings","scripts"])
 need(fs.existsSync(d+"/CONTEXT.md"),d+"/CONTEXT.md missing - folder has no contract (ICM invariant 4)");

if(fs.existsSync("research-briefings")){
 const cols=fs.readdirSync("research-briefings",{withFileTypes:true}).filter(x=>x.isDirectory()).map(x=>x.name);
 const idx="research-briefings/_index.md";
 if(cols.length){
  need(fs.existsSync(idx),"research-briefings/_index.md missing - run: python scripts/index.py research-briefings");
  if(fs.existsSync(idx)){
   const c=fs.readFileSync(idx,"utf8");
   for(const col of cols)need(c.includes(col),"research-briefings/_index.md is stale: collection '"+col+"' not listed - regenerate with python scripts/index.py research-briefings");
  }
 }
}

if(fails.length){console.error("walk test FAIL:");for(const f of fails)console.error(" - "+f);process.exit(1)}
console.log("walk test pass: entry files, folder contracts and briefing index all in place");
