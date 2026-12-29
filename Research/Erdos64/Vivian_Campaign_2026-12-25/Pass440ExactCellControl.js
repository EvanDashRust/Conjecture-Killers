// Pass440ExactCellControl.js
// Finite topology/arithmetic checks of binary exact cells; no candidate census.
let seed=0x440a65;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}function assert(b,m){if(!b)throw Error(m)}
let counts={cells:0,terminalPaths:0,parallelDecisions:0,armSupports:0,serviceLedgers:0,priceThresholds:0};
for(let d=3;d<=11;d++)for(let trial=0;trial<200;trial++){
 let n=2,E=[],spares=[];
 function path(u,v,l){let P=[u];for(let i=1;i<l;i++){let w=n++;E.push([u,w]);P.push(w);u=w}E.push([u,v]);return P.concat(v)}
 function part(u,v,l,force=false,selected=true){
   if(l<3||(!force&&rnd(3)===0))return path(u,v,l);
   if(!force&&rnd(2)===0){let l1=1+rnd(l-1),w=n++;let p=part(u,w,l1,false,selected),q=part(w,v,l-l1,false,selected);return p.concat(q.slice(1))}
   // Each of the two equal-length branches has a single first and last edge.
   let a=n++,b=n++;if(l===3)b=a+1; // already distinct when l>=3
   E.push([u,a],[b,v]);
   let P=part(a,b,l-2,false,selected);
   let before=n,c=n++,e=n++;
   E.push([u,c],[e,v]);part(c,e,l-2,false,false);
   if(selected)spares.push({base:u,far:v,inside:Array.from({length:n-before},(_,i)=>before+i)});
   return [u,...P,v];
 }
 let P=part(0,1,d,true,true),A=Array.from({length:n},()=>[]);for(let [u,v] of E){A[u].push(v);A[v].push(u)}
 assert(P.length===d+1,"selected route length");
 let L=new Set(),num=0;function dfs(u,visited,t){if(u===1){L.add(t);num++;return}for(let v of A[u])if(!visited.has(v)){visited.add(v);dfs(v,visited,t+1);visited.delete(v)}}
 dfs(0,new Set([0]),0);
 assert(L.size===1&&L.has(d),"nonexact route generated");
 assert(num<=2**d&&n<=(d+1)*2**d,"cell size ledger");
 let on=new Set(P),V=P.slice(1,-1).filter(x=>A[x].length===2);
 assert(V.length>=2&&d-1<=V.length+2*spares.length-2,"decomposition count");
 assert(2*(V.length+spares.length)>=d+3,"half-open service surplus");
 let bases=new Set(V),used=new Set();
 for(let s of spares){
   assert(on.has(s.base)&&!bases.has(s.base)&&s.base!==1,"spare base overlaps");
   bases.add(s.base);
   assert(s.inside.every(x=>!on.has(x)&&!used.has(x)),"spare branch overlap");
   for(let x of s.inside)used.add(x);counts.armSupports++;
 }
 assert(!bases.has(1),"right endpoint served twice");counts.cells++;counts.terminalPaths+=num;counts.parallelDecisions+=spares.length;
}
for(let B=3;B<=60;B++)for(let trial=0;trial<100;trial++){
 let q=1+rnd(6),good=[],outside=rnd(30),lost=rnd(30);for(let i=0;i<q;i++)good.push(3+rnd(B-2));
 let m=outside+lost+good.reduce((a,d)=>a+d+1,0),s=outside+good.reduce((a,d)=>a+Math.ceil((d+3)/2),0);
 assert(2*s>=m+m/(B+1)-2*lost,"global service ledger");counts.serviceLedgers++;
 // Numerical parameter demonstration (not a universal bound on constants).
 let c=0.02,C=100,SB=(B+1)*2**B,K=1e6*SB,g=Math.floor(c*K/(16*C*Math.log2(2*K)));
 if(g>=4){assert(C*(g*Math.log2(2*g)+2*SB+3)<=c*K/2,"damaged omission fee");counts.priceThresholds++}
}
counts.intervalCutTests=0;
for(let trial=0;trial<10000;trial++){
 let B=1+rnd(12),n=5+rnd(240),N=1+rnd(100),A=[];
 for(let i=0;i<N;i++){let l=rnd(n),r=Math.min(n-1,l+1+rnd(B));if(r>l)A.push([l,r,rnd(3)===0])}
 let selected=[];for(let x of A)if(x[2]&&!selected.some(y=>x[0]<=y[1]&&y[0]<=x[1]))selected.push(x);
 let removed=new Set;for(let [l,r] of selected)for(let i=Math.max(0,l-B);i<=Math.min(n-1,r+B);i++)removed.add(i);
 assert(removed.size<=(3*B+1)*selected.length,"pad count");
 for(let [l,r,bad] of A)if(bad)assert(removed.has(l)&&removed.has(r),"nonexact span contacts survive");
 let comp=Array(n).fill(-1),c=-1,prev=false;
 for(let i=0;i<n;i++){if(removed.has(i)){prev=false;continue}if(!prev)c++;comp[i]=c;prev=true}
 for(let [l,r] of A)for(let i=l;i<=r;i++)if(comp[i]>=0)for(let j=i+1;j<=r;j++)if(comp[j]>=0)assert(comp[i]===comp[j],"span crosses padded label gap");
 counts.intervalCutTests++;
}
let result={status:"passed",scope:"Synthetic binary series-parallel exact cells, actual terminal path enumeration, private unused support tests and service/price arithmetic. No physical-decoration or global proof certification.",...counts};if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));result;