import test from "node:test";
import assert from "node:assert/strict";
import {spawnSync} from "node:child_process";
import fs from "node:fs";
import {lintCatalog,loadSchema} from "./validate.mjs";
const schema=loadSchema();
const real=JSON.parse(fs.readFileSync("catalog/tools.json","utf8"));
// A tiny schema so single-record tests are not tripped by category-size rules.
const tiny={...schema,categories:["Design & UI"],limits:{...schema.limits,min_per_category:1}};
const good={id:"x",name:"X",url:"https://example.com/x",category:"Design & UI",kind:"app",description:"A tool.",tags:["a","b"],use_when:"Use when you need an example tool for testing.",source:"website",status:"unverified-active",added_at:"2026-11-24",last_reviewed:null,featured:false};
const lint=(...r)=>lintCatalog(r,tiny);
test("shipped catalog is valid",()=>assert.deepEqual(lintCatalog(real,schema),[]));
test("good record passes",()=>assert.deepEqual(lint(good),[]));
test("rejects unknown category, kind and status",()=>{
 const e=lint({...good,category:"Nope",kind:"nope",status:"nope"}).join("\n");
 assert.match(e,/category/);assert.match(e,/kind/);assert.match(e,/status/)});
test("rejects use_when that repeats description",()=>assert.match(lint({...good,description:"A tool for testing things.",use_when:"Use when: A tool for testing things."}).join(),/repeats/));
test("rejects Relevant-when placeholder",()=>assert.match(lint({...good,description:"A tool for testing things.",use_when:"Relevant when: A tool for testing things."}).join(),/repeats/));
test("rejects bad dates and review before add",()=>{
 assert.match(lint({...good,added_at:"2026-13-40"}).join(),/added_at/);
 assert.match(lint({...good,last_reviewed:"2026-11-01"}).join(),/before added_at/)});
test("rejects duplicate id and url",()=>{
 const e=lint(good,{...good}).join();assert.match(e,/duplicate id/);assert.match(e,/duplicate url/)});
test("rejects source that disagrees with host",()=>assert.match(lint({...good,source:"github"}).join(),/source is github/));
test("rejects http urls, unknown fields, too few tags",()=>{
 const e=lint({...good,url:"http://example.com/x",extra:1,tags:["a"]}).join();
 assert.match(e,/https/);assert.match(e,/unknown field/);assert.match(e,/tags/)});
test("flags tiny categories",()=>assert.match(lintCatalog([good],{...tiny,limits:{...tiny.limits,min_per_category:3}}).join(),/minimum 3/));
import {lintRouting,buildIndexes,slug,buildRoutingDocs} from "./routing.mjs";
const routing=JSON.parse(fs.readFileSync("catalog/routing.json","utf8"));
test("shipped routing is valid",()=>assert.deepEqual(lintRouting(real,routing,schema),[]));
test("routing rejects unknown ids, categories and missing workflow",()=>{
 const bad={...routing,routes:[{id:"x",intent:"A long enough intent",keywords:["a","b","c"],categories:["Nope"],start_with:["nope","nope2"],workflow:"workflows/none.md"}]};
 const e=lintRouting(real,bad,schema).join("\n");
 assert.match(e,/unknown start_with/);assert.match(e,/categories must exist/);assert.match(e,/workflow file not found/)});
test("every category has a guide",()=>{for(const c of schema.categories)assert.ok(routing.category_guide[c],c)});
test("slug is stable",()=>assert.equal(slug("RAG, Memory & Documents"),"rag-memory-and-documents"));
test("buildIndexes writes compact files",()=>{
 const dir=fs.mkdtempSync("/tmp/idx-");buildIndexes(real,routing,schema,dir);
 const idx=JSON.parse(fs.readFileSync(dir+"/catalog/index.json","utf8"));
 assert.equal(idx.length,real.length);
 assert.ok(fs.existsSync(dir+"/llms-full.txt"));
 assert.equal(JSON.parse(fs.readFileSync(dir+"/catalog/categories.json","utf8")).categories.length,schema.categories.length)});

test("committed routing docs are up to date (run npm run routing)",()=>{
 const files=buildRoutingDocs(real,routing,schema);
 for(const [f,c] of Object.entries(files))assert.equal(fs.readFileSync("routing/"+f,"utf8"),c+"\n","routing/"+f+" is stale");
 const onDisk=(d)=>fs.readdirSync(d,{recursive:true}).filter(x=>x.endsWith(".md")).length;
 assert.equal(onDisk("routing/categories")+onDisk("routing/topics")+1,Object.keys(files).length,"routing/ has extra or missing files");
});
test("every catalog entry appears in its category routing file",()=>{
 const files=buildRoutingDocs(real,routing,schema);
 const byCat={};for(const [f,c] of Object.entries(files))if(f.startsWith("categories/"))(byCat[f.split("/")[1].replace(/\.md$/,"")]??=[]).push(c);
 for(const e of real)assert.ok(byCat[slug(e.category)].some(c=>c.includes("`id:"+e.id+"`")),e.id);
});
test("every topic has members and a start_here list",()=>{
 for(const [k,t] of Object.entries(routing.topics)){assert.ok(t.start_here.length>=2,k);assert.ok(buildRoutingDocs(real,routing,schema)["topics/"+k+".md"])}
});

test("repo links resolve (ICM links.py audit)",()=>{
 const r=spawnSync("node",["scripts/run-links.mjs"],{encoding:"utf8"});
 assert.equal(r.status,0,(r.stdout||"")+(r.stderr||""));
});
test("mechanical walk test passes",()=>{
 const r=spawnSync("node",["scripts/walktest.mjs"],{encoding:"utf8"});
 assert.equal(r.status,0,(r.stdout||"")+(r.stderr||""));
});
