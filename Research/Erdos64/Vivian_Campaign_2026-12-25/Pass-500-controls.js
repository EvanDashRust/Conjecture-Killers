// Pass 500: ordered-band real skeleton path/geodesic controls.
const assert=(b,m)=>{if(!b)throw Error(m)};
let seed=500;function rnd(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n}
let fixtures=0,allPaths=0,railPairs=0,geoCount=0,commonTests=0,lowFull=0,nonzero=0,phaseChecks=0,lifts=0;
for(let q=0;q<4000;q++){
 let g=2**(2+rnd(5)),h=g/2,bands=1+rnd(4),adj=[[],[]],edges=[],band=Array.from({length:bands},()=>[]);
 const node=()=>{adj.push([]);return adj.length-1};
 for(let j=0;j<bands;j++){let k=2+rnd(2);for(let i=0;i<k;i++)band[j].push(node())}
 const edge=(x,y,w,kind,seam=-1)=>{assert(x!==y&&!adj[x].some(e=>e.to===y),"duplicate");let id=edges.length;edges.push({x,y,w,kind,seam});adj[x].push({to:y,id});adj[y].push({to:x,id});return id};
 const pick2=A=>{let i=rnd(A.length),j=rnd(A.length-1);if(j>=i)j++;return[A[i],A[j]]};
 // Sample a genuine internal connected graph at every band.
 for(let j=0;j<bands;j++){let v=band[j];for(let i=1;i<v.length;i++)edge(v[i],v[i-1],h*(1+rnd(2)),"I");
  if(v.length===3&&rnd(3)===0)edge(v[0],v[2],h*(1+rnd(2)),"I")}
 const aFeet=pick2(band[0]),bFeet=pick2(band.at(-1)),al=1+rnd(2),bl=1+rnd(2);
 let av=[al,q%3===0?al:1+rnd(2)],bv=[bl,q%3===0?bl:1+rnd(2)];
 av.forEach((w,i)=>edge(0,aFeet[i],w,"A"));
 bv.forEach((w,i)=>edge(bFeet[i],1,w,"B"));
 let seamWeights=[];for(let j=0;j+1<bands;j++){
  let [x,y]=pick2(band[j]),[u,v]=pick2(band[j+1]),s=1+rnd(g+1),t=q%3===0?s+h*(rnd(2)):1+rnd(g+1);
  edge(x,u,s,"S",j);edge(y,v,t,"S",j);seamWeights.push([s,t]);
 }
 // Enumerate all simple terminal skeleton routes with actual positive link weights.
 let P=[],min=Infinity,seen=new Set([0]),vs=[0],es=[];
 function dfs(x,w,ic){
  if(x===1){
   const sc=Array(bands-1).fill(0);
   for(let id of es)if(edges[id].kind==="S")sc[edges[id].seam]++;
   assert(sc.every(x=>x===1),"seam parity");
   P.push({vs:[...vs],es:[...es],w,ic});min=Math.min(min,w);return;
  }
  for(let e of adj[x])if(!seen.has(e.to)){seen.add(e.to);vs.push(e.to);es.push(e.id);dfs(e.to,w+edges[e.id].w,ic+(edges[e.id].kind==="I"?1:0));es.pop();vs.pop();seen.delete(e.to);}
 }
 dfs(0,0,0);assert(P.length>0,"missing route");allPaths+=P.length;fixtures++;
 const rail=P.filter(p=>p.ic===0);
 for(let i=0;i<rail.length;i++)for(let j=i+1;j<rail.length;j++)if(rail[i].es[0]!==rail[j].es[0]){
  assert(rail[i].vs.slice(1,-1).every(x=>!rail[j].vs.slice(1,-1).includes(x)),"rail merge");railPairs++;
 }
 const geo=P.filter(p=>p.w===min),first=new Set(geo.map(p=>p.es[0])),last=new Set(geo.map(p=>p.es.at(-1)));geoCount+=geo.length;
 if(min===h&&first.size===2){assert(geo.every(p=>p.ic===0),"nonzero-phase internal use");assert(geo.some(a=>geo.some(b=>a.es[0]!==b.es[0]&&a.vs.slice(1,-1).every(x=>!b.vs.slice(1,-1).includes(x)))),"nonzero-phase disjoint lift");nonzero++;}
 if(first.size===2&&last.size===2){
  let common=geo[0].vs.slice(1,-1).filter(x=>geo.every(p=>p.vs.includes(x)));
  if(min<=2*h){assert(common.length===0,"small-geodesic bottleneck");lowFull++}
  for(let x of common){
   let halves=geo.map(p=>{let i=p.vs.indexOf(x);return {pre:p.es.slice(0,i),suf:p.es.slice(i),a:p.vs.slice(0,i+1),b:p.vs.slice(i),wp:p.es.slice(0,i).reduce((s,e)=>s+edges[e].w,0)}});
   // Different first rails must require an internal link in at least one prefix.
   let A=halves.find(z=>z.pre.some(e=>edges[e].kind==="I")),B=halves.find(z=>z.suf.some(e=>edges[e].kind==="I"));
   assert(A&&B,"common anchor needs both internal detours");
   assert(A.a.slice(0,-1).every(y=>!B.b.includes(y)),"shortest concat intersection");
   const merged=[...A.pre,...B.suf],cost=merged.reduce((s,e)=>s+edges[e].w,0);
   assert(cost===min&&new Set(merged).size===merged.length,"geodesic concat");
   assert(merged.filter(e=>edges[e].kind==="I").length>=2&&min>2*h,"two internal links");
   commonTests++;
  }
 }
 // If all route residues vanish in the quotient, check actual short terminal and seam equality.
 if(P.every(p=>p.w%h===0)){
  assert(av[0]===av[1]&&bv[0]===bv[1],"terminal leads");
  assert(seamWeights.every(([u,v])=>u%h===v%h),"seam residue");
  assert((av[0]+bv[0]+seamWeights.reduce((s,u)=>s+u[0],0))%h===0,"phase bill");phaseChecks++;
 }
 // Unit-expand private child edges on the two rail paths to check physical double-length lift.
 if(rail.length===2&&rail[0].w===rail[1].w){
  const expand=p=>[p.vs[0],...p.es.flatMap((id,i)=>Array.from({length:edges[id].w-1},(_,j)=>"e"+id+":"+j).concat([p.vs[i+1]]))];
  const A=expand(rail[0]),B=expand(rail[1]);
  assert(A.length-1===rail[0].w&&B.length-1===rail[1].w,"weight lift");
  assert(A.slice(1,-1).every(x=>!B.slice(1,-1).includes(x)),"physical rail disjointness");lifts++;
 }
}
console.log("Ordered-band fixtures "+fixtures+"; simple terminal routes "+allPaths+"; rail disjoint pairs "+railPairs);
console.log("Shortest-route records "+geoCount+"; common-anchor two-detour tests "+commonTests+"; full-boundary small-geodesic tests "+lowFull);
console.log("Nonzero-phase disjoint geodesic fixtures "+nonzero+"; quotient phase tests "+phaseChecks+"; private unit expansions "+lifts);
console.log("All controls passed. Synthetic band geometries, not dyadic-free witnesses or full Lean replay.");
