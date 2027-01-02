"use strict";
function ok(x){if(!x)throw Error("assert")}
let seed=4819;function rnd(n){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed%n}
function edge(A,x,y){A[x].add(y);A[y].add(x)}
function add(A){A.push(new Set());return A.length-1}
function path(A,x,y,p){let a=[x];for(let i=1;i<p;i++)a.push(add(A));a.push(y);for(let i=1;i<a.length;i++)edge(A,a[i-1],a[i]);return a}
function cyc(A){let out=[];for(let s=0;s<A.length;s++){function f(p,used){let v=p.at(-1);for(let w of A[v])if(w===s&&p.length>=3&&p[1]<v)out.push(p.slice());else if(w>s&&!used.has(w)){used.add(w);p.push(w);f(p,used);p.pop();used.delete(w)}}f([s],new Set([s]))}return out}
let fixtures=0,families=0,colorChecks=0,degreeChecks=0,cycles=0,witnessPaths=0,oldContacts=0,logicChecks=0;
for(let it=0;it<240;it++){
 let d=7+rnd(5),A=Array.from({length:d+1},()=>new Set),B=new Set([0,d]),old=[],parts=[];
 for(let i=0;i<d;i++)edge(A,i,i+1);
 for(let i=0;i<2+rnd(4);i++){let x=add(A);B.add(x);old.push(x)}
 // Full-state fixtures: old-label returns use long arms. Chosen children
 // are private paths, other child = triangle tip at consecutive Q sites.
 for(let i=0;i<d;i++){let p=path(A,i,i+1,rnd(3)===0?2:4);parts.push({labs:[i,i+1],open:p.slice(1,-1),p})}
 for(let i=0;i<old.length;i++){let x=1+rnd(d-1),y=old[i],p=path(A,x,y,d+2);parts.push({labs:[x,y],open:p.slice(1,-1),p})}
 fixtures++;
 for(let trial=0;trial<8;trial++){
  let P=parts.filter(()=>rnd(2)),labels=[...new Set(P.flatMap(p=>p.labs))];if(labels.length<6)continue;
  let V=new Set(P.flatMap(p=>p.open)),conf=new Map(labels.map(x=>[x,new Set]));
  for(let v of V){let ns=[...A[v]].filter(x=>conf.has(x));ok(ns.length<=2);if(ns.length===2){ok(ns[0]<=d&&ns[1]<=d&&Math.abs(ns[0]-ns[1])===1);conf.get(ns[0]).add(ns[1]);conf.get(ns[1]).add(ns[0])}}
  let color=new Map,groups=[0,0];
  for(let x of labels)if(!color.has(x)){let bits=new Map([[x,0]]),q=[x];for(let i=0;i<q.length;i++)for(let y of conf.get(q[i]))if(!bits.has(y)){bits.set(y,1-bits.get(q[i]));q.push(y)}else ok(bits.get(y)!==bits.get(q[i]));let n0=q.filter(v=>bits.get(v)===0).length,n1=q.length-n0;let flip=(groups[0]-groups[1])*(n0-n1)>0?1:0;for(let v of q){let c=bits.get(v)^flip;color.set(v,c);groups[c]++}}
  ok(Math.abs(groups[0]-groups[1])<=1&&Math.min(...groups)>=3);families++;colorChecks+=labels.length;
  let map=new Map([...color]);for(let v of V)map.set(v,map.size-labels.length+2);
  let Q=Array.from({length:V.size+2},()=>new Set),raw=new Map;
  for(let p of P)for(let i=1;i<p.p.length;i++){let x=p.p[i-1],y=p.p[i],a=map.get(x),b=map.get(y);ok(!Q[a].has(b));edge(Q,a,b);raw.set(a+","+b,[x,y]);raw.set(b+","+a,[y,x])}
  for(let v of V){ok(Q[map.get(v)].size===A[v].size);degreeChecks++}for(let c=0;c<2;c++)ok(Q[c].size>=groups[c]);
  let cs=cyc(Q),dyadic=v=>v>=4&&(v&(v-1))===0,actual=cs.some(c=>dyadic(c.length));let one=P.some(p=>dyadic(p.p.length-1)&&color.get(p.labs[0])===color.get(p.labs[1]));let two=P.some((p,i)=>P.slice(i+1).some(q=>dyadic(p.p.length+q.p.length-2)&&color.get(p.labs[0])!==color.get(p.labs[1])&&color.get(q.labs[0])!==color.get(q.labs[1])));ok(actual===(one||two));logicChecks++;
  for(let c of cs){cycles++;let pos=[];for(let i=0;i<c.length;i++)if(c[i]<2)pos.push(i);ok(pos.length>=1&&pos.length<=2);let seg=[];for(let a of pos){let p=[],i=a;do{let j=(i+1)%c.length,[x,y]=raw.get(c[i]+","+c[j]);if(!p.length)p.push(x);else ok(p.at(-1)===x);p.push(y);i=j}while(c[i]>=2);ok(labels.includes(p[0])&&labels.includes(p.at(-1))&&p.slice(1,-1).every(v=>V.has(v)));if(old.includes(p[0])||old.includes(p.at(-1)))oldContacts++;seg.push(p);witnessPaths++}
   ok(seg.reduce((s,p)=>s+p.length-1,0)===c.length&&new Set(seg.flatMap(p=>p.slice(1,-1))).size===seg.flatMap(p=>p.slice(1,-1)).length);
  }
 }
}
console.log(JSON.stringify({fixtures,families,colorChecks,degreeChecks,cycles,witnessPaths,oldContacts,logicChecks}));
