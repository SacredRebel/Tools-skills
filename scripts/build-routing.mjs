import fs from "node:fs";
import {checkCatalog,loadSchema} from "./validate.mjs";
import {writeRoutingDocs} from "./routing.mjs";
// Regenerates the committed routing/ markdown (ROUTER.md, categories/, topics/) from catalog + routing.json.
const data=checkCatalog();
const files=writeRoutingDocs(data,JSON.parse(fs.readFileSync("catalog/routing.json","utf8")),loadSchema(),"routing");
console.log("Wrote "+Object.keys(files).length+" routing files to routing/");
