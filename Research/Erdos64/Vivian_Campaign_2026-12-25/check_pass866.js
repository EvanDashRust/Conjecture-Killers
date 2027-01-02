"use strict";
function ok(x){if(!x)throw Error("assert")}
let seed=765;function rnd(n){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed%n}
function edge(A,u,v){A[u].add(v);A[v].add(u)}
function path(A,u,v,p){let s=[u];for(let i=1;i<p;i++){s.push(A.length);A.push(new Set)}s.push(v);for(let i=1;i<s.length;i++)edge(A,s[i-1],s[i]);return s}
function cycles(A){let out=[];for(let s=0;s<A.length;s++){function dfs(p,used){let v=p.at(-1);for(let w of A[v]){if(w===s&&p.length>=3&&p[1]<v)out.push(p.slice());else if(w>s&&!used.has(w)){used.add(w);p.push(w);dfs(p,used);p.pop();used.delete(w)}}}dfs([s],new Set([s]))}return out}
let fixtures=0,folds=0,degreeChecks=0,cycleChecks=0,pathChecks=0,dyadicChecks=0,alignedChecks=0,oneOwnerInjective=0;
for(let iter=0;iter<200;iter++){
 let d=9+rnd(5),A=Array.from({length:d+1},()=>new Set),owners=[],which=new Map;
 for(let i=0;i<d;i++)edge(A,i,i+1);
 // Private ordinary paths; guarantee every Q site has an ordinary neighbor.
 for(let i=0;i<d;i++){let p=path(A,i,i+1,4);let id=owners.length;owners.push(p);for(let v of p.slice(1,-1))which.set(v,id)}
 for(let i=0;i<rnd(4);i++){let x=rnd(d),y=x+1+rnd(d-x),p=path(A,x,y,y-x+3+rnd(4)),id=owners.length;owners.push(p);for(let v of p.slice(1,-1))which.set(v,id)}
 fixtures++;
 for(let r=2;r<=Math.min(4,Math.floor((d+1)/3));r++){
  let group=Array.from({length:A.length},(_,i)=>i<=d?i%r:r+i-d-1),n=A.length-d-1+r,Q=Array.from({length:n},()=>new Set),orig=new Map;
  for(let i=0;i<A.length;i++)for(let j of A[i])if(i<j&&!(i<=d&&j<=d)){let x=group[i],y=group[j];ok(x!==y&&!Q[x].has(y));edge(Q,x,y);orig.set(x+","+y,[i,j]);orig.set(y+","+x,[j,i])}
  for(let i=d+1;i<A.length;i++){ok(Q[group[i]].size===A[i].size);degreeChecks++}
  for(let i=0;i<r;i++){let exp=0;for(let v=i;v<=d;v+=r)exp+=[...A[v]].filter(w=>w>d).length;ok(Q[i].size===exp&&exp>=3);degreeChecks++}
  folds++;
  for(let c of cycles(Q)){cycleChecks++;let pos=[];for(let i=0;i<c.length;i++)if(c[i]<r)pos.push(i);if(!pos.length)continue;
   let seg=[],mismatch=0;
   for(let i=0;i<pos.length;i++){let a=pos[i],b=pos[(i+1)%pos.length],p=[];let j=a;while(true){let k=(j+1)%c.length,[x,y]=orig.get(c[j]+","+c[k]);if(!p.length)p.push(x);else ok(p.at(-1)===x);p.push(y);j=k;if(j===b)break}
    let id=which.get(p[1]);ok(p.length>=3&&p.slice(1,-1).every(v=>v>d&&which.get(v)===id));seg.push({p,id});pathChecks++}
   let total=seg.reduce((s,e)=>s+e.p.length-1,0);ok(total===c.length);let open=seg.flatMap(e=>e.p.slice(1,-1));ok(new Set(open).size===open.length);
   for(let i=0;i<seg.length;i++){let p=seg[i].p,q=seg[(i+1)%seg.length].p;let x=p.at(-1),y=q[0];ok(x%r===y%r);if(x!==y){ok(Math.abs(x-y)>=r);mismatch++}}
   if((total&(total-1))===0)dyadicChecks++;
   if(!mismatch){let p=seg.flatMap(e=>e.p.slice(0,-1));ok(new Set(p).size===p.length);for(let j=0;j<p.length;j++)ok(A[p[j]].has(p[(j+1)%p.length]));alignedChecks++}
   if(seg.every(e=>e.id===seg[0].id)&&Math.abs(owners[seg[0].id][0]-owners[seg[0].id].at(-1))<r){ok(mismatch===0);oneOwnerInjective++}
  }
 }
}
console.log(JSON.stringify({fixtures,folds,degreeChecks,cycleChecks,pathChecks,dyadicChecks,alignedChecks,oneOwnerInjective}));
