// Deterministic synthetic controls for Pass 824. Not a graph census.
'use strict';
let seed=8242027;
const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
function check(ok,msg){if(!ok)throw Error(msg)}
function graph(n,edges){const a=Array.from({length:n},()=>new Set());for(const [x,y] of edges)if(x!==y){a[x].add(y);a[y].add(x)}return a}
function paths(a,s,t){let all=[];function dfs(p,vis){let x=p.at(-1);if(x===t){all.push(p.slice());return}for(let y of a[x])if(!vis.has(y)){vis.add(y);p.push(y);dfs(p,vis);p.pop();vis.delete(y)}}dfs([s],new Set([s]));return all}
function exchange(P,Q){let i=0,j=0;while(i+1<Math.min(P.length,Q.length)&&P[i+1]===Q[i+1])i++;while(j+1<Math.min(P.length-i,Q.length-i)&&P[P.length-j-2]===Q[Q.length-j-2])j++;let U=P.slice(i,P.length-j),V=Q.slice(i,Q.length-j);if(U.length<2||V.length<2||U[0]!==V[0]||U.at(-1)!==V.at(-1))return null;const set=new Set(U.slice(1,-1));if(V.slice(1,-1).some(x=>set.has(x)))return null;return {U,V,prefix:P.slice(0,i),suffix:P.slice(P.length-j),M:U.length+V.length-2}}
function bfs(a,s,forbid){let d=new Map([[s,0]]),q=[s];for(let i=0;i<q.length;i++)for(let v of a[q[i]])if(!forbid.has(v)&&!d.has(v)){d.set(v,d.get(q[i])+1);q.push(v)}return d}


