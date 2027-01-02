// Pass 884: physical two-site split projection ledger.
// No fixture is claimed to be a dyadic-free minimum.
const A=(v,m)=>{if(!v)throw Error(m)};
const range=n=>Array.from({length:n},(_,i)=>i);
let seed=884;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
let fixture=0,paths=0,dirty=0,clean=0,cycles=0,near=0,walkCycles=0;
function test(k,mask,extra){
 // k+1 ordinary bands of two vertices, k interface pairs, no inter-band
 // edges except interfaces; both interface vertices have two neighbors per side.
 let n=(k+1)*2;
 const B=range(k+1).map(i=>[2*i,2*i+1]);
 const J=range(k).map(i=>[n+2*i,n+2*i+1]);n+=2*k;
 const old=[],edges=[],map=range(n),selected=new Map();
 const addOld=(u,v)=>old.push([u,v]);
 for(let i=0;i<=k;i++)if(extra||R(2))addOld(B[i][0],B[i][1]);
 for(let i=0;i<k;i++)for(const x of J[i])for(const y of [...B[i],...B[i+1]])addOld(x,y);
 // For selected interfaces vL is the original number, vR fresh.
 for(let i=0;i<k;i++)if(mask>>i&1)for(const v of J[i]){const w=map.length;map.push(v);selected.set(v,{w,i})}
 for(const [u,v] of old){
  let x=u,y=v;
  if(selected.has(u)){const q=selected.get(u);if(B[q.i+1].includes(v))x=q.w}
  if(selected.has(v)){const q=selected.get(v);if(B[q.i+1].includes(u))y=q.w}
  edges.push({u:x,v:y,cut:-1})
 }
 for(const [v,z] of selected)edges.push({u:v,v:z.w,cut:z.i});
 const adj=range(map.length).map(()=>[]);edges.forEach((e,j)=>{adj[e.u].push([e.v,j]);adj[e.v].push([e.u,j])});
 const oldEdge=new Set(old.map(([a,b])=>a<b?a+":"+b:b+":"+a));
 const key=(a,b)=>a<b?a+":"+b:b+":"+a;
 const selectedCount=range(k).filter(i=>mask>>i&1).length;
 function collapse(vs,repeat=false){
  const a=[];for(const v of vs){const w=map[v];if(a.at(-1)!==w)a.push(w)}
  if(repeat&&a[0]===a.at(-1))a.pop();return a;
 }
 const start=B[0][0],end=B[k][1],vs=[start],es=[],seen=new Set(vs);
 function dfsP(v){
  if(v===end){
   paths++;
   let cross=range(k).map(()=>0);for(const id of es){const z=edges[id].cut;if(z>=0)cross[z]++}
   for(let i=0;i<k;i++)A(cross[i]===((mask>>i)&1),"terminal cut parity");
   let q=collapse(vs);
   A(q.length-1===es.length-selectedCount,"exact projected walk price");
   const oe=new Set();for(let i=0;i+1<q.length;i++){const a=key(q[i],q[i+1]);A(oldEdge.has(a)&&!oe.has(a),"edge-simple old walk");oe.add(a)}
   if(new Set(q).size===q.length){clean++;return}
   dirty++;
   let extra=0,loops=0;
   for(;;){
    const seen=new Map();let l=-1,r=-1;
    for(let i=0;i<q.length;i++){if(seen.has(q[i])){l=seen.get(q[i]);r=i;break}seen.set(q[i],i)}
    if(l<0)break;A(r-l>=3,"old cycle length");
    extra+=r-l;loops++;q.splice(l+1,r-l);
   }
   A(loops<=selectedCount&&extra+q.length-1===es.length-selectedCount,"walk decomposition ledger");
   walkCycles+=loops;return;
  }
  for(const [w,id] of adj[v])if(!seen.has(w)){seen.add(w);vs.push(w);es.push(id);dfsP(w);es.pop();vs.pop();seen.delete(w)}
 }
 dfsP(start);
 for(let a=0;a<adj.length;a++){
  const vs=[a],es=[],seen=new Set(vs);
  function dfs(v){
   for(const [w,id] of adj[v]){
    if(w===a){if(vs.length<3||vs[1]>=vs.at(-1))continue;cycles++;
     const counts=range(k).map(()=>0);for(const id0 of [...es,id]){const z=edges[id0].cut;if(z>=0)counts[z]++}
     A(counts.every(c=>c===0||c===2),"cycle cut parity");
     const r=counts.filter(c=>c===2).length,proj=collapse(vs,true);
     A(new Set(proj).size===proj.length&&proj.length>=3,"old projected simple cycle");
     A(proj.length===vs.length-2*r,"cycle length shift");
     for(let i=0;i<proj.length;i++)A(oldEdge.has(key(proj[i],proj[(i+1)%proj.length])),"physical old edge");
     if(r)near++;
    }else if(w>a&&!seen.has(w)){seen.add(w);vs.push(w);es.push(id);dfs(w);es.pop();vs.pop();seen.delete(w)}
   }
  }dfs(a)
 }
 fixture++;
}
for(let t=0;t<20;t++)test(1+R(2),1+R(3),R(2));
test(2,3,1);test(1,1,1);
A(dirty>0,"dirty path countercontrol");
console.log("split fixtures "+fixture+", terminal paths "+paths+", clean "+clean+", dirty "+dirty);
console.log("simple cycles "+cycles+", crossing cycles "+near+", decomposed old cycles on dirty projected walks "+walkCycles);
console.log("PASS: parity, exact shift, simple cycle projection and dirty path countercontrol");
