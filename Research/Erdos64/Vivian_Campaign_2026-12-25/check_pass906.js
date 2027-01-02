"use strict";const ck=(x,m)=>{if(!x)throw Error(m||"check")};function G(n){return Array.from({length:n},()=>new Set())}function add(g,a,b){ck(a!==b&&!g[a].has(b));g[a].add(b);g[b].add(a)}
function reachable(g,s,allow,ban=-1,removedEdges=new Set){let q=[s],S=new Set([s]);for(let i=0;i<q.length;i++)for(let w of g[q[i]])if(w!==ban&&allow.has(w)&&!S.has(w)&&!removedEdges.has(Math.min(q[i],w)+","+Math.max(q[i],w))){S.add(w);q.push(w)}return S}
function build(n,mask){let g=G(6*n+4),band=[],left=[],right=[],seams=[],allowed=new Set(g.map((_,i)=>i));
for(let i=0;i<=n+1;i++){if(i===0||i===n+1)continue;let a=6*(i-1),b=a+1,x=a+2,y=a+3,c=a+4,d=a+5;band.push([a,b,x,y,c,d]);left.push([a,b]);right.push([c,d]);add(g,a,x);add(g,x,c);add(g,b,y);add(g,y,d);if(mask&(1<<(i-1)))add(g,x,y)}
let L=[6*n,6*n+1],R=[6*n+2,6*n+3];add(g,L[0],L[1]);add(g,R[0],R[1]);
for(let i=0;i<=n;i++){let A=i?right[i-1]:L,B=i<n?left[i]:R;let E=[];for(let j=0;j<2;j++){add(g,A[j],B[j]);E.push([A[j],B[j]])}seams.push(E)}
return {g,band,left,right,seams,allowed}}
let hosts=0,intervals=0,punctures=0,rails=0,cutChecks=0;
for(let n=2;n<=8;n++)for(let mask=0;mask<1<<n;mask++){
let {g,band,left,right,seams,allowed}=build(n,mask);hosts++;
for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if((mask&(1<<a))&&(mask&(1<<b))){let X=new Set(band.slice(a,b+1).flat()),I=band.slice(a+1,b).flat();if(!I.length)continue;let s=I[0];for(let v of X){let u=s===v?I[1]:s;let R=reachable(g,u,X,v);ck(I.every(w=>w===v||R.has(w)),"inner not unified");punctures++}intervals++}
for(let a=0;a<n;a++)if(!(mask&(1<<a))&&(a===0||(mask&(1<<(a-1))))){let b=a;while(b+1<n&&!(mask&(1<<(b+1))))b++;rails++;
for(let lane=0;lane<2;lane++)for(let i=a+1;i<=b;i++)for(let j=i+1;j<=b;j++){let es=[seams[i][lane],seams[j][lane]],cut=new Set(es.map(([u,v])=>Math.min(u,v)+","+Math.max(u,v))),R=reachable(g,es[0][1],allowed,-1,cut);ck(R.size<g.length);cutChecks++}}
}
let checks=0;for(let K=4;K<100;K++){let h=Math.ceil((3*K*K+2*K)/4);ck(2*h>=K&&4*h-3*K*K>=2*K);checks++}
console.log(JSON.stringify({hosts,intervals,punctures,rails,cutChecks,checks,status:"PASS",scope:"physical connected core block and serial rail cut geometry; fixtures not actual minima"}));