let hosts=0,gaps=0,bodyChecks=0,ordinaryPriceBodies=0,sameV=0,crossUV=0,smallV=0,greedyIntervals=0,coveredSites=0,shortPatchChecks=0,jointPatchBanks=0,topGaps=0,topCompatible=0,middleChecks=0;
function choose(a,s,t,lo,hi){let ps=paths(a,s,t),best=null;for(const P of ps)if(P.length-1<=lo)for(const Q of ps)if(Q.length-1>=hi){let z=exchange(P,Q);if(!z)continue;let c=z.prefix.length+z.suffix.length;if(!best||z.M<best.M||(z.M===best.M&&c<best.c))best={...z,c,P,Q};}check(best!==null,'crossing missing');return best}
function components(a,ban){let seen=new Set(ban),cs=[];for(let i=0;i<a.length;i++)if(!seen.has(i)){let q=[i];seen.add(i);for(let j=0;j<q.length;j++)for(let v of a[q[j]])if(!seen.has(v)){seen.add(v);q.push(v)}cs.push(q)}return cs}
function menu(a,z,contacts){let [u,v]=contacts,B=new Set(z),out=[];function go(x,vis,k){for(let y of a[x]){if(y===v&&k>0){out.push(k+1);continue}if(!B.has(y)||vis.has(y))continue;vis.add(y);go(y,vis,k+1);vis.delete(y)}}go(u,new Set([u]),0);check(out.length>0,'nonempty clean menu');return [Math.min(...out),Math.max(...out)]}
function contact(a,Z,spine){let contacts=new Set();for(let u of Z)for(let v of a[u])if(spine.has(v))contacts.add(v);return [...contacts]}
function checkGap(a,s,t,lo,hi,pmax){let z=choose(a,s,t,lo,hi),U=z.U,V=z.V,P=z.prefix.concat([U[0]]),S=[U.at(-1),...z.suffix],C=[...U,...V.slice(1,-1).reverse()],F=new Set([...z.prefix,...z.suffix]),Cs=new Set(C),spine=new Set([...C,...F]);let l=U.length-1,L=V.length-1,G=L-l,T=pmax-(z.Q.length-1),delta=lo-(z.P.length-1);gaps++;if(hi===pmax)topGaps++;let vs=new Map(V.map((v,i)=>[v,i])),us=new Map(U.map((v,i)=>[v,i])),intervals=[],bad=new Set();
for(let Z of components(a,Cs)){let B=contact(a,Z,Cs);if(B.length!==2||Z.some(v=>F.has(v))){for(let u of B)bad.add(u);continue;}let [d,p]=menu(a,Z,B);bodyChecks++;if(p<2*d+1){for(let u of B)bad.add(u);continue;}ordinaryPriceBodies++;let [u,v]=B;
if(vs.has(u)&&vs.has(v)){sameV++;let i=Math.min(vs.get(u),vs.get(v)),j=Math.max(vs.get(u),vs.get(v)),h=j-i;check(T>=2*Math.min(h,z.M-h)+1-h,'same-V tail inequality');if(h<=z.M/2){smallV++;check(T>=h+1,'short V tail');intervals.push({i,j,h,gain:p-h})}}
else if((vs.has(u)&&us.has(v))||(vs.has(v)&&us.has(u))){crossUV++;let vi=vs.has(u)?vs.get(u):vs.get(v),ui=vs.has(u)?us.get(v):us.get(u),m=vi-ui;check(p<=T+Math.min(m,G-m),'cross upper bound');check(T>=d+1,'cross-tail distance');check(Math.min(vi,L-vi)<=T-1,'cross V near-end')}}
intervals.sort((a,b)=>b.h-a.h);let sel=[],ends=new Set();for(let q of intervals){ends.add(q.i);ends.add(q.j);if(!sel.some(p=>p.i<=q.j&&q.i<=p.j))sel.push(q)}
let used=sel.reduce((sum,q)=>sum+q.gain,0);check(used<=T&&ends.size<=3*T,'greedy tail contact bill');greedyIntervals+=sel.length;coveredSites+=ends.size;
let mid=0,forced=0;for(let j=1;j<L;j++)if(3*Math.max(j,L-j)<2*z.M+1-T){mid++;let v=V[j];if(a[v].size<3||bad.has(v))forced++;else{if(!ends.has(j)&&Math.min(j,L-j)>T-1)throw Error('unaccounted middle site');}}
check(forced>=mid-5*T,'middle exposure');middleChecks++;if(T===0)topCompatible++;
// Actual short-circumference patches formed by off-spine components and a rail interval.
// Order < M is a sufficient circumference condition, used for these controls.
let bank=[];
for(let Z of components(a,spine)){let B=contact(a,Z,spine);if(B.length!==2)continue;for(let [rail,R] of [[0,P],[1,U],[2,V],[3,S]]){let x=R.indexOf(B[0]),y=R.indexOf(B[1]);if(x<0||y<0)continue;let i=Math.min(x,y),j=Math.max(x,y),h=j-i;if(h+1+Z.length>=z.M)continue;let [d,p]=menu(a,Z,B);check(Math.min(d,h)===h,'short patch not shortest');shortPatchChecks++;let sites=new Set(R.slice(i,j+1));if(!bank.some(q=>[...sites].some(v=>q.sites.has(v))||q.Z===Z)){bank.push({rail,sites,Z,gain:Math.max(h,p)-h});}break}}
if(bank.length){jointPatchBanks++;let low=0,up=0;for(let p of bank){if(p.rail!==2)low+=p.gain;if(p.rail!==1)up+=p.gain;}check(low<=delta&&up<=T,'joint patch reserve');}
}
function test(a,s,t){hosts++;let ps=paths(a,s,t),lens=[...new Set(ps.map(p=>p.length-1))].sort((x,y)=>x-y);for(let i=1;i<lens.length;i++)if(lens[i]-lens[i-1]>1)checkGap(a,s,t,lens[i-1],lens[i],lens.at(-1))}
for(let n=5;n<=10;n++)for(let trial=0;trial<110;trial++){let es=[];for(let i=1;i<n;i++)es.push([i,rand(i)]);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand(100)<16)es.push([i,j]);let s=rand(n),t=rand(n-1);if(t>=s)t++;test(graph(n,es),s,t)}
// A long cycle with small two-contact alternative price sets, and a terminal stem.
for(let M=10;M<=20;M++)for(let trial=0;trial<8;trial++){let es=[],n=M;for(let i=0;i<M;i++)es.push([i,(i+1)%M]);let s=0,t=1+rand(3);
for(let j=0;j<3;j++){let u=rand(M),v=(u+1+rand(3))%M;for(let h of [2+rand(2),6+rand(3)]){let prev=u;for(let k=1;k<h;k++){es.push([prev,n]);prev=n++}es.push([prev,v])}}
if(trial%2){es.push([s,n]);s=n++}test(graph(n,es),s,t)}
// Long compatible cross returns; the original induced gap cycle stays shortest.
for(let l=3;l<=7;l++)for(let L=l+5;L<=l+12;L++){let M=l+L,es=[],n=M;for(let i=0;i<M;i++)es.push([i,(i+1)%M]);let u=1+rand(l-1),v=M-(1+rand(L-1)),d=M+2;let a=n++,b=n++;es.push([u,a],[b,v]);for(let h of [d-2,2*d-1]){let prev=a;for(let k=1;k<h;k++){es.push([prev,n]);prev=n++}es.push([prev,b])}test(graph(n,es),0,l)}
console.log(JSON.stringify({hosts,gaps,bodyChecks,ordinaryPriceBodies,sameV,crossUV,smallV,greedyIntervals,coveredSites,shortPatchChecks,jointPatchBanks,topGaps,topCompatible,middleChecks}));
