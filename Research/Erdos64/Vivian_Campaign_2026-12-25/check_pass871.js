"use strict";
function ok(x){if(!x)throw Error("assert")}
let seed=191;function rnd(n){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed%n}
function edge(A,x,y){A[x].add(y);A[y].add(x)}
function path(A,x,y,p){let a=[x];for(let i=1;i<p;i++){a.push(A.length);A.push(new Set())}a.push(y);for(let i=1;i<a.length;i++)edge(A,a[i-1],a[i]);return a}
function cycles(A){let out=[];for(let s=0;s<A.length;s++){function f(p,seen){let v=p.at(-1);for(let w of A[v])if(w===s&&p.length>=3&&p[1]<v)out.push(p.slice());else if(w>s&&!seen.has(w)){seen.add(w);p.push(w);f(p,seen);p.pop();seen.delete(w)}}f([s],new Set([s]))}return out}
let fixtures=0,foldChecks=0,closureChecks=0,segments=0,dyadicChecks=0,degreeChecks=0;
for(let it=0;it<160;it++){
 let k=it%5+5,A=Array.from({length:k},()=>new Set),paths=[];
 for(let i=0;i<k;i++)paths.push(path(A,i,(i+1)%k,3+rnd(5)));
 for(let i=0;i<rnd(4);i++){let x=rnd(k),y=(x+1+rnd(k-1))%k;paths.push(path(A,x,y,3+rnd(5)))}
 let map=i=>i<k?0:i-k+1,F=Array.from({length:A.length-k+1},()=>new Set);
 for(let i=0;i<A.length;i++)for(let j of A[i])if(i<j){let x=map(i),y=map(j);ok(x!==y&&!F[x].has(y));edge(F,x,y)}
 for(let i=k;i<A.length;i++){ok(F[map(i)].size===A[i].size);degreeChecks++}ok(F[0].size>=k);
 for(let C of cycles(F)){ok(C.includes(0));foldChecks++}
 let labs=Array.from({length:k},(_,i)=>i);for(let i=k-1;i>0;i--){let j=rnd(i+1);[labs[i],labs[j]]=[labs[j],labs[i]]}
 let groups=[],remaining=k;while(remaining>7){groups.push(labs.splice(0,3));remaining-=3}if(remaining===4){let prev=groups.pop();labs=prev.concat(labs);remaining+=3}
 ok(remaining===3||remaining===5||remaining===6||remaining===7);if(remaining===6){groups.push(labs.splice(0,3));groups.push(labs)}else groups.push(labs);
 let X=A.map(s=>new Set(s));for(let g of groups){ok(g.length===3||g.length===5||g.length===7);for(let i=0;i<g.length;i++)edge(X,g[i],g[(i+1)%g.length])}
 for(let C of cycles(X)){let j=0,h=0,sum=0;for(let i=0;i<C.length;i++){let a=C[i],b=C[(i+1)%C.length];if(a<k&&b<k){h++}else sum++;if(a<k&&b>=k)j++}
  if(h&&j){ok(h>=1&&h<=6*j&&sum+h===C.length);closureChecks++;segments+=j;if(C.length>=4&&(C.length&(C.length-1))===0){ok(sum<C.length);dyadicChecks++}}
 }
 fixtures++
}
console.log(JSON.stringify({fixtures,foldChecks,closureChecks,segments,dyadicChecks,degreeChecks}));
