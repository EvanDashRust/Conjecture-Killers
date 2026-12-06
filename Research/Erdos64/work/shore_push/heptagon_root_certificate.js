/* A negative proof is a tree of named partial physical graphs and one deficient
   site per node. The verifier can recover all children without the chooser. */
"use strict";
const fs=require("fs");
const {choose}=require("./heptagon_patch_closure.js");
const name=process.argv[2]||"theta", depth=Number(process.argv[3]||12);
const mark=name==="marked"?[0,1]:null;
const pole=name.startsWith("pole")?0:null;
const root=name==="theta"?[[2,3,7],[2,6,10],[0,1],[0,4],[3,5],[4,6],[5,1],[0,8],[7,9],[8,10],[9,1]]:
    Array.from({length:7},(_,i)=>[(i+6)%7,(i+1)%7]);
const nodes=[], counts=[],orders={};
function visit(g,d) {
    if(!d){
        if(process.env.HEPTAGON_FRONTIER)fs.writeFileSync(process.env.HEPTAGON_FRONTIER,JSON.stringify({root:name,depth,frontier:g,nodes:nodes.length,complete:false}));
        return null;
    }
    const {best,site}=choose(g,false,mark,pole,name==="pole-full");
    if(best===null){
        if(process.env.HEPTAGON_FRONTIER)fs.writeFileSync(process.env.HEPTAGON_FRONTIER,JSON.stringify({root:name,depth,frontier:g,nodes:nodes.length,complete:true}));
        return null;
    }
    const key=nodes.length;
    nodes.push({g:g.map(a=>[...a]),site,children:[]});
    counts[depth-d]=(counts[depth-d]||0)+1;
    orders[g.length]=(orders[g.length]||0)+1;
    for(const h of best) {
        const id=visit(h,d-1);
        if(id===null)return null;
        nodes[key].children.push(id);
    }
    return key;
}
const result=visit(root,depth);
if(result===null) throw Error("open branch within search depth");
console.log(JSON.stringify({root:name,depth,nodes:nodes.length,counts,orders}));
if(process.argv[4])fs.writeFileSync(process.argv[4],JSON.stringify({root:name,depth,nodes})+"\n");
