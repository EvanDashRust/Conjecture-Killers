// Pass 636 controls: cluster bypass cover, batch preservation, and guarded selection.
let seed=636;
const rand=n=>{seed=(seed*1664525+1013904223)>>>0;return seed%n};
const assert=(x,msg)=>{if(!x)throw Error(msg)};
let covers=0,paths=0,triples=0,scales=0,batches=0;
for(let test=0;test<6000;test++){
  const L=30+rand(100), N=1+rand(40), labels=Array.from({length:L+1},(_,i)=>i).filter(()=>rand(3)===0);
  if(labels.length<3)continue;
  let intervals=[];
  for(let j=0;j<N;j++){
    let a=labels[rand(labels.length)],b=labels[rand(labels.length)];if(a>b)[a,b]=[b,a];
    if(b-a>=2)intervals.push({a,b,id:j,p:1+rand(30)});
  }
  let targets=labels.filter(y=>intervals.some(I=>I.a<y&&y<I.b));
  let keep=intervals.slice();
  for(let j=keep.length-1;j>=0;j--){
    let trial=keep.filter((_,k)=>k!==j);
    if(targets.every(y=>trial.some(I=>I.a<y&&y<I.b)))keep=trial;
  }
  assert(keep.length<=targets.length,"private witness label");
  for(let x=0;x<=L;x++)assert(keep.filter(I=>I.a<=x&&x<=I.b).length<=4,"closed depth");
  const colors=[[],[],[],[]];
  for(const I of keep.sort((a,b)=>a.a-b.a||a.b-b.b)){
    const c=colors.find(a=>a.every(J=>J.b<I.a));assert(c,"four colors");c.push(I);
  }
  const allBatches=[];
  for(const color of colors){
    // Fixed cap exceeds maximum individual donor price.
    const cap=60;let batch=[],bill=0;
    for(const I of color){
      if(bill+I.p>cap){allBatches.push(batch);batch=[];bill=0;}
      batch.push(I);bill+=I.p;
    }
    if(batch.length)allBatches.push(batch);
  }
  const hits=allBatches.map(()=>0);
  for(const y of targets){
    let j=allBatches.findIndex(B=>B.some(I=>I.a<y&&y<I.b));
    assert(j>=0,"strictly skipped target");hits[j]++;
  }
  if(targets.length)assert(Math.max(...hits)*hits.length>=targets.length,"one batch retains mass");
  for(const B of allBatches){
    let route=[],pos=0;
    for(const I of B){
      for(;pos<=I.a;pos++)route.push("r"+pos);
      for(let k=1;k<I.p;k++)route.push("d"+I.id+":"+k);
      pos=I.b;
    }
    for(;pos<=L;pos++)route.push("r"+pos);
    assert(new Set(route).size===route.length,"simple modified reference");
    for(const I of B)for(let y=I.a+1;y<I.b;y++)assert(!route.includes("r"+y),"interior skipped");
    paths++;
  }
  covers++;batches+=allBatches.length;
}
for(let j=0;j<15000;j++){
  const a=rand(100), b=a+1+rand(100), c=b+1+rand(100), x=1+rand(100),y=1+rand(100),z=1+rand(100);
  const d1=x+y,d2=y+z,d3=x+z;
  assert(!(d1===b-a&&d2===c-b&&d3===c-a),"three exact tree pairs impossible");
  assert(d1+d2-d3===2*y,"middle arm identity");
  triples++;
}
for(let j=0;j<20000;j++){
  const b=1+rand(10000),C=1+rand(8),t=3+rand(8);
  const labels=Array.from({length:1+rand(80)},()=>1+rand(3*b)).filter((v,i,a)=>a.indexOf(v)===i);
  const cap=1+rand(b);const offers=labels.map(d=>({d,k:Math.min(cap,b,C*d)}));
  const far=offers.filter(o=>o.d>=b),near=offers.filter(o=>o.d<b);
  const bins=new Map();for(const o of near){const k=Math.floor(Math.log2(o.d));if(!bins.has(k))bins.set(k,[]);bins.get(k).push(o);}
  const chosen=far.length>=t?far:[...bins.values()].find(v=>v.length>=t);
  if(chosen){
    for(let u of chosen)for(let v of chosen)if(u.d<v.d)assert(Math.min(b,C*v.d)<=2*C*u.d,"guard price bound");
  }else{
    // Every bin has <t labels. For any fixed L0, top bins use individual cap,
    // lower bins form a geometric sum. No dependence on the number of scales.
    const L0=1+rand(15),J=Math.floor(Math.log2(b));
    const T=offers.reduce((a,o)=>a+o.k,0);
    assert(T<=(t-1)*(L0+2)*cap+4*C*(t-1)*b/2**L0+1e-6,"geometric tail bound");
  }
  scales++;
}
const result={covers,paths,batches,triples,scales};
if(typeof text==="function")text(result);else console.log(JSON.stringify(result));