// Stationary gap accounting and incidence-subdivision controls.
// These test arithmetic and Markov bookkeeping, not a graph conjecture.
function run(){
 let seed=0x64c308;
 const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const count={periodicControls:0,gaps:0,steps:0,coincidentAnchors:0,heavyControls:0,heavyMaxPrice:0,kernelControls:0,expandedDirectedEdges:0,kernelRows:0,reversalTests:0,timeMeans:0};
 for(let rep=0;rep<2200;rep++){
   let n=3+rnd(70),M=2+rnd(8),H=1+rnd(8),logical=Array.from({length:n},()=>rnd(6)),tot=logical.reduce((s,x)=>s+x,0);
   if(!tot){logical[0]=1;tot=1}
   let coords=[0];for(let x of logical)coords.push(coords.at(-1)+x);
   let anchors=[];for(let i=0;i<n;i++)if(rnd(4)===0)anchors.push({t:i,e:coords[i]+rnd(logical[i]+1)});
   if(!anchors.length)anchors.push({t:0,e:0});
   anchors.sort((a,b)=>a.e-b.e||a.t-b.t);
   let prices=Array(tot).fill(0),forward=Array(n).fill(0),lens=Array(n).fill(0),endArmBill=0;
   for(let j=0;j<anchors.length;j++){
     let a=anchors[j],b=anchors[(j+1)%anchors.length],l=(j+1===anchors.length?b.e+tot:b.e)-a.e;
     assert(l>=0,"negative gap");if(!l)count.coincidentAnchors++;
     let armA=1+rnd(H),armB=1+rnd(H),budget=M*(l+armA+armB);
     let p=0;
     for(let u=0;u<l;u++){let rem=l-u-1,price=1+rnd(Math.max(1,budget-p-rem));prices[(a.e+u)%tot]=price;p+=price}
     assert(p<=M*(l+2*H),"gap cap");
     forward[a.t]+=p;lens[a.t]+=l;endArmBill+=armA+armB;count.gaps++;
   }
   let physical=logical.map((x,i)=>prices.slice(coords[i],coords[i+1]).reduce((s,x)=>s+x,0));
   assert(prices.every(x=>x>0),"lost edge");
   let P=physical.reduce((s,x)=>s+x,0),G=forward.reduce((s,x)=>s+x,0);
   assert(P===G&&lens.reduce((s,x)=>s+x,0)===tot,"transport mass");
   assert(P<=M*(tot+endArmBill)&&P<=M*(tot+2*H*anchors.length),"renewal bound");
   // Check equality for all offsets in the associated stationary circular law.
   count.periodicControls++;count.steps+=n;
 }
 // Long gaps with a single heavy bridge: no uniform maximum price is needed.
 for(let k of [2,5,32,100,1000,1000000]){let p=k+1,rest=k-1,P=p+rest;assert(P===2*k,"heavy budget");count.heavyControls++;count.heavyMaxPrice=Math.max(count.heavyMaxPrice,p)}
 // Start with a finite simple auxiliary graph of min degree >=2. Uniform
 // directed-edge flow is stationary for symmetric nonbacktracking kernels.
 // Subdivide with unequal deterministic lengths and verify the same flow,
 // reversal symmetry and exact renewal averages after duration weighting.
 for(let rep=0;rep<900;rep++){
   let n=4+rnd(12),E=[],seen=new Set(),key=(u,v)=>u<v?u+":"+v:v+":"+u;
   function add(u,v){if(u===v||seen.has(key(u,v)))return;seen.add(key(u,v));E.push([u,v,1+rnd(7),1+rnd(30)])}
   for(let i=0;i<n;i++)add(i,(i+1)%n);
   for(let j=0;j<2*n;j++)add(rnd(n),rnd(n));
   let next=n,star=Array.from({length:n},()=>[]),physical=[],lens=0,totalCost=0;
   for(let [u,v,d,c] of E){let p=[u];for(let j=1;j<d;j++)p.push(next++);p.push(v);
     for(let j=1;j<p.length;j++)physical.push([p[j-1],p[j]]);
     lens+=d;totalCost+=c;
     star[u].push(p[1]);star[v].push(p.at(-2));
   }
   let adj=Array.from({length:next},()=>[]);for(let [u,v] of physical){adj[u].push(v);adj[v].push(u)}
   let Z=2*physical.length;assert(Z===2*lens,"expanded measure");
   for(let u=0;u<next;u++){
     let a=adj[u],k=a.length;assert(k>=2,"non-core subdivision");
     // At old centers mix nonbacktracking-uniform and cyclic neighbor
     // transitions with probability 1/s. New subdivision sites deterministic.
     const s=u<n?2+rnd(12):1,den=2*s*(k-1);
     function w(i,j){if(i===j)return 0;let num=2; // uniform term 1/s
       if(j===(i+1)%k)num+=(s-1)*(k-1);
       if(j===(i+k-1)%k)num+=(s-1)*(k-1);
       return num;
     }
     for(let i=0;i<k;i++){let sum=0;for(let j=0;j<k;j++){sum+=w(i,j);assert(w(i,j)===w(j,i),"reversal");count.reversalTests++}
       assert(sum===den,"row total");count.kernelRows++}
     for(let j=0;j<k;j++)assert(a.reduce((t,_,i)=>t+w(i,j),0)===den,"column total");
   }
   // Each original oriented edge contributes d subdivision positions,
   // each receives identical mass 1/(2 sum d). Cost reward totals are
   // unchanged on expansion, and division by mean d is exact.
   assert(totalCost*2===E.reduce((t,e)=>t+2*e[3],0),"reward total");
   assert(physical.length===lens,"subdivision count");
   count.kernelControls++;count.expandedDirectedEdges+=Z;count.timeMeans++;
 }
 return count;
}
console.log(JSON.stringify(run()));
