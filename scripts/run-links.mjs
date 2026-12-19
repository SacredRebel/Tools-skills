import {spawnSync} from "node:child_process";
// Runs the ICM link audit (scripts/links.py) against the repo tree.
// Finds python as `python` or `python3`; exits nonzero when any relative link or input path does not resolve.
const args=["scripts/links.py",".","--skip","dist","--skip","node_modules"];
for(const py of ["python","python3"]){
 const r=spawnSync(py,args,{encoding:"utf8"});
 if(r.error&&r.error.code==="ENOENT")continue;
 if(r.stdout)process.stdout.write(r.stdout);
 if(r.stderr)process.stderr.write(r.stderr);
 process.exit(r.status??1);
}
console.error("python not found: install python 3 or make `python`/`python3` available on PATH (repo tooling already requires it for scripts/lookup.py)");
process.exit(2);
