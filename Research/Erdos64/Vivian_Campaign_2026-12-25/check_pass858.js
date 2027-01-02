"use strict";
let graphs=0,geodesics=0,quotients=0,cycles=0,lifts=0,degreeChecks=0;
function assert(x){if(!x)throw Error("assert")}
function adjFrom(n,es){let a=Array.from({length:n},()=>new Set);for(let [i,j] of es){a[i].add(j);a[j].add(i)}return a}
function allCycles(a){let out=[];for(let s=0;s<a.length;s++){function f(p,used){let v=p[p.length-1];for(let w of a[v]){if(w===s&&p.length>=3&&p[1]<v)out.push(p.slice());else if(w>s&&!used.has(w)){used.add(w);p.push(w);f(p,used);p.pop();used.delete(w)}}}f([s],new Set([s]))}return out}
function test(n,es){
 let a=adjFrom(n,es);
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if([...a[i]].filter(v=>a[j].has(v)).length>=2)return;
 graphs++;
 for(let s=0;s<n;s++){let d=Array(n).fill(Infinity);d[s]=0;let q=[s];for(let i=0;i<q.length;i++)for(let v of a[q[i]])if(d[v]===Infinity){d[v]=d[q[i]]+1;q.push(v)}
 function extend(path){let u=path.at(-1);if(path.length>=2){geodesics++;let cand=[];for(let i=0;i<path.length-1;i+=2){let x=path[i],y=path[i+1],tip=[...a[x]].filter(v=>a[y].has(v));assert(tip.length<=1);cand.push([x,y,...tip])}
 for(let mask=1;mask<2**cand.length;mask++){
 let chosen=cand.filter((_,i)=>mask&(1<<i)), m=Array(n).fill(-1),groups=[];for(let g of chosen){for(let v of g){assert(m[v]===-1);m[v]=groups.length}groups.push(g)}for(let v=0;v<n;v++)if(m[v]===-1){m[v]=groups.length;groups.push([v])}
 let e2=[],orig=new Map;for(let [x,y] of es){let i=m[x],j=m[y];if(i===j)continue;assert(!orig.has(i+","+j));orig.set(i+","+j,[x,y]);orig.set(j+","+i,[y,x]);e2.push([i,j])}let a2=adjFrom(groups.length,e2);quotients++;
 for(let i=0;i<groups.length;i++){let g=groups[i];assert(a2[i].size===g.reduce((acc,v)=>acc+a[v].size,0)-g.length*(g.length-1));degreeChecks++}
 for(let c of allCycles(a2)){cycles++;let turns=c.map((v,i)=>[orig.get(c[(i+c.length-1)%c.length]+","+v)[1],orig.get(v+","+c[(i+1)%c.length])[0],v]);let j=turns.filter(([x,y])=>x!==y).length,t=turns.filter(([x,y,v])=>x!==y&&groups[v].length===3).length;
 for(let r=0;r<=t;r++){let p=[],left=r;for(let [x,y,v] of turns){p.push(x);if(x!==y){if(groups[v].length===3&&left){p.push(groups[v].find(z=>z!==x&&z!==y));left--}p.push(y)}}assert(left===0&&new Set(p).size===p.length&&p.length===c.length+j+r);for(let i=0;i<p.length;i++)assert(a[p[i]].has(p[(i+1)%p.length]));lifts++}
 }
 }
 }
 for(let v of a[u])if(d[v]===d[u]+1)extend([...path,v])
 }extend([s])
 }
}
for(let n=2;n<=6;n++){let E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)E.push([i,j]);for(let m=0;m<2**E.length;m++)test(n,E.filter((_,i)=>m&(1<<i)))}
for(let d=3;d<=10;d++){let es=Array.from({length:d},(_,i)=>[i,i+1]);for(let i=0;i<d;i++)es.push([i,d+1+i],[i+1,d+1+i]);test(2*d+1,es)}
let cactusFamilies=0,cactusSubsets=0;
for(let m=1;m<=10;m++){
 let n=2*m+1,es=Array.from({length:2*m},(_,i)=>[i,i+1]),chosen=[];
 for(let i=0;i<m;i++){let x=2*i,y=x+1;chosen.push([x,y]);let v=n;es.push([x,v],[v,v+1],[v+1,v+2],[v+2,y]);n+=3}
 assert(allCycles(adjFrom(n,es)).every(c=>c.length===5));
 cactusFamilies++;
 for(let mask=1;mask<2**m;mask++){let map=Array.from({length:n},(_,i)=>i);for(let j=0;j<m;j++)if(mask&(1<<j))map[chosen[j][1]]=chosen[j][0];let q=adjFrom(n,es.map(([x,y])=>[map[x],map[y]]).filter(([x,y])=>x!==y));assert(allCycles(q).some(c=>c.length===4));cactusSubsets++}
}
console.log(JSON.stringify({graphs,geodesics,quotients,cycles,lifts,degreeChecks,cactusFamilies,cactusSubsets}));
