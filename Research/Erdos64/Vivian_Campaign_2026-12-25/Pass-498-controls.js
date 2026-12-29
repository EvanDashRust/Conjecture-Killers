// Pass 498: physical disjoint exact forest, arm assignment and coverage bookkeeping.
const assert=(b,m)=>{if(!b)throw Error(m)};
let seed=498;function rnd(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n}
let fixtures=0,routes=0,chainChecks=0,armChecks=0,gateChecks=0,assignmentGain=0,maxP=0;
for(let q=0;q<650;q++){
 let adj=[[]],parts=[],pieceRoots=[],spine=[0],p0=0;
 const node=()=>{adj.push([]);return adj.length-1};
 function edge(a,b){assert(a!==b&&!adj[a].includes(b),"bad edge");adj[a].push(b);adj[b].push(a)}
 function unit(a,b){edge(a,b);return {kind:"E",a,b,k:1,verts:new Set([a,b])}}
 function series(ch){return{kind:"S",a:ch[0].a,b:ch.at(-1).b,k:ch.reduce((n,z)=>n+z.k,0),ch,verts:new Set(ch.flatMap(z=>[...z.verts]))}}
 function make(a,b,k,dep){
  if(k===1)return unit(a,b);
  if(k>=3&&dep<4&&rnd(3)===0){
   const P={kind:"P",a,b,k,dep,id:parts.length};parts.push(P);
   P.ch=Array.from({length:2},()=>{let x=node(),y=node();return series([unit(a,x),make(x,y,k-2,dep+1),unit(y,b)])});
   P.verts=new Set(P.ch.flatMap(z=>[...z.verts]));return P;
  }
  let j=1+rnd(k-1),x=node();return series([make(a,x,j,dep),make(x,b,k-j,dep)]);
 }
 const ch=[];let prev=0,segmentCount=3+rnd(5);
 for(let l=0;l<segmentCount;l++){
  let end=node();
  if(l%2===0){let k=2+rnd(8);let root=make(prev,end,k,0);root.tag=pieceRoots.length;pieceRoots.push(root);p0+=k-1;ch.push(root)}
  else{let k=1+rnd(4),v=prev,tail=[];for(let i=0;i<k;i++){let u=i===k-1?end:node();tail.push(unit(v,u));v=u}ch.push(tail.length===1?tail[0]:series(tail))}
  prev=end;spine.push(prev);
 }
 const root=series(ch),d=root.k,L=1+rnd(6),internal=new Set();
 for(let p of pieceRoots)for(let w of p.verts)if(w!==p.a&&w!==p.b){assert(!internal.has(w),"piece intersection");internal.add(w)}
 const fixed=adj.map((a,i)=>a.length===2&&i!==root.a&&i!==root.b&&!internal.has(i)&&rnd(2)===0?i:-1).filter(i=>i>=0);
 const p=p0+fixed.length;
 function enumR(x){
  if(x.kind==="E")return[{v:[x.a,x.b],vis:[],prob:1}];
  if(x.kind==="P"){let rr=[];for(let j=0;j<2;j++)for(let r of enumR(x.ch[j]))rr.push({v:r.v,vis:[{id:x.id,branch:j,at:0,k:x.k,dep:x.dep},...r.vis],prob:r.prob/2});return rr;}
  let rr=[{v:[x.a],vis:[],prob:1}];
  for(let child of x.ch){let out=[];for(let l of rr)for(let r of enumR(child)){const at=l.v.length-1;out.push({v:[...l.v,...r.v.slice(1)],vis:[...l.vis,...r.vis.map(u=>({...u,at:u.at+at}))],prob:l.prob*r.prob})}rr=out;if(rr.length>20000)throw Error("fixture size")}
  return rr;
 }
 let rr=enumR(root),sumP=0,sumR=0,sumB=0,Jmean=0,Pvisit=Array(parts.length).fill(0),Egate=Array(adj.length).fill(0);
 const allB=adj.map((a,i)=>a.length===2&&internal.has(i)?i:-1).filter(i=>i>=0).concat(fixed);
 for(let r of rr){
  sumP+=r.prob;routes++;assert(r.v.length===d+1&&new Set(r.v).size===r.v.length,"real scaffold");
  const direct=new Set(fixed.map(w=>r.v.indexOf(w))),marked=new Set(direct);
  let out=new Map(),incoming=new Map(),E=[];
  for(let v of r.vis){assert(!out.has(v.at)&&!incoming.has(v.at+v.k),"unique starts/ends");out.set(v.at,v);incoming.set(v.at+v.k,v);Pvisit[v.id]+=r.prob;E.push(v)}
  // The endpoint graph must be split by exact-piece boundaries:
  // shared poles in the global route are deliberately excluded from each local graph.
  let rcount=0,localB=0,localP=0,assigned=new Set();
  for(let piece of pieceRoots){
   const a=r.v.indexOf(piece.a),b=r.v.indexOf(piece.b);
   assert(a>=0&&b-a===piece.k,"piece traversal");
   const edges=E.filter(z=>z.at>=a&&z.at+z.k<=b),succ=new Map(),pred=new Map(),vertices=new Set();
   for(let z of edges){succ.set(z.at,z);pred.set(z.at+z.k,z);vertices.add(z.at);vertices.add(z.at+z.k)}
   let uses=new Map(),before=rcount;
   function pick(i,z){assert(i!==a&&i!==b&&!assigned.has(i),"arm at invalid position");assert(i===z.at||i===z.at+z.k,"wrong endpoint");assigned.add(i);uses.set(z.id,1+(uses.get(z.id)||0));marked.add(i)}
   for(let x of vertices)if(!pred.has(x)){
    let list=[x],ar=[];while(succ.has(x)){let z=succ.get(x);ar.push(z);x=z.at+z.k;list.push(x)}
    assert(ar.length>0,"empty chain");
    let left=list[0]===a,right=list.at(-1)===b;
    if(left){for(let j=1;j<list.length;j++)if(list[j]!==b)pick(list[j],ar[j-1])}
    else if(right){for(let j=0;j+1<list.length;j++)pick(list[j],ar[j])}
    else {for(let j=0;j+1<list.length;j++)pick(list[j],ar[j]);pick(list.at(-1),ar.at(-1));rcount++}
    chainChecks++;
   }
   let dup=[...uses.values()].filter(x=>x===2).length;
   assert([...uses.values()].every(x=>x<=2)&&dup===rcount-before,"matching multiplicity and minimum");
   // Non-endpoint positions are genuine bivalents in the physical exact piece.
   for(let i=a+1;i<b;i++){
    if(vertices.has(i)){assert(assigned.has(i)&&adj[r.v[i]].length>=3,"nonbivalent arm");localP++}
    else{assert(adj[r.v[i]].length===2,"direct bivalent");direct.add(i);marked.add(i);localB++}
   }
   armChecks+=uses.size;
  }
  assert(marked.size===p&&localP+localB+fixed.length===p,"constant marks");
  assert(rcount<=localP/2,"conflict matching");assignmentGain+=localP/2-rcount;
  sumR+=r.prob*rcount;sumB+=r.prob*direct.size;
  assert(2*p-rcount>=(3*p+direct.size)/2-1e-12,"coverage score");
  let J=r.vis.reduce((j,v)=>Math.max(j,v.dep+1),0);Jmean+=r.prob*J;
  for(let w of allB){
   let ok=r.v.includes(w);
   if(!ok)for(let v of r.vis)if(v.k<=L){let z=parts[v.id];if(w!==z.a&&w!==z.b&&z.ch[1-v.branch].verts.has(w)){ok=true;break}}
   if(ok)Egate[w]+=r.prob;
  }
 }
 assert(Math.abs(sumP-1)<1e-12,"probability");assert(sumR<=(p-sumB)/2+1e-10,"average matching");maxP=Math.max(maxP,p);
 for(let z of parts)assert(Math.abs(Pvisit[z.id]-2**(-z.dep))<1e-12,"forest occurrence");
 assert(Jmean<=(parts.length?Math.ceil(Math.log2(parts.length))+2:0)+1e-12,"forest depth");
 for(let w of allB){
  let s=parts.filter(z=>z.k>L&&z.a!==w&&z.b!==w&&z.verts.has(w)).length;
  assert(Math.abs(Egate[w]-2**(-s))<1e-12,"forest gate");gateChecks++;
 }
 fixtures++;
}
let algebra=0;
for(let i=0;i<50000;i++){
 let d=100+rnd(1000000),e=(1+rnd(30))/100,n=d-1,p=Math.ceil((2/3+e)*n);if(p>n)continue;
 let K=2**Math.floor(Math.log2(e*n/16));if(K<1)continue;
 assert(3*p/4-n/2+1-2*K>=e*d/2-1e-8,"coverage threshold");
 assert(K>e*n/32&&K<=e*n/16,"dyadic cutoff");
 let M=rnd(100),Z=d*(M+1),T=2**Math.ceil(Math.log2(Z**(2/3))),L=Math.floor(Math.sqrt(T/2));
 assert(d*M/(L+1)<=Math.sqrt(2)*Z**(2/3)+1e-8,"optimized depth bill");
 algebra++;
}
console.log("Scaffold fixtures "+fixtures+"; actual routes "+routes+"; largest marked count "+maxP);
console.log("Endpoint-chain assignments "+chainChecks+"; selected spare-part ledgers "+armChecks+"; total improvement over crude matching bound "+assignmentGain);
console.log("Forest ancestry gates "+gateChecks+"; coverage/optimization arithmetic "+algebra);
console.log("All controls passed. Synthetic physical exact forest/bookkeeping only; no graph-level Lean or dyadic-free witness claim.");
