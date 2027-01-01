// Pass759 local template and middle-deletion controls.
// Every test is supplementary to the structural proof.
function add(g,a,b){g[a].push(b);g[b].push(a)}
function rem(g,a,b){g[a].splice(g[a].indexOf(b),1);g[b].splice(g[b].indexOf(a),1)}
function pathLen(g,a,b,l){let seen=Array(g.length).fill(false);seen[a]=true;
 function go(x,d){if(x===b)return d===l;if(d>=l)return false;
  for(let y of g[x])if(!seen[y]){seen[y]=true;if(go(y,d+1))return true;seen[y]=false}return false}
 return go(a,0)
}
function shapeSingle(leaves,petals,branches){
 let g=Array.from({length:5},()=>[]);for(let i=0;i<4;i++)add(g,i,i+1);
 let depths=Array(5).fill(-1);function v(d){g.push([]);depths.push(d);return g.length-1}
 let a=v(1);add(g,0,a);
 for(let i=0;i<leaves;i++)add(g,a,v(2));
 for(let i=0;i<petals;i++){let b=v(2),c=v(2);add(g,a,b);add(g,a,c);add(g,b,c)}
 for(let k of branches){let b=v(2);add(g,a,b);for(let i=0;i<k;i++)add(g,b,v(3))}
 return {g,depths}
}
function shapeDouble(l,r){
 let g=Array.from({length:5},()=>[]);for(let i=0;i<4;i++)add(g,i,i+1);
 let depths=Array(5).fill(-1);function v(d){g.push([]);depths.push(d);return g.length-1}
 let a=v(1),b=v(1);add(g,0,a);add(g,0,b);add(g,a,b);
 for(let i=0;i<l;i++)add(g,a,v(2));
 for(let i=0;i<r;i++)add(g,b,v(2));
 return {g,depths}
}
let templates=[];for(let l=0;l<=3;l++)for(let t=0;t<=2;t++)for(let p of [[],[1],[2],[3],[1,1],[1,2],[2,2],[1,1,1]])templates.push(shapeSingle(l,t,p));
for(let l=0;l<=3;l++)for(let r=0;r<=3;r++)templates.push(shapeDouble(l,r));
function checkTemplates(forbid8){
 let trials=0,forbid=0,completed=0,validGeo=0,first=null,valid4=0;
 for(let {g,depths} of templates){
  function go(i){
   if(i===g.length){completed++;
    // Verify the full tail is geodesic from 0.
    let dist=Array(g.length).fill(Infinity),q=[0];dist[0]=0;
    for(let h=0;h<q.length;h++)for(let w of g[q[h]])if(dist[w]===Infinity){dist[w]=dist[q[h]]+1;q.push(w)}
    if(dist.slice(0,5).some((d,j)=>d!==j))return;
    validGeo++;if(!first)first=g.map(a=>a.slice());return
   }
   let max=depths[i]+1;
   for(let m=0;m<(1<<max);m++){
    let opt=[];for(let j=1;j<=max;j++)if(m&(1<<(j-1)))opt.push(j);
    if(g[i].length+opt.length<3)continue;trials++;
    let used=[],ok=true;
    for(let j of opt){if(pathLen(g,i,j,3)||(forbid8&&pathLen(g,i,j,7))){ok=false;forbid++;break}add(g,i,j);used.push(j)}
    if(ok)go(i+1);
    for(let j of used)rem(g,i,j)
   }
  }
  go(5)
 }
 return {templates:templates.length,trials,forbid,completed,validGeo,first};
}
let safe=checkTemplates(true);
if(safe.completed)throw Error("unexpected full-star completion "+JSON.stringify(safe));
console.log("square-and-octagon-free controls",JSON.stringify(safe));
let only4=checkTemplates(false);
console.log("square-only negative controls",JSON.stringify(only4));
// Middle-deletion control: fix an actual longest path and one extra site,
// enumerate compatible chords and adjacencies. Check residual components,
// not a graph-order proof.
function hasPath(g,k,allowed=null){function go(x,s,d){if(d===k)return true;for(let y of g[x])if(!(s&(1<<y))&&(!allowed||allowed.has(y))&&go(y,s|(1<<y),d+1))return true;return false}
 return g.some((_,i)=>(!allowed||allowed.has(i))&&go(i,1<<i,1))}
function pentagon(g,allowed){for(let a of allowed)for(let b of g[a])if(allowed.has(b)){const seen=new Set([a,b]);function go(x,d){if(d===4)return g[x].includes(a);for(let y of g[x])if(allowed.has(y)&&!seen.has(y)){seen.add(y);if(go(y,d+1))return true;seen.delete(y)}return false}
 if(go(b,1))return true}return false}
for(let p=6;p<=9;p++){
 let g=Array.from({length:p+1},()=>[]);for(let i=0;i<p-1;i++)add(g,i,i+1);
 let edges=[];for(let i=0;i<g.length;i++)for(let j=i+1;j<g.length;j++)if(!g[i].includes(j))edges.push([i,j]);
 let retained=new Set([0,1,p-2,p-1,p]),checked=0;
 function walk(k){
  if(k===edges.length){if(!g[p].length)return;checked++;
   if(hasPath(g,p===9?8:6,retained))throw Error("residual path "+p);
   if(p<=8&&pentagon(g,retained))throw Error("residual pentagon "+p);
   return}
  walk(k+1);
  let [a,b]=edges[k];
  if(pathLen(g,a,b,3)||pathLen(g,a,b,7))return;
  add(g,a,b);if(!hasPath(g,p+1))walk(k+1);rem(g,a,b)
 }
 walk(0);console.log("middle deletion path sites",p,"controls",checked);
}
console.log("PASS");