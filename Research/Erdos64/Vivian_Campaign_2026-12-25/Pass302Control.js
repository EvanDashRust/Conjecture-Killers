"use strict";
// Finite state certificate for selected W/V-only terminal-tree comparisons,
// with at most k V-marked unary sites. D depths 0..14; W adjacency.
const Ds=[2,6,14],MASK=32767, bits=m=>{let a=[];for(let i=0;i<=14;i++)if(m>>i&1)a.push(i);return a};
const enc=(k,d,c)=>k*32+d*4+c,dec=x=>[x>>5,(x&31)>>2,x&3],shift=x=>{let[k,d,c]=dec(x);return enc(k,d+1,c)};
const clipped=x=>{let[k,d,c]=dec(x);return k===0?d+c<=2:d+c<=3};
const attach=x=>{let[k,d,c]=dec(x);return k===0?Math.max(0,c+d-1):c+Math.max(0,d-2)};
function close(x,y){let[k,d,c]=dec(x),[l,e,f]=dec(y);if(!k&&!l)return c+f+d+e<=1;if(k&&l)return c+f+Math.max(0,d+e-2)<=1;return k?c+Math.max(0,f+d+e-1)<=1:f+Math.max(0,c+d+e-1)<=1}
function canon(P){let a=[...P].sort((a,b)=>a-b);return a.filter(x=>{let[k,d,c]=dec(x);return !a.some(y=>{if(y===x)return false;let[l,e,f]=dec(y);return l===k&&e<=d&&f<=c})})}
function step(kind,A,B){
 let a=(A.D<<1)&MASK,b=B?(B.D<<1)&MASK:0;
 if(B){for(let i of bits(a))for(let j of bits(b))if(Ds.includes(i+j))return null}
 if(kind==="D"&&Ds.some(d=>a>>d&1))return null;
 let W=kind==="W", kids=(A.W?1:0)+(B?.W?1:0);
 if(W&&(A.W||A.kids>=2))return null;
 let dirs=[A.P.map(shift)];if(B)dirs.push(B.P.map(shift));else if(kind==="W")dirs.push([0]);else if(kind==="V")dirs.push([1]);
 let P=new Set;for(let dir of dirs)for(let x of dir)if(clipped(x))P.add(x);
 if(dirs.length===2)for(let x of dirs[0])for(let y of dirs[1]){if(close(x,y))return null;let c=attach(x)+attach(y);if(c<=1)P.add(enc(1,0,c))}
 return {D:a|b|(kind==="D"?1:0),W,kids,P:canon(P)};
}
const layers=[],cap=20000;
function run(K){
 let states=[],seen=new Map,edges=[],gen=[],starts=[],calls=0;
 function add(s,children,op){calls++;if(!s)return;let k=JSON.stringify([s.D,s.W,s.kids,s.P]);if(!seen.has(k)){seen.set(k,states.length);states.push(s);edges.push([]);gen.push([op,children]);starts.push(false)}
 let i=seen.get(k);let same=children.filter(([l,_])=>l===K).map(([_,j])=>j);if(same.length)edges[i].push({same,op,children});else starts[i]=true;
 }
 if(K===0)add({D:1,W:true,kids:0,P:[0]},[],"L");else{
 for(let i=0;i<layers[K-1].states.length;i++)add(step("V",layers[K-1].states[i]),[[K-1,i]],"V");
 for(let a=1;a<=K-a;a++){let b=K-a;for(let i=0;i<layers[a].states.length;i++)for(let j=0;j<layers[b].states.length;j++)add(step("B",layers[a].states[i],layers[b].states[j]),[[a,i],[b,j]],"B")}
 }
 let cursor=0;while(cursor<states.length&&states.length<cap){let i=cursor++,A=states[i];for(let typ of ["D","W"])add(step(typ,A),[[K,i]],typ);if(K===0){for(let j=0;j<=i;j++)add(step("B",A,states[j]),[[K,i],[K,j]],"B")}else for(let j=0;j<layers[0].states.length;j++)add(step("B",A,layers[0].states[j]),[[K,i],[0,j]],"B")}
 let color=new Uint8Array(states.length),cyc=[],stack=[],found=null;
 function visit(v){if(found)return;if(color[v]===1){found=[...stack.slice(stack.indexOf(v)),v];return}if(color[v]===2)return;color[v]=1;stack.push(v);for(let e of edges[v])for(let w of e.same)visit(w);stack.pop();color[v]=2}
 for(let i=0;i<states.length;i++)visit(i);
 const hh=[];let maxh=null;if(!found&&cursor===states.length){function rec(i){if(hh[i]!=null)return hh[i];let z=starts[i]?(gen[i][1].length?1+Math.max(...gen[i][1].map(([l,j])=>layers[l].heights[j])):0):-Infinity;for(let e of edges[i])z=Math.max(z,1+Math.max(...e.children.map(([l,j])=>l===K?rec(j):layers[l].heights[j])));return hh[i]=z}maxh=Math.max(...states.map((_,i)=>rec(i)))}
 layers.push({states,edges,gen,heights:hh});
 const pump=found?found.slice(0,-1).map((v,i)=>({v,state:states[v],edge:edges[v].find(e=>e.same.includes(found[i+1]))})):null;
 return {K,states:states.length,cursor,calls,maxh,pump}
}
const pure=run(0);let states=[{D:0,W:false,kids:0,P:[]}],idx=new Map([[JSON.stringify(states[0]),0]]),out=[[]];let cursor=0;
function add(s,i,op){if(!s)return;let k=JSON.stringify(s);if(!idx.has(k)){idx.set(k,states.length);states.push(s);out.push([])}out[i].push({to:idx.get(k),op})}
while(cursor<states.length){let i=cursor++;for(let kind of ["D","W"])add(step(kind,states[i]),i,kind);for(let j=0;j<layers[0].states.length;j++)add(step("B",states[i],layers[0].states[j]),i,"B"+j)}
let indeg=states.map(()=>0);for(let es of out)for(let e of es)indeg[e.to]++;
let Q=indeg.flatMap((x,i)=>x===0?[i]:[]),h=states.map(()=>-Infinity);h[0]=0;
for(let k=0;k<Q.length;k++)for(let e of out[Q[k]]){h[e.to]=Math.max(h[e.to],h[Q[k]]+1);if(--indeg[e.to]===0)Q.push(e.to)}
if(pure.states!==6||pure.maxh!==4||pure.pump||Q.length!==states.length||Math.max(...h)!==10)throw Error("certificate mismatch");
console.log(JSON.stringify({pure:pure.states,pureHeight:pure.maxh,states:states.length,edges:out.reduce((a,b)=>a+b.length,0),acyclic:Q.length===states.length,numSort:Q.length,longest:Math.max(...h),sample:states.slice(0,8)}))