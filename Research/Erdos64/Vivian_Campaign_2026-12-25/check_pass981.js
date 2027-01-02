// Pass 981: exact complement degree ledger and two-slot exterior closing layouts.
const ck=(b,m)=>{if(!b)throw Error(m)};
let fixtures=0,removals=0,poles=0,pairs=0,folds=0,cycles=0;
for(let k=3;k<=14;k++)for(let mode=0;mode<8;mode++){
 const x=0,q=1,adj=[[],[]];let V=()=>{adj.push([]);return adj.length-1};
 const E=(a,b)=>{if(!adj[a].includes(b)){adj[a].push(b);adj[b].push(a)}};
 const path=(a,b,len)=>{let p=[a];for(let i=1;i<len;i++){let v=V();E(p.at(-1),v);p.push(v)}E(p.at(-1),b);p.push(b);return p};
 let W=Array.from({length:k},V),slots=[];
 // artificial exterior cycle with q one ordinary bivalent and each w exactly two neighbors.
 let cyc=[q,...W];for(let i=0;i<cyc.length;i++)path(cyc[i],cyc[(i+1)%cyc.length],3);
 for(let i=0;i<k;i++){let S=new Set(path(x,W[i],4+(i+mode)%3).slice(1,-1));if((i+mode)%2===0)for(let v of path(x,W[i],5).slice(1,-1))S.add(v);slots.push(S)}
 const degree=(v,X)=>adj[v].filter(w=>X.has(w)).length;
 let all=new Set(Array.from({length:adj.length},(_,i)=>i));
 for(let i=0;i<k;i++){let X=new Set([...all].filter(v=>!slots[i].has(v)));ck(degree(W[i],X)===2&&degree(q,X)===2,"complement poles");ck(degree(x,X)>=2,"actual hub degree");poles++;removals++}
 for(let i=0;i<k;i++)for(let j=i+1;j<k;j++){
  let X=new Set([...all].filter(v=>!slots[i].has(v)&&!slots[j].has(v))),a=W[i],b=W[j];
  ck(degree(a,X)===2&&degree(b,X)===2&&degree(q,X)===2,"pair deficit ledger");
  ck(!adj[a].includes(b)&&!adj[a].some(v=>X.has(v)&&adj[b].includes(v)),"separate pair");
  let map=v=>v===b?a:v,F=Array.from({length:adj.length},()=>[]);
  for(let v of X)for(let w of adj[v])if(v<w&&X.has(w)){
    let p=map(v),q=map(w);ck(p!==q&&!F[p].includes(q),"simple fold");F[p].push(q);F[q].push(p);
  }
  const DFS=(v,P)=>{for(let w of F[v])if(w===a&&P.length>=3){let p=adj[a].includes(P[1])?a:b,r=adj[a].includes(P.at(-1))?a:b;if(p!==r){
     let Q=[p,...P.slice(1),r];ck(Q.every((z,h)=>h===0||adj[Q[h-1]].includes(z))&&new Set(Q).size===Q.length,"exact lift");cycles++;
    }}else if(!P.includes(w)&&P.length<8)DFS(w,[...P,w])};DFS(a,[a]);folds++;pairs++;
 }
 fixtures++;
}
console.log(JSON.stringify({fixtures,removals,poles,pairs,folds,cycles}));
