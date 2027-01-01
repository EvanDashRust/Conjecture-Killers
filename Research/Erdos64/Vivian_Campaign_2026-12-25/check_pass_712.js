// Pass 707: synthetic cut/forest geometry, not dyadic-cycle avoidance.
let seed=707;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function ck(p,s){if(!p)throw Error(s);}
function adj(n,es){let g=Array.from({length:n},()=>[]);es.forEach(([u,v],i)=>{g[u].push([v,i]);g[v].push([u,i]);});return g;}
function reach(g,s,allowV=()=>true,allowE=()=>true){let d=Array(g.length).fill(-1),p=Array(g.length).fill(-1),q=[];if(!allowV(s))return {d,p};d[s]=0;q.push(s);for(let j=0;j<q.length;j++)for(let [v,i]of g[q[j]])if(d[v]<0&&allowV(v)&&allowE(i)){d[v]=d[q[j]]+1;p[v]=q[j];q.push(v);}return {d,p};}
function components(g,allowE=()=>true){let lab=Array(g.length).fill(-1),cs=[];for(let i=0;i<g.length;i++)if(lab[i]<0){let d=reach(g,i,()=>true,allowE).d,c=[];for(let j=0;j<d.length;j++)if(d[j]>=0){lab[j]=cs.length;c.push(j);}cs.push(c);}return {lab,cs};}
function setup(g,es,deleted){
 let {lab,cs}=components(g,i=>!deleted.has(i)),terms=cs.map(()=>new Set()),qes=[],ce=[];
 for(let i of deleted){let [u,v]=es[i];terms[lab[u]].add(u);terms[lab[v]].add(v);qes.push([lab[u],lab[v]]);ce.push([u,v]);}
 let forest=[],byComp=cs.map(()=>[]);
 for(let j=0;j<cs.length;j++){
  let ts=[...terms[j]];if(ts.length<2)continue;
  let {p}=reach(g,ts[0],()=>true,i=>!deleted.has(i)),used=new Set();
  for(let u of ts)while(p[u]>=0){if(used.has(u))break;used.add(u);u=p[u];}
  for(let u of used){byComp[j].push(forest.length);forest.push([u,p[u]]);}
 }
 let Q=adj(cs.length,qes),T=adj(g.length,forest),C=adj(g.length,[...forest,...ce]);
 return {lab,cs,terms,Q,T,C,forest,byComp};
}

let pathPacking=0,tailChecks=0,fixtures=0,eligibleChecks=0,packingChecks=0,coverChecks=0,cutAvgChecks=0,lowNeighborChecks=0,arith=0,scaleChecks=0;
for(let tr=0;tr<140;tr++){
 let L=50+rng(180),n=2*L,es=[];
 for(let i=0;i<L;i++){es.push([i,(i+1)%L],[L+i,L+(i+1)%L]);if(rng(3)!==0)es.push([i,L+i]);}
 let G=adj(n,es),ds=Array.from({length:n},(_,u)=>reach(G,u).d);
 let r=4+rng(12),V=r+1+rng(20*r);
 let bad=[];for(let u=0;u<n;u++)if(G[u].length<=3&&Math.max(...ds[u])>=r+1&&ds[u].filter(x=>x<=4*r).length<=V)bad.push(u);
 let selected=[];for(let u of bad)if(selected.every(v=>ds[u][v]>=2*r+3))selected.push(u);
 for(let u of bad){ck(selected.some(v=>ds[u][v]<=2*r+2),'maximal bad-center packing covers');coverChecks++;}
 let ballCover=new Set();for(let u of selected)for(let j=0;j<n;j++)if(ds[u][j]<=4*r)ballCover.add(j);
 ck(bad.every(u=>ballCover.has(u))&&ballCover.size<=selected.length*V,'enlarged-ball count by packing');packingChecks++;
 let pathSites=new Set();for(let u of selected){let rr=reach(G,u),end=rr.d.findIndex(x=>x===r);ck(end>=0,'completed geodesic');for(let x=end;x>=0;x=rr.p[x]){ck(!pathSites.has(x),'actual separated long geodesics disjoint');pathSites.add(x);}pathPacking++;}
 let union=new Set();for(let u of selected){
  ck(Math.max(...ds[u])>=r+1&&ds[u].filter(x=>x<=r).length<=V,'eligible real ball');eligibleChecks++;
  let b0=Math.ceil(r/2),vals=[];for(let b=b0;b<r;b++)vals.push([b,es.filter(([x,y])=>Math.min(ds[u][x],ds[u][y])===b&&Math.max(ds[u][x],ds[u][y])===b+1).length]);
  if(!vals.length)continue;
  ck(vals.reduce((acc,v)=>acc+v[1],0)<=6*V,'edge-min cut sum through candidate layers');
  vals.sort((x,y)=>x[1]-y[1]);let [b,h]=vals[0];ck(h<=6*V/(r-b0),'actual low-cut choice');cutAvgChecks++;
  for(let j=0;j<n;j++)if(ds[u][j]<=b){ck(!union.has(j),'adaptive chosen balls disjoint');union.add(j);}
 }
 // Degree<=3 packing fixtures; separate high-to-low map example below.
 fixtures++;
}
// A graph with high vertices but every edge touches a degree<=3 vertex:
// subdivide every edge of a clique twice so each high has only degree-2 neighbors.
for(let tr=0;tr<40;tr++){
 let k=5+rng(6),n=k,es=[];for(let u=0;u<k;u++)for(let v=u+1;v<k;v++){let a=n++,b=n++;es.push([u,a],[a,b],[b,v]);}
 let G=adj(n,es),ds=Array.from({length:n},(_,u)=>reach(G,u).d),map=Array(n).fill(0),r=2;
 for(let u=0;u<n;u++){let v=G[u].length<=3?u:G[u].find(([v])=>G[v].length<=3)[0];map[v]++;ck(ds[v].every((d,j)=>d>4*r||ds[u][j]<=4*r+1),'neighbor ball containment');ck(Math.max(...ds[v])>=Math.max(...ds[u])-1,'eccentricity transfer');}
 ck(map.every(k=>k<=4),'actual map multiplicity');lowNeighborChecks++;
}
const delta=1/4;
for(let j=0;j<5000;j++){
 let r=100+rng(100000),q=1+rng(100),V=r+1+rng(r),S=q*r,H=q*V/r;
 ck(H*Math.log(2+S/H)<=q*V/r*Math.log(2+r)+1e-8,'packing denominator log');
 ck(S*S/(H*Math.log(2+S/H))>=q*r*r*r/(V*Math.log(2+r))-1e-5,'packing inversion');
 let t=9+rng(1000000),d=2**Math.floor(Math.log2((t-1)/4));
 ck(d>=1&&4*d+1<=t&&d>(t-1)/8-1e-9,'dyadic radius transfer');scaleChecks++;arith++;
}
for(let j0=4;j0<=100;j0++){let sum=0;for(let j=j0;j<10000;j++)sum+=1/(j*j);ck(sum<=1/(j0-1),'dyadic log-square series bound');let z=Math.pow(2,-.5),s=0;for(let j=j0;j<1000;j++)s+=(j+1)*Math.pow(z,j);let ub=Math.pow(z,j0)*( (j0+1)/(1-z)+z/((1-z)*(1-z)));ck(s<=ub+1e-9,'thin-center geometric tail bound');tailChecks++;}
console.log(JSON.stringify({pathPacking,tailChecks,fixtures,eligibleChecks,packingChecks,coverChecks,cutAvgChecks,lowNeighborChecks,arith,scaleChecks}));
