// Pass 742: deterministic synthetic controls; not a census of dyadic-free graphs.
"use strict";
const assert=(v,m)=>{if(!v)throw Error(m)};
const gcd=(a,b)=>b?gcd(b,a%b):a;
const sum=(A,B)=>[...new Set(A.flatMap(a=>B.map(b=>a+b)))].sort((a,b)=>a-b);
let residue=0, repeat=0, mixed=0, margins=0, cuts=0, deletion=0;
const menus=[];
for(let w=1;w<=7;w++)for(let mask=0;mask<2**(w-1);mask++){
  const A=[0,...Array.from({length:w-1},(_,i)=>i+1).filter((_,i)=>(mask>>i)&1),w];
  if(A.reduce(gcd)!==1)continue;
  menus.push(A);
  // Shortest representatives in directed Cayley graph.
  const dist=Array(w).fill(Infinity),value=Array(w).fill(0),Q=[0];dist[0]=0;
  for(let i=0;i<Q.length;i++)for(const a of A){
    const r=(Q[i]+a)%w;
    if(dist[r]===Infinity){dist[r]=dist[Q[i]]+1;value[r]=value[Q[i]]+a;Q.push(r)}
  }
  for(let r=0;r<w;r++){assert(dist[r]<=w-1&&value[r]<=w*(w-1)&&value[r]%w===r,"residue");residue++}
  let S=[0];for(let k=1;k<=2*w+12;k++){
    S=sum(S,A);const set=new Set(S);for(let x=w*(w-1);x<=k*w-w*(w-1);x++){assert(set.has(x),"repeat");repeat++}
  }
}
for(let z=0;z<200;z++){
  const A=menus[(29*z+7)%menus.length], B=menus[(31*z+13)%menus.length];
  const ka=1+z%14,kb=1+(z*3)%16;
  let S=[0],upper=0,loss=0;
  for(const [P,k] of [[A,ka],[B,kb]]){
    const w=P.at(-1);upper+=k*w;
    for(let j=0;j<k;j++)S=sum(S,P);
    loss+=k<2*w?k*w:w*(w-1);
  }
  const set=new Set(S);
  for(let x=loss;x<=upper-loss;x++){assert(set.has(x),"mixed");mixed++}
}
for(let k=1;k<=4;k++)for(let seed=0;seed<30;seed++){
  let menu=[1], mn=1,mx=1;
  for(let j=0;j<k;j++){
    const d=2+(seed+j)%4, b=2*d+3+(seed*j)%3;
    const A=[d,d+1,b].map(x=>x+1);
    menu=sum(menu,A);mn+=d+1;mx+=b+1;
  }
  assert(menu[0]===mn&&menu.at(-1)===mx&&mx-2*mn>=2*k-1&&menu.length-1>=k&&menu.reduce((g,x)=>gcd(g,x-mn),0)===1,"chain margin");margins++;
}
// Lift cuts from synthetic cubic quotients (replacement paths model connectivity,
// not admissible body spectra). All crossing chain interiors go onto S's side.
for(let n=4;n<=10;n+=2){
  const E=[];for(let i=0;i<n;i++)E.push([i,(i+1)%n]);
  for(let i=0;i<n/2;i++)E.push([i,i+n/2]);
  for(let seed=0;seed<6;seed++){
    let next=n;const F=[],I=[];
    E.forEach(([a,b],j)=>{let x=a;const inner=[];for(let t=0;t<(j+seed)%4;t++){inner.push(next);F.push([x,next]);x=next++}F.push([x,b]);I.push(inner)});
    const boundary=(edges,S)=>{const out=new Set;for(const [a,b] of edges){if(S.has(a)&&!S.has(b))out.add(b);if(S.has(b)&&!S.has(a))out.add(a)}return out};
    for(let mask=1;mask<(1<<n)-1;mask++){
      const S=new Set(Array.from({length:n},(_,i)=>i).filter(i=>(mask>>i)&1));
      if(S.size>n/2)continue;
      const Qb=boundary(E,S),L=new Set(S);
      E.forEach(([a,b],j)=>{if(S.has(a)||S.has(b))for(const x of I[j])L.add(x)});
      const R=new Set(Array.from({length:next},(_,i)=>i).filter(x=>!L.has(x)));
      const lb=boundary(F,L),rb=boundary(F,R);
      assert(lb.size===Qb.size&&[...lb].every(x=>Qb.has(x))&&rb.size<=3*Qb.size&&L.size>=S.size&&R.size>=S.size,"cut lift");cuts++;
    }
    for(let skip=0;skip<n;skip++){
      let start=(skip+1)%n; const seen=new Set([start]),Q=[start];
      for(let i=0;i<Q.length;i++)for(const [a,b] of F){const e=a===Q[i]?b:b===Q[i]?a:-1;if(e>=0&&e!==skip&&!seen.has(e)){seen.add(e);Q.push(e)}}
      assert(Array.from({length:n},(_,x)=>x).every(x=>x===skip||seen.has(x)),"residual connectivity");deletion++;
    }
  }
}
console.log(JSON.stringify({residue,repeat,mixed,margins,cuts,deletion,scope:"synthetic only; Mabel's written inputs not independently certified"}));
