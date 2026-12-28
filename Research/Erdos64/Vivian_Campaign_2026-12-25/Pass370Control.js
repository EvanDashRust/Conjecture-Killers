// Pass370: finite local-cut patterns and exact path-defect arithmetic.
"use strict";
function ok(x,m){if(!x)throw Error(m);}
let localCases=0,validDegree2=0,validDegree3Passing=0;
function connected(d,E,skip=-1){
 let seen=new Set([0]),q=[0];for(let k=0;k<q.length;k++)for(let i=0;i<E.length;i++)if(i!==skip){
  let [a,b]=E[i],v=a===q[k]?b:b===q[k]?a:-1;
  if(v>=0&&!seen.has(v)){seen.add(v);q.push(v);}
 }
 return seen.size===d;
}
for(let d of [2,3]){
 let pairs=[];for(let a=0;a<d;a++)for(let b=a+1;b<d;b++)pairs.push([a,b]);
 for(let p=0;p<=1;p++){
  let J=p?[[0,1]]:[],ends=d-2*p;
  for(let mask=0;mask<3**pairs.length;mask++){
   let A=[],deg=Array(d).fill(0),v=mask;
   for(let i=0;i<pairs.length;i++){let q=v%3;v=Math.floor(v/3);for(let j=0;j<q;j++){let [a,b]=pairs[i];deg[a]++;deg[b]++;A.push(pairs[i]);}}
   if(deg.some(x=>x>2))continue;
   let a=A.length,Q=J.concat(A),D=3*d-2*(p+a);
   for(let f=0;f<=d;f++){
    localCases++;
    if((f===0&&D!==0)||(f>0&&D<3*f)||(f===0&&ends>0))continue;
    if(f<=2&&!connected(d,Q))continue;
    if(f<=1&&Q.some((_,j)=>!connected(d,Q,j)))continue;
    if(d===2){ok(p===1&&a===2&&f===0,"degree-two classification");validDegree2++;}
    if(d===3&&p===1){ok(a===2&&f===1&&D===3&&A.length===2&&A.some(([u,v])=>u===0&&v===2)&&A.some(([u,v])=>u===1&&v===2),"trivalent passing classification");validDegree3Passing++;}
   }
  }
 }
}
// Synthetic metric trees: each original tree edge has length two, covered by
// one nonbare owner. Many copies at each original vertex allow saturated or
// unsaturated actual bare paths. These need not be dyadic-free examples.
let seed=370;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n);}
let pathsChecked=0,returnsChecked=0,cyclesChecked=0,defectiveReturns=0,axisTerms=0,offTerms=0;
for(let rep=0;rep<1800;rep++){
 let n=5+rng(7),parent=[-1];for(let i=1;i<n;i++)parent.push(rng(i));
 let rootMask=Array(n).fill(0);for(let i=1;i<n;i++)rootMask[i]=rootMask[parent[i]]|(1<<(i-1));
 // every actual vertex maps to one of n metric nodes; take 3 copies
 let N=3*n,phi=Array.from({length:N},(_,i)=>Math.floor(i/3)),E=[],adj=Array.from({length:N},()=>[]),used=new Set;
 function add(u,v,j){
  if(u===v)return;let key=Math.min(u,v)+":"+Math.max(u,v);if(used.has(key))return;used.add(key);
  let mask=rootMask[phi[u]]^rootMask[phi[v]],i=E.length;E.push({u,v,j,mask,d:2*pop(mask)});adj[u].push([v,i]);adj[v].push([u,i]);
 }
 function pop(x){let c=0;while(x){x&=x-1;c++;}return c;}
 for(let i=1;i<n;i++)add(3*i,3*parent[i],true);
 for(let i=0;i<70;i++){let u=rng(N),v=rng(N);if(pop(rootMask[phi[u]]^rootMask[phi[v]])<=1)add(u,v,false);}
 function check(es,s,t){
  let A=rootMask[phi[s]]^rootMask[phi[t]],B=0,W=0,U=0,term=0,nc=new Array(n-1).fill(0),jc=new Array(n-1).fill(0);
  for(let i of es){let e=E[i];if(e.j)W++;else{B++;U+=2-e.d;}for(let k=0;k<n-1;k++)if(e.mask>>k&1){nc[k]+=2;if(e.j)jc[k]+=2;}}
  let h=0;
  // Each original tree edge stands for two identical unit cuts.
  for(let k=0;k<n-1;k++){
   let ct=nc[k]/2,j=jc[k]/2;ok(j<=1,"unique owner");let on=(A>>k)&1;
   ok(ct%2===on,"cut parity");
   if(on){term+=2*(ct-1);h+=2*j;axisTerms+=2;}
   else{ok(ct>=2*j,"nonnegative off axis");term+=2*(ct-2*j);offTerms+=2;}
  }
  let D=U+term;ok(D>=0,"nonnegative local defect");
  ok(2*(B-W)===D+2*pop(A)-2*h,"general identity");
  if(s===t){cyclesChecked++;ok(D===2*(B-W),"cycle defect");}
  return D;
 }
 for(let z=0;z<20;z++){
  let s=rng(N),v=s,vs=new Set([s]),es=[];
  for(let k=0;k<20;k++){
   let choices=adj[v].filter(([u,i])=>!vs.has(u)||(u===s&&es.length>=2));if(!choices.length)break;
   let [u,i]=choices[rng(choices.length)];es.push(i);v=u;if(v===s)break;vs.add(v);
  }
  if(es.length){check(es,s,v);pathsChecked++;}
 }
 // Find an actual simple return by BFS excluding the chosen owner.
 for(let g=0;g<n-1;g++){
  let {u:s,v:t}=E[g],q=[s],par=Array(N).fill(null);par[s]=[-1,-1];
  for(let k=0;k<q.length&&!par[t];k++)for(let [v,i] of adj[q[k]])if(i!==g&&!par[v]){par[v]=[q[k],i];q.push(v);}
  if(!par[t])continue;let es=[];for(let v=t;v!==s;v=par[v][0])es.push(par[v][1]);
  let D=check(es,s,t);returnsChecked++;
  let B=es.filter(i=>!E[i].j).length,W=es.length-B;
  ok(D===2*(B-W-1),"owner return formula");
  if(D<6)defectiveReturns++;
 }
}
console.log(JSON.stringify({localCases,validDegree2,validDegree3Passing,pathsChecked,returnsChecked,cyclesChecked,defectiveReturns,axisTerms,offTerms},null,2));
