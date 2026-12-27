// Pass 294: exhaustive binary triangle-run block construction through 17 triangles.
// This tests exact intersections, terminal degrees, wheel caps and order accounting.
"use strict";
const assert=(v,m)=>{if(!v)throw Error(m)};
let tested=0,blocks=0,skips=0,wheels=0,maxBlocks=0,maxTriangles=17;
function make(bits){
 const m=bits.length+2,ts=[[0,1,2]],e=[1,2];
 for(let i=0;i<bits.length;i++){let w=i+3;ts.push([e[0],e[1],w]);e[bits[i]]=w}
 ts.push([e[0],e[1],m+1]);return ts;
}
function sub(ts,a,b){
 let adj=new Map();for(let i=a;i<=b;i++){let t=ts[i];for(let v of t)if(!adj.has(v))adj.set(v,new Set);for(let x=0;x<3;x++)for(let y=x+1;y<3;y++){adj.get(t[x]).add(t[y]);adj.get(t[y]).add(t[x])}}
 let deg2=[...adj].filter(([v,n])=>n.size===2).map(([v])=>v);
 assert([...adj.values()].every(x=>x.size>=2),"min degree");
 assert(deg2.length===2,"two ears");
 let s=ts[a].find(v=>!ts[a+1].includes(v)),t=ts[b].find(v=>!ts[b-1].includes(v));
 assert(deg2.includes(s)&&deg2.includes(t)&&s!==t,"exact end ears");
 assert(!adj.get(s).has(t),"cap must be new edge");
 return {adj,s,t};
}
function connectedWithout(adj,del){
 let keep=[...adj.keys()].filter(x=>!del.includes(x));if(keep.length===0)return true;
 let seen=new Set([keep[0]]),q=[keep[0]];
 for(let i=0;i<q.length;i++)for(let v of adj.get(q[i]))if(!seen.has(v)&&!del.includes(v)){seen.add(v);q.push(v)}
 return seen.size===keep.length;
}
function test(bits){
 let ts=make(bits),m=ts.length,runs=[];
 for(let i=0;i<bits.length;i++){if(!runs.length||bits[i]!==runs.at(-1).bit)runs.push({bit:bits[i],a:i+1,b:i+1});else runs.at(-1).b=i+1}
 let R=Math.max(1,...runs.map(r=>r.b-r.a+1)),q=runs.length;
 for(let r of runs)if(r.b>r.a){
  let z=sub(ts,r.a,r.b),hub=ts[r.a].find(v=>Array.from({length:r.b-r.a+1},(_,j)=>ts[r.a+j]).every(t=>t.includes(v)));
  assert(hub!==undefined&&z.adj.get(hub).size===z.adj.size-1,"wheel hub");z.adj.get(z.s).add(z.t);z.adj.get(z.t).add(z.s);
  let vs=[...z.adj.keys()];for(let i=0;i<vs.length;i++)for(let j=i+1;j<vs.length;j++)assert(connectedWithout(z.adj,[vs[i],vs[j]]),"wheel 3-connected");wheels++;
 }
 let pieces=[];
 if(q<=2)pieces.push([0,m-1]);
 else{
  pieces.push([0,runs[0].b]);let j=2;
  while(j+3<q){pieces.push([runs[j].a,runs[j+1].b]);j+=3;}
  pieces.push([runs[j].a,m-1]);
 }
 let all=[],last=null,used=new Set();
 for(let [a,b] of pieces){
  assert(b-a+1>=2&&b-a+1<=3*R+1,"block size");
  let z=sub(ts,a,b);blocks++;
  if(last){
   assert(last.t===z.s,"shared terminal");
   let cross=[...z.adj.keys()].filter(x=>used.has(x));
   assert(cross.length===1&&cross[0]===z.s,"private blocks");
   skips+=a-last.b-1;
   assert(a-last.b-1<=R,"bounded skipped run");
  }else assert(z.s===0,"root start");
  for(let v of z.adj.keys())used.add(v);
  last={...z,b};all.push(z);
 }
 assert(last.t===m+1,"root end");assert(m<=pieces.length*(4*R+1),"order bound");
 tested++;maxBlocks=Math.max(maxBlocks,pieces.length);
}
for(let m=2;m<=maxTriangles;m++)for(let mask=0;mask<2**(m-2);mask++)test(Array.from({length:m-2},(_,i)=>mask>>i&1));
console.log({tested,maxTriangles,blocks,maxBlocks,skips,wheels});
