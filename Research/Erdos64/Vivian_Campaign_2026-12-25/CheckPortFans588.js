// Topological control for nested power fans. The generated expansions are NOT
// dyadic-free; checks concern actual privacy, localization, and surviving blocks.
let rng=7194661;
function rand(n){rng=(Math.imul(rng,1664525)+1013904223)>>>0;return rng%n;}
function shuffle(a){for(let i=a.length-1;i>0;i--){let j=rand(i+1);[a[i],a[j]]=[a[j],a[i]];}return a;}
function check(x,m){if(!x)throw Error(m);}
let total=0,rails=0,banks=0,incident=0,comparisons=0,spokes=0,rootcases=0;
for(let trial=0;trial<100;trial++){
 let nv=4;const edges=[],occ=[];
 function edge(a,b){let i=edges.length;edges.push([a,b]);return i;}
 function build(a,b,depth,parent){
  const x=nv++,z=nv++,v=[a,b,x,z],o={v,ports:[a,b],parent,slots:[],es:new Set(),vs:new Set(v)};
  occ.push(o);
  const pairs=[[a,x],[a,z],[b,x],[b,z],[x,z]],chosen=depth>0?shuffle([0,1,2,3,4]).slice(0,1+rand(2)):[];
  for(let i=0;i<pairs.length;i++){
   let [u,w]=pairs[i],s={a:u,b:w,es:new Set(),vs:new Set([u,w])};
   if(chosen.includes(i)){let q=build(u,w,depth-1,o);s.child=q;for(let e of q.es)s.es.add(e);for(let p of q.vs)s.vs.add(p);}
   else if(rand(3)===0){let m=nv++;s.vs.add(m);s.es.add(edge(u,m));s.es.add(edge(m,w));}
   else s.es.add(edge(u,w));
   for(let e of s.es)o.es.add(e);for(let p of s.vs)o.vs.add(p);o.slots.push(s);
  }return o;
 }
 // True 2-connected exterior: two top bodies sharing only their ports.
 build(0,1,2,null);build(0,1,1,null);edge(0,2);edge(2,1);edge(0,3);edge(3,1);
 const adj=Array.from({length:nv},()=>[]);for(let i=0;i<edges.length;i++){const [u,v]=edges[i];adj[u].push([v,i]);adj[v].push([u,i]);}
 function path(start,end,omit){
  let seen=new Set([start]),p=[start],es=[];
  function dfs(u){if(u===end)return true;for(let [v,e] of shuffle(adj[u].slice()))if(v!==omit&&!seen.has(v)){seen.add(v);p.push(v);es.push(e);if(dfs(v))return true;p.pop();es.pop();}return false;}
  return dfs(start)?{p,es}:null;
 }
 function blocks(deleted){
  const disc=Array(nv).fill(0),low=Array(nv).fill(0),stack=[],result=Array(edges.length).fill(-1);let time=0,idx=0;
  function visit(u,pe){disc[u]=low[u]=++time;for(let [v,e] of adj[u])if(v!==deleted&&e!==pe){if(!disc[v]){stack.push(e);visit(v,e);low[u]=Math.min(low[u],low[v]);if(low[v]>=disc[u]){let j;do{j=stack.pop();result[j]=idx;}while(j!==e);idx++;}}else if(disc[v]<disc[u]){low[u]=Math.min(low[u],disc[v]);stack.push(e);}}}
  for(let i=0;i<nv;i++)if(i!==deleted&&!disc[i])visit(i,-1);return result;
 }
 function inBlock(es,deleted,ob){if(!es.length)return;const c=blocks(deleted),surv=ob.v.filter(x=>x!==deleted),core=path(surv[0],surv[1],deleted);check(core&&core.es.length,"core path");const b=c[core.es[0]];check(core.es.every(e=>c[e]===b),"core not a block");check(es.every(e=>c[e]===b),"fan outside common block");}
 function keepOutside(bank,R,insideEs){const rail=R.p,es=R.es;let comp=0,lab=new Map([[rail[0],0]]);
  for(let i=0;i<es.length;i++){if(insideEs.has(es[i]))comp++;lab.set(rail[i+1],comp);}
  const groups=new Map();
  for(let t of bank){if(t.es.some(e=>insideEs.has(e)))continue;let c=lab.get(t.p.at(-1));if(!groups.has(c))groups.set(c,[]);groups.get(c).push(t);}
  const lists=[...groups.values()].sort((a,b)=>b.length-a.length);return lists[0]||[];
 }
 for(let P of occ)for(let y of P.v){
  const ends=P.v.filter(v=>v!==y),u=ends[0],v=ends[1];
  for(let rep=0;rep<3;rep++){
   const R=path(u,v,y);check(R,"rail");rails++;
   const footset=new Set(R.p),candidates=[];
   function search(p,es){const w=p.at(-1);if(footset.has(w)){if([1,2,4,8].includes(es.length))candidates.push({p:p.slice(),es:es.slice()});return;}
     if(es.length>=8||candidates.length>1000)return;
     for(let [a,e] of adj[w])if(!p.includes(a)){p.push(a);es.push(e);search(p,es);p.pop();es.pop();}
   }search([y],[]);
   for(let t of candidates)check(P.v.includes(t.p.at(-1)),"non-skeleton foot");
   // Components after removing y and all rail vertices, plus their true original feet.
   const cmap=new Map(),feet=new Map();let cc=0;
   for(let i=0;i<nv;i++)if(i!==y&&!footset.has(i)&&!cmap.has(i)){
    const q=[i];cmap.set(i,cc);const f=new Set();
    for(let j=0;j<q.length;j++)for(let [w] of adj[q[j]]){if(footset.has(w))f.add(w);else if(w!==y&&!cmap.has(w)){cmap.set(w,cc);q.push(w);}}
    feet.set(cc,f);cc++;
   }
   for(let mode of ["distinct","components","direct"]){
    const bank=[],used=new Set(),usedFeet=new Set(),usedComp=new Set(),representatives=new Set();
    for(let t of shuffle(candidates.slice())){
     const f=t.p.at(-1),internal=t.p.slice(1,-1);
     if(internal.some(x=>used.has(x)))continue;
     if(mode==="direct"&&t.es.length!==1)continue;
     if(mode==="distinct"&&usedFeet.has(f))continue;
     if(mode==="components"){
      if(!internal.length)continue;const c=cmap.get(internal[0]);if(usedComp.has(c))continue;
      const r=[...(feet.get(c)||[])].find(x=>!representatives.has(x));if(r===undefined)continue;
      usedComp.add(c);representatives.add(r);
     }
     for(let x of internal)used.add(x);usedFeet.add(f);bank.push(t);
    }
    banks++;spokes+=bank.length;
    // The special incident slot: no rail edge, at most one spoke through it.
    const ext = new Set(edges.map((_,i)=>i).filter(i=>!P.es.has(i))); const incidentNetworks=P.slots.filter(s=>s.a===y||s.b===y);if(P.ports.includes(y))incidentNetworks.push({es:ext}); for(let s of incidentNetworks){
     check(!R.es.some(e=>s.es.has(e)),"rail entered incident slot");
     check(bank.filter(t=>t.es.some(e=>s.es.has(e))).length<=1,"multiple incident spokes");incident++;
    }
    // Entire exterior outside P: at most 2 spokes cross, at most two rail pieces.
    if(P.ports.includes(y))continue; const outside=new Set(edges.map((_,i)=>i).filter(i=>!P.es.has(i)));
    const local=keepOutside(bank,R,outside);check(2*local.length>=bank.length-2,"body locality");
    for(let Q of occ)if(Q!==P){
     let child=Q;while(child&&child.parent!==P)child=child.parent;
     let ancestor=P;while(ancestor&&ancestor.parent!==Q)ancestor=ancestor.parent;
     // If P below Q in a slot incident with Q receiver the reverse claim is not made.
     for(let z of Q.v.slice(2)){
      if(ancestor){let s=Q.slots.find(s=>s.child===ancestor);if(s.a===z||s.b===z)continue;}
      // For incomparable P,Q all local spokes survive. If Q below P select one
      // side outside the containing slot. If P lies below Q in nonincident
      // slot, all P-local spokes survive.
      let kept=local;
      if(child){let s=P.slots.find(s=>s.child===child);kept=keepOutside(local,R,s.es);check(2*kept.length>=local.length-2,"descendant slot clearance");}
      let fee=kept.map(x=>x.p.at(-1)),ii=fee.map(f=>R.p.indexOf(f));
      let railEs=ii.length?R.es.slice(Math.min(...ii),Math.max(...ii)):[];
      inBlock([...railEs,...kept.flatMap(t=>t.es)],z,Q);comparisons++;
     }
    }
   }
  }
 }
 total++;
}
console.log(JSON.stringify({total,rails,banks,spokes,incident,comparisons}));
