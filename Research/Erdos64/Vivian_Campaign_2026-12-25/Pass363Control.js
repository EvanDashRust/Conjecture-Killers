/* Run: node Pass363Control.js */
function control363(){
 const assert=(v,m)=>{if(!v)throw Error(m)};
 const pow=x=>x>=2&&(x&(x-1))===0;
 const gcd=(a,b)=>b?gcd(b,a%b):a;
 let seed=363299;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
 function sched(es){let a=[...es].sort((s,t)=>s.j-t.j||s.i-t.i),F=[{v:0,bank:[]}];for(let k=0;k<a.length;k++){let e=a[k],j=k-1;while(j>=0&&a[j].j>e.i)j--;let old=F[j+1],take={v:old.v+e.delta,bank:[...old.bank,e]};F.push(take.v>F[k].v?take:F[k])}return F.at(-1)}
 let rec={binaryFamilies:0,banks:0,spectrumTests:0,cycleTests:0,reservoirCases:0,reservoirProgressions:0,reservoirValues:0,foldGraphs:0,foldedCycleWitnesses:0,properWitnesses:0,internalWitnesses:0};
 for(let t=0;t<2500;t++){
   let d=6+rnd(28),n=1+rnd(10),es=[];
   for(let i=0;i<n;i++){let g=1+rnd(d),x=rnd(d-g+1),p=2;while(p<=g)p*=2;p*=1<<rnd(3);es.push({i:x,j:x+g,p,delta:p-g})}
   let w=Math.max(...es.map(e=>e.delta))-1+rnd(4),m=20+rnd(500),u=m+w;
   let best=sched(es),Q=0,S=new Set();
   for(let mask=0;mask<1<<n;mask++){
      let a=es.filter((_,i)=>mask>>i&1).sort((x,y)=>x.i-y.i);
      if(a.some((e,i)=>i&&a[i-1].j>e.i))continue;
      let q=a.reduce((s,e)=>s+e.delta,0);Q=Math.max(Q,q);
      // every subset of an independent family is enumerated here directly
      S.add(q);rec.banks++;
   }
   assert(best.v===Q,"weighted schedule");
   let direct=new Set();for(let z of S)for(let k=m;k<=u;k++)direct.add(k+z);
   assert(direct.size===u+Q-m+1,"binary outside interval");
   for(let v=m;v<=u+Q;v++)assert(direct.has(v),"gap in binary closure");
   rec.binaryFamilies++;rec.spectrumTests+=direct.size;
   let b=4;while(b<m)b*=2;assert([...direct].some(x=>pow(x)&&x>=4)===(b<=u+Q),"dyadic test");rec.cycleTests++;
 }
 for(let t=0;t<4000;t++){
    let B=2+rnd(13),counts=Array(B+1).fill(0);
    for(let i=1;i<=B;i++)if(rnd(3)!==0)counts[i]=B+rnd(5*B);
    let A=[];for(let i=1;i<=B;i++)if(counts[i])A.push(i);if(!A.length)continue;
    rec.reservoirCases++;
    let g=A.reduce(gcd),a=A.reduce((x,y)=>counts[x]>=counts[y]?x:y),res=new Set([0]),queue=[0],reserve=Array(B+1).fill(0),dist=new Map([[0,0]]);let C=0;
    while(queue.length){let x=queue.shift();for(let e of A){let y=(x+e)%a;if(!res.has(y)){res.add(y);queue.push(y);reserve[e]++;C+=e;dist.set(y,dist.get(x)+e)}}}
    assert(res.size===a/g,"residue subgroup");assert(C< B*B&&reserve.every((r,i)=>r<=counts[i]),"reservoir count");
    if(counts[a]*a<C+B)continue;
    let Q=A.reduce((s,e)=>s+counts[e]*e,0);
    let bits=1n;for(let e of A)for(let i=0;i<counts[e];i++)bits|=bits<<BigInt(e);
    for(let z=C;z<=Q-C;z+=g){assert((bits>>BigInt(z)&1n)===1n,"progression");rec.reservoirValues++}
    rec.reservoirProgressions++;
 }
 // Synthetic folded graphs: W vertices 0..n-1, root n.
 // Root edges correspond to distinct original contacts (random labels) or same contact.
 // Every simple cycle through root opens into an actual W path; equal labels close it at one contact.
 for(let t=0;t<3000;t++){
   let n=3+rnd(6),k=2+rnd(4),adj=Array.from({length:n+1},()=>[]),label=new Map();
   for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd(4)===0){adj[i].push(j);adj[j].push(i)}
   for(let i=0;i<n;i++)if(rnd(2)===0){let z=rnd(k);label.set(i,z);adj[n].push(i);adj[i].push(n)}
   rec.foldGraphs++;
   function dfs(v,start,path,seen){
      for(let z of adj[v]){
        if(z===n){if(path.length>=2&&start<v&&pow(path.length+1)&&path.length+1>=4){
          const p=path.length+1;assert(label.has(start)&&label.has(v)&&path.length-1+2===p,"fold price");
          rec.foldedCycleWitnesses++;
          if(label.get(start)!==label.get(v))rec.properWitnesses++;else rec.internalWitnesses++;
        }}else if(!(seen>>z&1))dfs(z,start,[...path,z],seen|1<<z)
      }
   }
   for(let s of adj[n])dfs(s,s,[s],1<<s);
 }
 return rec
}
console.log(JSON.stringify(control363(),null,2));
