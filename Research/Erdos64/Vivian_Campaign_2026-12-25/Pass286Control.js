// Pass 286: exact finite check for uniform-even-subgraph edge marginals.
// Every spanning even edge subset is a cycle-space element. A nonbridge has
// cardinality exactly half of all subsets; the proof toggles a simple cycle.
let graphs=0,edgesChecked=0,cycleSpaceStates=0;
const assert=(x,m)=>{if(!x)throw Error(m)};
for(let n=2;n<=5;n++){
 const all=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)all.push([i,j]);
 for(let mask=1;mask<2**all.length;mask++){
  const E=all.filter((_,i)=>mask>>i&1),m=E.length;
  function connected(skip=-1){let seen=new Set([0]),queue=[0];for(let k=0;k<queue.length;k++){let v=queue[k];E.forEach(([a,b],i)=>{if(i===skip)return;let w=a===v?b:b===v?a:-1;if(w>=0&&!seen.has(w)){seen.add(w);queue.push(w)}})}return seen.size===n}
  if(!connected())continue;
  let count=0,occ=Array(m).fill(0);
  for(let sub=0;sub<2**m;sub++){
   let parity=0;for(let j=0;j<m;j++)if(sub>>j&1)parity^=(1<<E[j][0])^(1<<E[j][1]);
   if(parity!==0)continue;
   count++;for(let j=0;j<m;j++)if(sub>>j&1)occ[j]++;
  }
  for(let j=0;j<m;j++){assert(connected(j)?2*occ[j]===count:occ[j]===0,"edge distribution");edgesChecked++}
  graphs++;cycleSpaceStates+=count;
 }
}
console.log(JSON.stringify({connectedLabelledGraphs:graphs,edgeMarginals:edgesChecked,evenSubgraphs:cycleSpaceStates},null,2));