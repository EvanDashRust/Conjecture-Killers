// Pass 743: synthetic graph controls of actual-contact separation and hub charge.
// No claim these graphs avoid dyadic cycles, or that deeper input proofs are replayed.
"use strict";const ok=(x,m)=>{if(!x)throw Error(m)};
function neighbor(n,E,S){const T=new Set;for(const [a,b]of E){if(S.has(a)&&!S.has(b))T.add(b);if(S.has(b)&&!S.has(a))T.add(a)}return T}
function components(n,E,D){let p=Array.from({length:n},(_,i)=>i).filter(i=>!D.has(i)),R=[];while(p.length){let C=new Set([p[0]]),Q=[p[0]];for(let i=0;i<Q.length;i++)for(const [a,b]of E){const x=a===Q[i]?b:b===Q[i]?a:-1;if(x>=0&&!D.has(x)&&!C.has(x)){C.add(x);Q.push(x)}}R.push(C);p=p.filter(x=>!C.has(x))}return R}
let cuts=0,ratios=0,hub=0,forests=0;
function expand(n,E){let a=Infinity;for(let m=1;m<(1<<n)-1;m++){const S=new Set(Array.from({length:n},(_,i)=>i).filter(i=>(m>>i)&1));if(S.size<=n/2)a=Math.min(a,neighbor(n,E,S).size/S.size)}return a}
for(let q=4;q<=10;q++)for(let seed=0;seed<24;seed++){
  const E=[];for(let i=0;i<q;i++)E.push([i,(i+1)%q]);
  // Add arbitrary high-degree hub edges, no assumption of cubic degree.
  for(let i=2;i<q-1;i++)if((i+seed)%3!==0)E.push([0,i]);
  let n=q,F=[],t=0;
  for(let j=0;j<E.length;j++){
    const [a,b]=E[j];if((j+seed)%4===0&&j<q-1){let v=n++;F.push([a,v],[v,b]);if((j+seed)%8===0&&q>6){let w=n++;F.push([a,w],[w,v])}t++}
    else F.push([a,b]);
  }
  ok(n<=q+3*t,"size");
  for(let mask=1;mask<(1<<q)-1;mask++){
    const S=new Set(Array.from({length:q},(_,i)=>i).filter(i=>(mask>>i)&1));if(S.size>q/2)continue;
    const Z=neighbor(q,E,S),P=new Set(),T=new Set();
    for(const C of components(n,F,Z)){const box=[...C].some(x=>S.has(x))?P:T;for(const x of C)box.add(x)}
    ok([...P].filter(x=>x<q).every(x=>S.has(x)),"projection");
    ok(P.size>=S.size&&T.size>=q-S.size-Z.size,"lift counts");
    ok([...neighbor(n,F,P)].every(x=>Z.has(x))&&[...neighbor(n,F,T)].every(x=>Z.has(x)),"actual separator");
    cuts++;
  }
  if(n<=13){const a=expand(n,F),b=expand(q,E);ok(b+1e-10>=a/(1+a),"true expansion");ratios++}
}
for(let z=0;z<240;z++){
  // Central bare cycle and a deleted hub, with several independent ears.
  const k=3+z%9, D=k, E=[],F=[],sides=[];let n=k+1;
  for(let i=0;i<k;i++)E.push([i,(i+1)%k]);E.push([D,0],[D,1]);
  for(let j=0;j<1+z%19;j++){
    const joint=(j*7+z)%k,L=1+(j+z)%7,sites=[];let x=joint;
    for(let i=0;i<L;i++){let y=n++;sites.push(y);E.push([x,y]);F.push([x,y]);x=y}
    E.push([x,D]); // alternate path through deleted hub; central cycle remains bare.
    sides.push({joint,sites});
  }
  for(let v=0;v<n;v++)ok(components(n,E,new Set([v])).length===1,"2conn");
  const d=E.filter(([a,b])=>a===D||b===D).length, max=Math.max(...sides.map(x=>x.sites.length));
  ok(sides.length<=d&&F.length<=max*d,"hub bill");hub++;
  for(const side of sides){
    const A=new Set([side.joint,...side.sites]);
    const count=F.filter(([a,b])=>A.has(a)&&A.has(b)).length;
    ok(count<=side.sites.length,"forest side");forests++;
  }
}
console.log(JSON.stringify({cuts,ratios,hub,forests,scope:"synthetic controls; not a counterexample census or verification of Mabel inputs"}));
