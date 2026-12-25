// Verify the only shifted negative direct-turn masks in unmerged weak order-14 family.
const fs=require("node:fs"),path=require("node:path");
const R=JSON.parse(fs.readFileSync(path.join(__dirname,"Weak14ResidualData.json"),"utf8")).profiles;let D=new Map,gap=0;
for(let [i,q] of R.entries())for(let [j,m] of q.M.entries()){
 let w=m.at(-1)-2*m[0]-1;gap=Math.max(gap,...m.slice(1).map((x,i)=>x-m[i]));
 if(w<0){let k=m.join(",");if(!D.has(k))D.set(k,{menu:m,margin:w,occurrences:[]});D.get(k).occurrences.push([i,j])}
}
if(gap!==6||D.size!==3||[...D.values()].map(x=>x.margin).sort((a,b)=>a-b).join(",")!=="-4,-2,-1")throw Error("unexpected negative menu");
console.log(JSON.stringify({gap,negative:[...D.values()]},null,2));
