// Refute a single heptagon-covered subcubic petal with one fixed bivalent root.
"use strict";
const fs = require("fs");
const {extensions} = require("../heptagon_patch_closure.js");

const root = Array.from({length:7},(_,v)=>[(v+6)%7,(v+1)%7]);
const depth = Number(process.argv[2] || 15);
const output = process.argv[3];
const nodes=[];
let open=null;

function check(g,remaining) {
    if (!remaining) { open=g; return null; }
    let best, site;
    for (let v=1; v<g.length; v++) {
        if (g[v].length!==2) continue;
        const options=extensions(g,v,false).filter(h=>h[0].length===2);
        if (!best || options.length<best.length) { best=options; site=v; }
        if (!options.length) break;
    }
    if (!best) { open=g; return null; }
    const i=nodes.length;
    nodes.push({g,site,children:[]});
    for (const h of best) {
        const j=check(h,remaining-1);
        if (j===null) return null;
        nodes[i].children.push(j);
    }
    return i;
}

const result=check(root,depth);
console.log(JSON.stringify({refuted:result!==null,nodes:nodes.length,
    leaves:nodes.filter(s=>!s.children.length).length,
    maxOrder:Math.max(...nodes.map(s=>s.g.length)),openOrder:open?.length}));
if (output && result!==null) {
    fs.writeFileSync(output,JSON.stringify({root:"ring-bivalent-0",depth,nodes}));
}
