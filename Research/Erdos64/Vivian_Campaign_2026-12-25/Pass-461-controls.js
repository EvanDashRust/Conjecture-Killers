// Pass 461 controls: node Pass-461-controls.js
let seed=4612026;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n)}
function ok(v,s){if(!v)throw Error(s)}
const R={sumCases:0,stepChecks:0,thresholdCases:0,regionGraphs:0,restoredCuts:0,colorCases:0,exitRecords:0};
for(let trial=0;trial<10000;trial++){
 const k=1+rnd(8),g=2+rnd(100),A=[];let totalMin=0,totalMax=0;
 for(let i=0;i<k;i++){let c=1+rnd(20),S=[c];for(let j=0;j<rnd(5);j++)S.push(S[S.length-1]+1+rnd(g-1));A.push(S);totalMin+=S[0];totalMax+=S[S.length-1]}
 let v=totalMin,steps=[v];
 for(const S of A)for(let j=1;j<S.length;j++){v+=S[j]-S[j-1];steps.push(v);R.stepChecks++}
 ok(v===totalMax&&steps.every((v,i)=>i===0||v-steps[i-1]<g),"product stepping");
 const a=totalMin+rnd(1+Math.max(0,totalMax-totalMin)),b=a+g;
 if(totalMax>=b){ok(steps.some(v=>v>a&&v<b),"gap crossing");R.thresholdCases++}
 R.sumCases++;
}
function reach(A,V,S){const seen=new Set(),Q=S.filter(v=>V.has(v));for(let i=0;i<Q.length;i++){let u=Q[i];if(seen.has(u))continue;seen.add(u);for(const w of A[u])if(V.has(w)&&!seen.has(w))Q.push(w)}return seen}
for(let t=0;t<2500;t++){
 const k=2+rnd(5),size=3+rnd(5),n=k*size,A=Array.from({length:n},()=>new Set());
 function add(u,v){if(u!==v){A[u].add(v);A[v].add(u)}}
 // Disjoint connected regions, each with its own literal interval of two vertices.
 for(let j=0;j<k;j++)for(let i=1;i<size;i++)add(j*size+i-1,j*size+i);
 for(let i=0;i<2*n;i++)add(rnd(n),rnd(n));
 const exits=[];
 for(let j=0;j<k;j++){
  const H=new Set(Array.from({length:size},(_,i)=>j*size+i)),I=[j*size,j*size+1],B=new Set([...H].filter(v=>[...A[v]].some(w=>!H.has(w))));
  for(let trial=0;trial<12;trial++){
   const Z=new Set([...H].filter(()=>rnd(3)!==0)),V0=new Set([...H].filter(v=>!Z.has(v))),U=reach(A,V0,I);
   if([...U].some(v=>B.has(v)))continue;
   const all=new Set([...U,...Z,...I]),F=reach(A,all,I);
   ok(I.every(v=>F.has(v)),"restored rail");
   for(const v of F)if(!Z.has(v))ok([...A[v]].every(w=>F.has(w)),"all noncut stars restored");
   R.restoredCuts++;
  }
  // Direct outward edges are a synthetic bank of disjoint inside supports.
  for(const v of B){let w=[...A[v]].find(w=>!H.has(w));exits.push({j,w});R.exitRecords++}
 }
 let best=0;for(let mask=0;mask<(1<<k);mask++){let count=0;for(const e of exits)if((mask>>e.j&1)&&!(mask>>Math.floor(e.w/size)&1))count++;best=Math.max(best,count)}
 ok(4*best>=exits.length,"quarter colored exit bank");R.colorCases++;R.regionGraphs++;
}
R.note="Synthetic sum and cut restoration tests only. No verification of the imported extremal or signed interval theorem.";
console.log(JSON.stringify(R,null,2));
