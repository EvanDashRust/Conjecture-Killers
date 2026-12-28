// Pass 387: exact terminal-preserving quotient/deletion reduction screen.
// Node.js, no dependencies. Pins are vertices 0 and 1. All controls are
// synthetic topology/algorithm tests; not a census of admissible bodies.
function Graph(n,edges){
 const a=Array.from({length:n},()=>new Set());
 for(const [x,y] of edges){if(x===y)continue;a[x].add(y);a[y].add(x)}
 return a;
}
const edgeList=a=>a.flatMap((row,i)=>[...row].filter(j=>i<j).sort((x,y)=>x-y).map(j=>[i,j]));
const clone=a=>a.map(r=>new Set(r));
const drop=(a,u,v)=>{a[u].delete(v);a[v].delete(u)};
const dyadic=x=>x>=4&&((BigInt(x)&BigInt(x-1))===0n);
function* paths(a,s,t,forbidden=new Set()){
 const used=new Set([s]),p=[s];
 function* go(v){if(v===t){yield p.slice();return}
   for(const w of a[v])if(!used.has(w)&&(!forbidden.has(w)||w===t)){
     used.add(w);p.push(w);yield* go(w);p.pop();used.delete(w);
   }}
 yield* go(s)
}
function* cycles(a){
 for(let s=0;s<a.length;s++){
   const used=new Set([s]),p=[s];
   function* go(v){if(p.length>=3&&a[v].has(s)&&p[1]<v)yield p.slice();
     for(const w of a[v])if(w>s&&!used.has(w)){
       used.add(w);p.push(w);yield* go(w);p.pop();used.delete(w);
     }}
   yield* go(s)
 }
}
const menu=a=>new Set([...paths(a,0,1)].map(p=>p.length-1));
const cycMenu=a=>new Set([...cycles(a)].map(p=>p.length));
const eq=(a,b)=>a.size===b.size&&[...a].every(x=>b.has(x));
const le=(a,b)=>[...a].every(x=>b.has(x));
function quotient(a,groups){
 const label=Array.from({length:a.length},(_,i)=>i),claimed=new Set();
 for(const U of groups){
   if(U.length<2||U.some(v=>v<2||v>=a.length))throw Error("bad group");
   for(const v of U){if(claimed.has(v))throw Error("overlap groups");claimed.add(v);label[v]=U[0]}
 }
 const representatives=[...new Set(label)].sort((x,y)=>x-y);
 const map=label.map(x=>representatives.indexOf(x));
 return Graph(representatives.length,edgeList(a).map(([x,y])=>[map[x],map[y]]))
}
// Exact spectra for a *single* identified group using original paths.
function groupSpectra(a,U){
 const S=new Set(U),count=p=>p.filter(v=>S.has(v)).length;
 const cm=new Set([...cycles(a)].filter(p=>count(p)<=1).map(p=>p.length));
 const tm=new Set([...paths(a,0,1)].filter(p=>count(p)<=1).map(p=>p.length-1));
 const swapped=new Set(),passages=new Set();
 for(let i=0;i<U.length;i++)for(let j=i+1;j<U.length;j++){
   for(const p of paths(a,U[i],U[j],S))if(p.length>=4){
     passages.add(p.length-1);cm.add(p.length-1)
   }
 }
 for(const x of U)for(const y of U)if(x!==y){
   const L=[...paths(a,0,x,S)],R=[...paths(a,1,y,S)];
   for(const p of L){const used=new Set(p);
     for(const q of R)if(q.every(v=>!used.has(v))){
       const v=p.length+q.length-2;swapped.add(v);tm.add(v)
     }
   }
 }
 return {cm,tm,passages,swapped}
}
// Maximal pinned (3,2)-core, then the connected component of both pins.
function peel(input){
 const a=clone(input),alive=new Set(a.map((_,i)=>i));
 if(a[0].size!==2||a[1].size!==2)return null;
 const q=[];for(let v=2;v<a.length;v++)if(a[v].size<3)q.push(v);
 for(let i=0;i<q.length;i++){
   const v=q[i];if(!alive.has(v)||a[v].size>=3)continue;
   alive.delete(v);
   for(const w of [...a[v]]){
     drop(a,v,w);
     if(w<2&&a[w].size<2)return null;
     if(w>=2&&alive.has(w)&&a[w].size<3)q.push(w)
   }
 }
 const seen=new Set([0]),queue=[0];
 for(let i=0;i<queue.length;i++)for(const w of a[queue[i]])if(!seen.has(w)){seen.add(w);queue.push(w)}
 if(!seen.has(1))return null;
 const ids=[...seen].sort((x,y)=>x-y),m=new Map(ids.map((v,i)=>[v,i]));
 return Graph(ids.length,edgeList(a).filter(([x,y])=>m.has(x)&&m.has(y)).map(([x,y])=>[m.get(x),m.get(y)]))
}
const strict=(a,oldN,oldE,j,jp)=>a.length+jp<oldN+j||a.length+jp===oldN+j&&edgeList(a).length+jp<oldE+j;
function literalReduction(a){
 for(const [x,y] of edgeList(a))if(x>=2&&y>=2){
   const b=clone(a);drop(b,x,y);const core=peel(b);
   if(core)return {removed:[x,y],graph:core}
 }
 return null;
}
// Complete for subgraphs of one supplied quotient, not arbitrary replacements.
// A dyadic cycle or a bad terminal path MUST lose an edge in any valid
// subgraph. Branch on every non-pin edge in a witness and peel again.
function reductionSearch(initial,old,j=0,jp=0,forbid=dyadic,target=null){
 const oldN=old.length,oldE=edgeList(old).length;
 if(target===null)target=new Set([...menu(old)].map(x=>x+j-jp).filter(x=>x>0));
 const failed=new Set();let states=0,cycleBranches=0,pathBranches=0,measureBranches=0;
 function rec(raw){
   const a=peel(raw);if(!a)return null;
   const es=edgeList(a),key=a.length+":"+JSON.stringify(es);
   if(failed.has(key))return null;
   states++;
   let witness=null;
   for(const c of cycles(a))if(forbid(c.length)){witness=c.map((v,i)=>[v,c[(i+1)%c.length]]);cycleBranches++;break;}
   if(witness===null)for(const p of paths(a,0,1))if(!target.has(p.length-1)){
     witness=p.slice(1).map((v,i)=>[p[i],v]);pathBranches++;break
   }
   if(witness===null){
     if(strict(a,oldN,oldE,j,jp))return a;
     // If no current violation but not lexicographically smaller, any
     // qualifying strict subgraph must omit at least one unpinned edge.
     witness=es;measureBranches++;
   }
   failed.add(key);
   for(const [x,y] of witness)if(x>=2&&y>=2){const b=clone(a);drop(b,x,y);const z=rec(b);if(z)return z}
   return null;
 }
 return {graph:rec(initial),states,cycleBranches,pathBranches,measureBranches}
}
function bruteSubs(initial,old,j,jp,forbid,target){
 const es=edgeList(initial),pins=es.filter(([x,y])=>x<2||y<2),free=es.filter(([x,y])=>x>=2&&y>=2);
 for(let mask=0;mask<2**free.length;mask++){
   const a=Graph(initial.length,pins.concat(free.filter((_,i)=>(mask>>i)&1)));
   // Check the port component directly, not via the peeling algorithm.
   if(a[0].size!==2||a[1].size!==2)continue;
   const S=new Set([0]),q=[0];
   for(let i=0;i<q.length;i++)for(const w of a[q[i]])if(!S.has(w)){S.add(w);q.push(w)}
   if(!S.has(1)||q.some(v=>v>=2&&a[v].size<3))continue;
   const ids=[...S].sort((x,y)=>x-y),mp=new Map(ids.map((v,i)=>[v,i]));
   const b=Graph(ids.length,edgeList(a).filter(([x,y])=>mp.has(x)&&mp.has(y)).map(([x,y])=>[mp.get(x),mp.get(y)]));
   if(!strict(b,old.length,edgeList(old).length,j,jp))continue;
   if([...cycles(b)].some(p=>forbid(p.length)))continue;
   if(!le(menu(b),target))continue;
   return b;
 }
 return null
}
function check(){
 const assert=(v,m)=>{if(!v)throw Error(m)};
 let graphMasks=0,fixtures=0,groups=0,degreeSafe=0,spectrumRows=0,literalRows=0,literalSuccess=0,searchRows=0,searchSuccess=0,states=0,cycleBranches=0,pathBranches=0,measureBranches=0;
 let seed=17;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>10)%n;};
 for(let n=4;n<=6;n++){
   const es=[];for(let x=0;x<n;x++)for(let y=x+1;y<n;y++)es.push([x,y]);
   for(let mask=0;mask<2**es.length;mask++){
     graphMasks++;
     const a=Graph(n,es.filter((_,i)=>(mask>>i)&1));
     if(a[0].size!==2||a[1].size!==2||a.slice(2).some(r=>r.size<3))continue;
     if(!menu(a).size)continue;
     fixtures++;
     const L=menu(a),reduced=literalReduction(a),brute=bruteSubs(a,a,0,0,()=>false,L);
     assert(!!reduced===!!brute,"literal completeness");literalRows++;
     if(reduced){literalSuccess++;assert(le(menu(reduced.graph),L)&&strict(reduced.graph,n,edgeList(a).length,0,0),"literal witness")}
     for(let maskU=1;maskU<2**(n-2);maskU++){
       const U=Array.from({length:n-2},(_,i)=>i+2).filter((_,i)=>(maskU>>i)&1);
       if(U.length<2)continue;
       groups++;
       const b=quotient(a,[U]),r=groupSpectra(a,U);
       assert(eq(r.cm,cycMenu(b)),"quotient cycle identity");
       assert(eq(r.tm,menu(b)),"quotient path identity");
       assert(le(r.tm,L)===le(r.swapped,L),"switched containment");
       spectrumRows++;
       const S=new Set(U),union=new Set(U.flatMap(v=>[...a[v]]).filter(v=>!S.has(v)));
       const safe=union.size>=3&&a.every((row,v)=>S.has(v)||row.size-Math.max(0,[...row].filter(u=>S.has(u)).length-1)>=(v<2?2:3));
       const actual=b[0].size===2&&b[1].size===2&&b.slice(2).every(row=>row.size>=3);
       assert(safe===actual,"degree criterion");
       if(safe)degreeSafe++;
       // Sample quotient/shift/forbidden-length variants, with artificial
       // menus too, so positive and negative search outcomes both occur.
       if(rand(5)!==0)continue;
       for(const [j,jp] of [[0,0],[2,0],[0,2]]){
         const target=new Set([...L].map(x=>x+j-jp).filter(x=>x>0&&rand(4)!==0));
         const forbid=rand(3)===0?dyadic:rand(2)===0?()=>false:x=>x===3;
         const got=reductionSearch(b,a,j,jp,forbid,target),want=bruteSubs(b,a,j,jp,forbid,target);
         assert(!!got.graph===!!want,"branch completeness");
         searchRows++;states+=got.states;cycleBranches+=got.cycleBranches;pathBranches+=got.pathBranches;measureBranches+=got.measureBranches;
         if(got.graph){searchSuccess++;assert(le(menu(got.graph),target)&&![...cycles(got.graph)].some(p=>forbid(p.length))&&strict(got.graph,n,edgeList(a).length,j,jp),"replacement witness")}
       }
     }
   }
 }
 // Additional multigroup and no-current-conflict measure branches.
 let multiRows=0,multiSuccess=0,extraMeasure=0;
 for(let rep=0;rep<1000;rep++){
   const n=7+rand(2),es=[];
   for(let x=2;x<n;x++)for(let y=x+1;y<n;y++)if(rand(3)!==0)es.push([x,y]);
   for(let pin=0;pin<2;pin++){let p=2+rand(n-2),q=2+rand(n-2);while(q===p)q=2+rand(n-2);es.push([pin,p],[pin,q]);}
   const a=Graph(n,es);if(a.slice(2).some(r=>r.size<3))continue;
   const groups=[[2,3],[4,5]],b=quotient(a,groups);
   const j=rand(3),jp=rand(3),target=new Set([...menu(a)].map(x=>x+j-jp).filter(x=>x>0));
   const forbid=rand(2)?dyadic:()=>false;
   const got=reductionSearch(b,a,j,jp,forbid,target),want=bruteSubs(b,a,j,jp,forbid,target);
   assert(!!got.graph===!!want,"multigroup completeness");multiRows++;if(got.graph)multiSuccess++;
   // A separate synthetic all-price test triggers measure-only branching.
   const b1=quotient(a,[[2,3]]),all=new Set(Array.from({length:n},(_,i)=>i+1));
   const mr=reductionSearch(b1,a,0,2,()=>false,all),mw=bruteSubs(b1,a,0,2,()=>false,all);
   assert(!!mr.graph===!!mw,"measure-only completeness");extraMeasure+=mr.measureBranches;
 }
 let rejectedOverlap=false;try{quotient(Graph(6,[]),[[2,3],[2,4]])}catch(e){rejectedOverlap=true}assert(rejectedOverlap,"overlap must reject");
 return {graphMasks,fixtures,literalRows,literalSuccess,groups,spectrumRows,degreeSafe,searchRows,searchSuccess,states,cycleBranches,pathBranches,measureBranches,multiRows,multiSuccess,extraMeasure,rejectedOverlap}
}
// Actual first-departure candidate entry point. It does not assert any
// supplied order is a certified global bound.
function screenPhysical(n,edges,groups=[],j=0,jp=0){
 if(!Number.isInteger(n)||n<4||![0,1,2].includes(j)||![0,1,2].includes(jp))throw Error("bad order or join cost");
 if(edges.some(([u,v])=>!Number.isInteger(u)||!Number.isInteger(v)||u<0||v<0||u>=n||v>=n||u===v))throw Error("bad edge");
 const a=Graph(n,edges);
 if(edgeList(a).length!==edges.length)throw Error("repeated edge");
 if(a[0].size!==2||a[1].size!==2||a.slice(2).some(r=>r.size<3)||!menu(a).size||[...cycles(a)].some(p=>dyadic(p.length)))throw Error("input must be connected ordinary degree type and dyadic-free");
 const reach=new Set([0]),qq=[0];for(let i=0;i<qq.length;i++)for(const v of a[qq[i]])if(!reach.has(v)){reach.add(v);qq.push(v)}
 if(reach.size!==n)throw Error("disconnected input");
 const b=quotient(a,groups),r=reductionSearch(b,a,j,jp);
 return {status:r.graph?"replacement":"no_replacement_in_supplied_quotient",oldOrder:n,oldSize:edgeList(a).length,oldMenu:[...menu(a)].sort((x,y)=>x-y),oldJoins:j,newJoins:jp,groups,states:r.states,cycleBranches:r.cycleBranches,pathBranches:r.pathBranches,measureBranches:r.measureBranches,replacement:r.graph?{order:r.graph.length,size:edgeList(r.graph).length,edges:edgeList(r.graph),menu:[...menu(r.graph)].sort((x,y)=>x-y)}:null};
}
if(typeof module!=="undefined"&&module.exports&&require.main!==module){
 module.exports={Graph,edgeList,menu,quotient,groupSpectra,peel,literalReduction,reductionSearch,screenPhysical,check};
}else console.log(JSON.stringify(check(),null,2));

