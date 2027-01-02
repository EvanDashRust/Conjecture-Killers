// Pass 845: deterministic verification of local three-bin surgery and deletion accounting.
// No external dependencies or imported code. This is finite geometry, not graph enumeration.
const assert=(x)=>{if(!x)throw new Error("assertion failed")};
let triples=0, comparisons=0, localCharges=0, finalBills=0;
const permutations=[["I","J","K"],["J","I","K"],["J","K","I"]];
for (const order of permutations) {
  const word=order[1]==="I"?"KKJJ":"JJKK";
  const tips=order.flatMap(b=>b==="I"?[...word].map((x,i)=>({b,i,x})):Array.from({length:2},(_,i)=>({b,i})));
  const ears=[];
  for(const t of ["J","K"]){
    const a=tips.map((v,i)=>v.b==="I"&&v.x===t?i:-1).filter(i=>i>=0);
    const b=tips.map((v,i)=>v.b===t?i:-1).filter(i=>i>=0).reverse();
    for(let j=0;j<2;j++)ears.push([a[j],b[j]]);
  }
  const key=(a,b)=>[a,b].sort((x,y)=>x-y).join(",");
  const es=new Set(ears.map(([a,b])=>key(a,b)));
  const path=[0,5,6,3,4,1,2,7];
  for(let j=0;j<7;j++)assert(j%2===0?es.has(key(path[j],path[j+1])):Math.abs(path[j]-path[j+1])===1&&Math.min(path[j],path[j+1])%2===1);
  assert(new Set(path).size===8);
  // Vary coordinates: short within bins, larger outside; vary all four ear prices.
  for(let rep=0;rep<2048;rep++){
    let x=[0];for(let i=1;i<8;i++)x.push(x[i-1]+(tips[i].b===tips[i-1].b?1+((rep>>((i+rep)%8))%8):17+(rep%47)));
    const p=ears.map((_,i)=>1<<((rep>>(2*i))&3));
    let length=0, openId=x[7]+1, actual=[x[0]], adj=new Set();
    for(let i=0;i<x[7];i++)adj.add(key(i,i+1));
    const routes=ears.map(([a,b],i)=>{let r=[x[a]];for(let j=1;j<p[i];j++)r.push(openId++);r.push(x[b]);for(let j=1;j<r.length;j++)adj.add(key(r[j-1],r[j]));return r;});
    for(let j=0;j<7;j++){let a=path[j],b=path[j+1],r;if(j%2===0){const z=ears.findIndex(([c,d])=>key(a,b)===key(c,d));r=routes[z].slice();if(r[0]!==x[a])r.reverse();}else{r=[x[a]];let step=Math.sign(x[b]-x[a]);for(let v=x[a]+step;v!==x[b]+step;v+=step)r.push(v);}assert(r[0]===actual[actual.length-1]);actual.push(...r.slice(1));length+=r.length-1;}
    assert(new Set(actual).size===actual.length);for(let j=1;j<actual.length;j++)assert(adj.has(key(actual[j-1],actual[j])));
    let deleted=0;for(let j=0;j<8;j+=2){assert(tips[j].b===tips[j+1].b);deleted+=x[j+1]-x[j];}
    assert(x[7]-x[0]-length===deleted-p.reduce((a,b)=>a+b,0));triples++;
  }
}
for(let W=0;W<=25;W++)for(let M=1;M<=32;M++){
  const T=W+4*M+2;
  for(let ds=T;ds<=T+3;ds++)for(let dt=1;dt<=8;dt++){assert(ds+dt-2*M>W);comparisons++}
  for(let s=1;s<=W;s++)for(let p=1;p<=M;p++){let l=s+p;assert(3*l+1<=4*l);assert(l<=(M+1)*s);localCharges++}
}
for(let A=1;A<=10;A++)for(let C=1;C<=100;C++){
  const M=Math.ceil(1000*A*(C+1)), Cprime=1000*(C+1)*(M+1);
  for(let W=0;W<=8;W++)for(let J=0;J<=10;J++){
    const h=3, L=1+h+(J+1)*(1+W),m=Cprime*L;
    const e=A*m/M+4*(M+1)*W+4*(W+4*M+2)*J;
    assert(e<=A*m/M+32*(M+1)*L);
    assert(e+C*(L+2*e)<m/2);
    finalBills++;
  }
}
console.log(JSON.stringify({triples,comparisons,localCharges,finalBills}));