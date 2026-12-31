// Pass 598 independent finite controls. Node 22+ (uses standard JS).
"use strict";
const ok=(x,s)=>{if(!x)throw Error(s);};
let seed=598123;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
const pow=x=>x>0&&Number.isInteger(Math.log2(x));
function gcd(a,b){while(b){[a,b]=[b,a%b];}return a;}
let imageStats={trials:0,buckets:0,paired:0,selected:0,physicalPaths:0,physicalCycles:0,conflictsRemoved:0};
for(let trial=0;trial<2500;trial++){
  const T=10+rand(120),L=2**(1+rand(5)),h=2+rand(12);
  const vertices=Array.from({length:T+1},(_,i)=>i);let nv=T+1;
  const labels=Array.from({length:h},()=>nv++), adj=new Map();
  function edge(a,b){if(!adj.has(a))adj.set(a,new Set());if(!adj.has(b))adj.set(b,new Set());adj.get(a).add(b);adj.get(b).add(a);}
  for(let i=0;i<T;i++)edge(i,i+1);
  let stations=[];
  for(let i=1;i<T;i++)if(rand(5)!==0){
    let a=2**rand(1+Math.log2(L)), k=labels[rand(h)], p=[i];
    for(let j=1;j<a;j++)p.push(nv++);p.push(k);
    stations.push({i,a,k,p,partner:-1});
  }
  // Make some pairs actually share an interior site; no other overlaps.
  const available=stations.map((x,i)=>i).filter(i=>stations[i].a>=2);
  while(available.length>=2){
     let x=available.splice(rand(available.length),1)[0],y=available.splice(rand(available.length),1)[0];
     if(rand(3)===0){stations[x].partner=y;stations[y].partner=x;stations[y].p[1]=stations[x].p[1];}
  }
  for(let x of stations)for(let i=1;i<x.p.length;i++)edge(x.p[i-1],x.p[i]);
  const values=x=>[x.i+x.a,x.i-x.a+4*L], entries=[];
  for(let j=0;j<stations.length;j++)for(let v of values(stations[j]))entries.push({j,v,drop:false});
  for(let j=0;j<stations.length;j++){
    let k=stations[j].partner;if(k<j)continue;
    let shared=values(stations[j]).filter(v=>values(stations[k]).includes(v));
    ok(shared.length<=1,"two images of a conflicting pair coincide");
    if(shared.length){let e=entries.find(e=>e.j===k&&e.v===shared[0]);ok(e&&!e.drop,"remove at most one");e.drop=true;imageStats.conflictsRemoved++;}
  }
  let bins=new Map();
  for(let e of entries)if(!e.drop){if(!bins.has(e.v))bins.set(e.v,[]);bins.get(e.v).push(e.j);}
  let pairs=[];
  for(let bin of bins.values())for(let j=1;j<bin.length;j+=2){
    let a=bin[j-1],b=bin[j];if(stations[a].i>stations[b].i)[a,b]=[b,a];
    let x=stations[a],y=stations[b];ok(a!==b&&x.partner!==b,"legal image collision");
    let len=y.i-x.i+x.a+y.a;ok(pow(len)&&len>=4&&len<=4*L,"power length");
    let path=[...x.p.slice().reverse(),...vertices.slice(x.i+1,y.i+1),...y.p.slice(1)];
    ok(path.length===len+1,"path price");ok(path.every((v,i)=>!i||adj.get(v).has(path[i-1])),"physical edge");
    if(x.k===y.k){ok(new Set(path.slice(0,-1)).size===len,"simple cycle");imageStats.physicalCycles++;}
    else {ok(new Set(path).size===path.length,"simple path");imageStats.physicalPaths++;}
    pairs.push({a,b,l:x.i,r:y.i,path,len});
  }
  ok(entries.filter(e=>!e.drop).length<=bins.size+2*pairs.length,"surplus");
  imageStats.buckets+=bins.size;imageStats.paired+=pairs.length;
  let pool=pairs.slice(),count=0,used=new Set(),chosen=[];
  while(pool.length){
    let p=pool[0],exclude=new Set([p.a,p.b,stations[p.a].partner,stations[p.b].partner]);
    let next=pool.filter(q=>(q.l>p.r||q.r<p.l)&&!exclude.has(q.a)&&!exclude.has(q.b));
    ok(pool.length-next.length<=24*L+7,"greedy charge");
    for(let v of p.path.slice(1,-1)){ok(!used.has(v),"selected paths overlap off labels");used.add(v);}
    chosen.push(p);pool=next;count++;
  }
  ok(pairs.length<=count*(24*L+7),"packing count");
  imageStats.selected+=count;imageStats.trials++;
}
let packetStats={trials:0,terms:0,identities:0};
for(let trial=0;trial<2500;trial++){
  let H=2+rand(20),g=1+rand(1000),sets=[];
  for(let i=0;i<2*H;i++){
    let A;
    do{A=[0];for(let j=1;j<=H;j++)if(rand(4)===0)A.push(j);}
    while(A.length<2||A.reduce((a,b)=>gcd(a,b),0)!==1);
    sets.push(A);
  }
  sets.sort((a,b)=>a[a.length-1]-b[b.length-1]);let states=new Map([[0,[]]]);
  for(let A of sets){let next=new Map();for(let [v,w]of states)for(let a of A)if(!next.has(v+a))next.set(v+a,[...w,a]);states=next;}
  let high=[...states.keys()].sort((a,b)=>a-b),i=high.findIndex((v,i)=>i&&v===high[i-1]+1);
  ok(i>0,"packet adjacent prices");let lo=states.get(high[i-1]),hi=states.get(high[i]);
  ok(lo.every((v,i)=>sets[i].includes(v))&&hi.every((v,i)=>sets[i].includes(v)),"actual terms");
  ok(g*hi.reduce((a,b)=>a+b,0)-g*lo.reduce((a,b)=>a+b,0)===g,"actual increment");
  packetStats.trials++;packetStats.terms+=sets.length;packetStats.identities++;
}
let foldStats={trials:0,throughPaths:0,offComponents:0,duplicatePaths:0,distinctLabelUnfolds:0,oldCycles:0};
for(let trial=0;trial<1500;trial++){
  let u=2+rand(6),x=u,y=u+1,k0=u+2,h=2+rand(4),z=u+2+h;
  let adj=Array.from({length:z+1},()=>new Set());
  function edge(a,b){adj[a].add(b);adj[b].add(a);}
  for(let j=1;j<u;j++)edge(j,rand(j));edge(x,rand(u));edge(y,rand(u));
  for(let i=0;i<u;i++){for(let j=i+1;j<u;j++)if(rand(4)===0)edge(i,j);for(let j=x;j<z;j++)if(rand(6)===0)edge(i,j);}
  let core=new Set(), path=[x],seen=new Set(path);
  function dfs(v){if(v===y){path.forEach(k=>core.add(k));foldStats.throughPaths++;return;}for(let w of adj[v])if(w<=y&&!seen.has(w)){seen.add(w);path.push(w);dfs(w);path.pop();seen.delete(w);}}
  dfs(x);ok(core.has(x)&&core.has(y),"through path");
  let remain=new Set(Array.from({length:u},(_,i)=>i).filter(v=>!core.has(v)));
  while(remain.size){let p=[remain.values().next().value],bd=new Set();remain.delete(p[0]);for(let i=0;i<p.length;i++)for(let w of adj[p[i]])if(w<=y){if(core.has(w))bd.add(w);else if(remain.has(w)){remain.delete(w);p.push(w);}}
    ok(bd.size===1&&!bd.has(x)&&!bd.has(y),"hanging side one internal joint");foldStats.offComponents++;
  }
  let fold=Array.from({length:z+1},()=>new Set()),contacts=new Map();
  for(let i=0;i<=y;i++)for(let j of adj[i]){if(j<=y)fold[i].add(j);else if(i<u){fold[i].add(z);fold[z].add(i);if(!contacts.has(i))contacts.set(i,[]);contacts.get(i).push(j);}}
  for(let [v,ks]of contacts)if(ks.length>1){ok(adj[ks[0]].has(v)&&adj[v].has(ks[1])&&ks[0]!==ks[1],"duplicate fold 2 path");foldStats.duplicatePaths++;}
  if([...contacts.values()].every(x=>x.length===1)){
    let p=[z],ss=new Set(p);
    function cycles(v){if(p.length>=4&&pow(p.length)&&fold[v].has(z)){
      let a=contacts.get(p[1])[0],b=contacts.get(v)[0],q=[a,...p.slice(1),b];
      for(let i=1;i<q.length;i++)ok(adj[q[i-1]].has(q[i]),"unfold physical edge");
      if(a===b){ok(new Set(q.slice(0,-1)).size===p.length,"old cycle");foldStats.oldCycles++;}
      else{ok(new Set(q).size===q.length&&q.length-1===p.length,"distinct-label power path");foldStats.distinctLabelUnfolds++;}
    }if(p.length>=8)return;for(let w of fold[v])if(!ss.has(w)){ss.add(w);p.push(w);cycles(w);p.pop();ss.delete(w);}}
    cycles(z);
  }
  foldStats.trials++;
}
let arithmetic=0;
for(let g=1001;g<=2000;g++)for(let ell of [g+1,g+2,2*g,4*g]){
  let m=Math.ceil(ell-1-100*ell/g);
  ok(1.5*m-ell>=ell/3,"large local surplus");arithmetic++;
}
for(let g=307;g<=20000;g++){
  ok((1.5*(1-102/g)-1)>=1/614-1e-12,"large synchronized margin");arithmetic++;
}
console.log(JSON.stringify({imageStats,packetStats,foldStats,arithmetic},null,2));
