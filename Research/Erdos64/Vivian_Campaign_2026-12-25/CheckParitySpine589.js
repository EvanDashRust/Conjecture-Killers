// Independent topology controls for visible full slot substitutions, not
// tests of dyadic freedom or the parity-counting theorem.
let state=8914023;function rand(n){state=(Math.imul(state,1664525)+1013904223)>>>0;return state%n;}
function shuffle(a){for(let i=a.length-1;i>0;i--){let j=rand(i+1);[a[i],a[j]]=[a[j],a[i]];}return a;}
function ck(x,m){if(!x)throw Error(m);}
let trials=70,bodyTests=0,slotTests=0,branchPairs=0,branchSlots=0,flowCalls=0;
for(let trial=0;trial<trials;trial++){
 let nv=2,edges=[],obs=[];
 function add(u,v){let i=edges.length;edges.push([u,v]);return i;}
 function body(a,b,depth,parent){
  const v=[a,b,nv++,nv++],p={v,ports:[a,b],parent,es:new Set(),vs:new Set(v),slots:[]};obs.push(p);
  let pairs=[[a,v[2]],[a,v[3]],[b,v[2]],[b,v[3]],[v[2],v[3]]];
  let chosen=depth?shuffle([0,1,2,3,4]).slice(0,1+rand(2)):[];
  for(let i=0;i<5;i++){
   const [r,s]=pairs[i],t={ports:[r,s],es:new Set(),vs:new Set([r,s]),owner:p};
   if(chosen.includes(i)){
    t.child=body(r,s,depth-1,p);for(let e of t.child.es)t.es.add(e);for(let w of t.child.vs)t.vs.add(w);
   }else if(rand(3)===0){let z=nv++;t.vs.add(z);t.es.add(add(r,z));t.es.add(add(z,s));}
   else t.es.add(add(r,s));
   for(let e of t.es)p.es.add(e);for(let w of t.vs)p.vs.add(w);p.slots.push(t);
  }return p;
 }
 body(0,1,2,null);body(0,1,2,null);add(0,1);
 function childbelow(ancestor,q){let c=q;while(c&&c.parent!==ancestor)c=c.parent;return c;}
 function ancestor(a,b){return !!childbelow(a,b);}
 function feasible(target,y,u,v){
  flowCalls++;const [a,b]=target.ports;if([a,b].includes(y))return false;
  const omitted=new Set([...target.vs].filter(x=>x!==a&&x!==b));omitted.add(y);
  if(omitted.has(u)||omitted.has(v))return false;
  const S=2*nv,T=S+1,N=T+1,adj=Array.from({length:N},()=>[]);
  function arc(x,z,cap){let A={v:z,c:cap,rev:adj[z].length},B={v:x,c:0,rev:adj[x].length};adj[x].push(A);adj[z].push(B);}
  for(let i=0;i<nv;i++)if(!omitted.has(i))arc(2*i,2*i+1,1);
  for(let i=0;i<edges.length;i++)if(!target.es.has(i)){
   const [r,s]=edges[i];if(!omitted.has(r)&&!omitted.has(s)){arc(2*r+1,2*s,1);arc(2*s+1,2*r,1);}
  }
  arc(S,2*u,1);arc(S,2*v,1);arc(2*a+1,T,1);arc(2*b+1,T,1);
  let flow=0;
  for(;flow<2;flow++){
   const q=[S],from=Array(N).fill(null);from[S]=[-1,-1];
   for(let j=0;j<q.length&&!from[T];j++){let x=q[j];for(let i=0;i<adj[x].length;i++){let e=adj[x][i];if(e.c&&!from[e.v]){from[e.v]=[x,i];q.push(e.v);}}}
   if(!from[T])break;
   for(let z=T;z!==S;){let [x,i]=from[z],e=adj[x][i];e.c--;adj[z][e.rev].c++;z=x;}
  }
  return flow===2;
 }
 for(let P of obs)for(let y of P.v.slice(2)){
  const ends=P.v.filter(x=>x!==y);
  for(let ep=0;ep<3;ep++){
   const u=ends[ep],v=ends[(ep+1)%3],vis=new Map(),visSlots=new Map();
   for(let B of obs){
    if(B===P||ancestor(B,P)){vis.set(B,false);continue;}
    let ok=true;
    if(ancestor(P,B)){const slot=P.slots.find(t=>t.child===childbelow(P,B));ok=!slot.ports.includes(y);}
    vis.set(B,ok);if(ok){ck(feasible(B,y,u,v),"body substitution");bodyTests++;}
   }
   for(let R of obs)for(let slot of R.slots){
    let ok;
    if(R===P)ok=!slot.ports.includes(y);
    else if(ancestor(R,P))ok=slot.child!==childbelow(R,P);
    else if(ancestor(P,R))ok=!P.slots.find(t=>t.child===childbelow(P,R)).ports.includes(y);
    else ok=true;
    visSlots.set(slot,ok);if(ok){ck(feasible(slot,y,u,v),"slot substitution");slotTests++;}
   }
   for(let i=0;i<obs.length;i++)for(let j=i+1;j<obs.length;j++){
    const B=obs[i],D=obs[j];if(ancestor(B,D)||ancestor(D,B))continue;
    if(!(ancestor(P,B)&&ancestor(P,D))){ck(vis.get(B)||vis.get(D),"pair branch");branchPairs++;}
   }
   for(let R of obs)for(let i=0;i<R.slots.length;i++)for(let j=i+1;j<R.slots.length;j++){
    let a=R.slots[i],b=R.slots[j];
    if(P!==R&&!ancestor(P,R)){ck(visSlots.get(a)||visSlots.get(b),"slot pair branch");branchSlots++;}
    if(P===R&&!(a.ports.includes(y)&&b.ports.includes(y))){ck(visSlots.get(a)||visSlots.get(b),"local incident exclusion");branchSlots++;}
   }
  }
 }
}
console.log(JSON.stringify({trials,bodyTests,slotTests,branchPairs,branchSlots,flowCalls}));