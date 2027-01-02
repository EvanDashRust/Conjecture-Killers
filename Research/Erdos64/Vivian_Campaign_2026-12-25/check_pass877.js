// Pass 877 finite checks: node check_pass877.js
const A=(b,m)=>{if(!b)throw Error(m)};
const range=n=>Array.from({length:n},(_,i)=>i);
let seed=877;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
let fixtures=0,hulls=0,arms=0,ratioTests=0,highArms=0;
function test(adj,L,aCount){
 const n=adj.length,k=L.length,full=(1<<n)-1;
 const menu=(xFeet,yFeet,allowed)=>{
  let min=Infinity,max=-Infinity,hull=0;
  for(const v of xFeet)if(allowed>>v&1){
   function dfs(u,m,len){
    if(yFeet.includes(u)){min=Math.min(min,len);max=Math.max(max,len);hull|=m}
    for(const w of adj[u])if((allowed>>w&1)&&!(m>>w&1))dfs(w,m|(1<<w),len+1);
   }dfs(v,1<<v,2);
  }return {min,max,hull};
 };
 let F=0,a=0,D=Infinity;
 for(let x=0;x<aCount;x++)for(let y=x+1;y<aCount;y++){const z=menu(L[x],L[y],full);F|=z.hull;a=Math.max(a,z.max)}
 for(let x=0;x<aCount;x++)for(let h=aCount;h<k;h++)D=Math.min(D,menu(L[x],L[h],full).min);
 A(F!==0,"nonempty hull");
 for(let x=0;x<aCount;x++)for(const v of L[x])A(F>>v&1,"old incidence missing hull");
 // All ordinary hull vertices connected.
 const v0=range(n).find(v=>F>>v&1),Q=[v0],seen=new Set(Q);
 for(let i=0;i<Q.length;i++)for(const w of adj[Q[i]])if((F>>w&1)&&!seen.has(w)){seen.add(w);Q.push(w)}
 A(range(n).every(v=>!(F>>v&1)||seen.has(v)),"hull connected");
 if(a+2<D)for(let h=aCount;h<k;h++)A(L[h].every(v=>!(F>>v&1)),"high hubs meet hull");
 const seen2=new Set();
 for(let v=0;v<n;v++)if(!(F>>v&1)&&!seen2.has(v)){
  const B=[v];seen2.add(v);
  for(let i=0;i<B.length;i++)for(const w of adj[B[i]])if(!(F>>w&1)&&!seen2.has(w)){seen2.add(w);B.push(w)}
  const gates=new Set(B.flatMap(u=>adj[u].filter(w=>F>>w&1)));
  A(gates.size===1,"multiple gates");
  const g=[...gates][0],mask=B.reduce((m,u)=>m|(1<<u),0),gFeet=adj[g].filter(w=>mask>>w&1);
  // shortest true old label -> gate through F. Gate is ordinary final site.
  let x0=-1,c=Infinity;
  for(let x=0;x<aCount;x++){
   const z=menu(L[x],[g],F).min-1;
   if(z<c){x0=x;c=z}
  }
  A(2*c<=a,"gate shortest approach");
  const hubs=range(k).slice(aCount).filter(h=>L[h].some(w=>mask>>w&1));
  if(!hubs.length)continue;
  arms++;if(a+2<D)highArms++;
  for(const h of hubs){
   const z=menu(gFeet,L[h],mask),p=menu(L[x0],L[h],full);
   A(p.min<=c+z.min&&p.max>=c+z.max,"true extension");
   A(z.min>=D-c,"large minimum after removing old hull");
   A((z.max+c)*p.min<=p.max*(z.min+c),"ratio monotonic under fixed prefix");
   // if p.max <= R*p.min, then z.max <= R*z.min+(R-1)c
   const Rn=p.max,Rd=p.min;
   A(z.max*Rd<=Rn*z.min+(Rn-Rd)*c,"cross-arm ratio");
   ratioTests++;
  }
  for(let i=0;i<hubs.length;i++)for(let j=i+1;j<hubs.length;j++){
   const z=menu(L[hubs[i]],L[hubs[j]],mask),p=menu(L[hubs[i]],L[hubs[j]],full);
   A(z.min>=p.min&&z.max<=p.max,"hub pair restriction");
  }
 }
 fixtures++;hulls++;
}
for(let t=0;t<1200;t++){
 const n=3+rand(6),k=3+rand(5),aCount=2+rand(k-2),adj=range(n).map(()=>[]);
 const edge=(a,b)=>{if(!adj[a].includes(b)){adj[a].push(b);adj[b].push(a)}};
 for(let i=1;i<n;i++)edge(i,rand(i));for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand(5)===0)edge(i,j);
 const L=range(k).map(()=>{const a=[rand(n)];if(rand(3)===0){const w=rand(n);if(!a.includes(w))a.push(w)}return a});test(adj,L,aCount);
}
// Purpose-built narrow old cores, physically long disjoint hub arms.
for(let t=0;t<120;t++){
 const n=9+rand(4),adj=range(n).map(()=>[]);
 const edge=(a,b)=>{adj[a].push(b);adj[b].push(a)};
 edge(0,1);for(let i=2;i<n;i++)edge(i,i===2?0:i-1);
 test(adj,[[0],[1],[n-1]],2);
}
console.log("connected fixtures "+fixtures+", actual old hulls "+hulls+", hub arms "+arms);
console.log("cross-arm ratio tests "+ratioTests+", arms above old class scale "+highArms);
console.log("PASS: complete old hull, literal one-gate components, ratio transfer and high minimum");
