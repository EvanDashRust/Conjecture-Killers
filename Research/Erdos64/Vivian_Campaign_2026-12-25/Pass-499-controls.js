// Pass 499: repair/fold cycle lifts, short geodesic obstruction and chord support bookkeeping.
const assert=(b,m)=>{if(!b)throw Error(m)};
let seed=499;function rnd(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n}
let graphs=0,cycles=0,counts={av:0,old:0,terminal:0,bv:0},br1=0,skip=0,walks=0;
function pow(n){return n>=4&&(n&(n-1))===0}
for(let sample=0;sample<3500;sample++){
 const N=6+rnd(6),a=0,b=1,v=2,adj=Array.from({length:N},()=>new Set());
 const edge=(x,y)=>{if(x!==y){adj[x].add(y);adj[y].add(x)}};
 for(let x=3;x<N;x++)for(let y=x+1;y<N;y++)if(rnd(3)===0)edge(x,y);
 let nbs=[];while(nbs.length<2){let x=3+rnd(N-3);if(!nbs.includes(x))nbs.push(x)}
 const bd=sample%5===0?1:2;for(let j=0;j<bd;j++)edge(b,nbs[j]);
 for(let j=0;j<1+rnd(2);j++)edge(a,3+rnd(N-3));
 for(let j=0;j<2+rnd(3);j++)edge(v,3+rnd(N-3));
 if([...adj[a]].some(x=>adj[v].has(x))){skip++;continue;}
 let c=null,d=null;
 if(bd===2){
   if(nbs.some(x=>adj[v].has(x))){skip++;continue;}
   d=nbs.find(x=>!adj[a].has(x));if(d===undefined){skip++;continue;}
   c=nbs.find(x=>x!==d);
 }
 // Construct the folded graph, recording whether merger incidences came from a or v or the repair.
 const f=Array.from({length:N},()=>new Map()),z=0;
 for(let x=0;x<N;x++)for(let y of adj[x])if(x<y&&x!==b&&y!==b){
  let X=x===v?z:x,Y=y===v?z:y;
  assert(X!==Y&&!f[X].has(Y),"fold duplicate");
  let origin=X===z?(x===v?v:a):Y===z?(y===v?v:a):null;
  f[X].set(Y,origin);f[Y].set(X,origin);
 }
 if(d!==null){assert(!f[z].has(d),"repair duplicate");f[z].set(d,"new");f[d].set(z,"new")}
 let seen=new Set([z]),path=[z];
 function checkPhysical(P,cycle=false){assert(new Set(P).size===P.length,"lift repeated");for(let i=1;i<P.length;i++)assert(adj[P[i-1]].has(P[i]),"nonphysical edge");if(cycle)assert(adj[P.at(-1)].has(P[0]),"nonphysical closure");}
 function dfs(x){
  walks++;
  for(let y of f[x].keys()){
   if(y===z){
    if(!pow(path.length)||path.length<4||path[1]>path.at(-1))continue;
    cycles++;
    const l=f[z].get(path[1]),r=f[z].get(path.at(-1)),mid=path.slice(1);
    if(l==="new"||r==="new"){
     assert(d!==null&&l!==r,"bad repair use");
     let P=l==="new"?[r,...mid.slice().reverse(),b]:[l,...mid,b];
     checkPhysical(P);assert(P.length-1===path.length,"repair length changed");
     assert(!P.slice(1,-1).includes(a)&&!P.slice(1,-1).includes(v),"repair hits forbidden pole");
     counts[P[0]===a?"terminal":"bv"]++;
    }else if(l===r){checkPhysical([l,...mid],true);counts.old++;}
    else{let P=[l,...mid,r];checkPhysical(P);assert(P.length-1===path.length&&!P.includes(b),"ordinary lift");counts.av++;}
   }else if(!seen.has(y)){
    seen.add(y);path.push(y);dfs(y);path.pop();seen.delete(y);
   }
  }
 }
 dfs(z);graphs++;if(bd===1)br1++;
}
// Geodesic length-four with both boundary choices: all four incidences -> matching.
let relation=0;
for(let mask=0;mask<16;mask++){
 let get=(i,j)=>(mask>>(2*i+j))&1;
 if(![0,1].every(i=>get(i,0)||get(i,1))||![0,1].every(j=>get(0,j)||get(1,j)))continue;
 assert(get(0,0)&&get(1,1)||get(0,1)&&get(1,0),"geodesic matching");relation++;
}
// Physical chord supports over a real path: distinct selected bases, unused opposite poles never hit.
let chordFixtures=0,chordArms=0;
for(let q=0;q<1500;q++){
 let n=8+rnd(55),used=new Set(),interiors=new Set(),ar=[];
 for(let r=0;r<n;r++){
  let x=1+rnd(n-2),y=1+rnd(n-2);if(x===y||used.has(x)||used.has(y))continue;
  used.add(x);used.add(y);let from=rnd(2)?x:y,other=from===x?y:x;
  let k=1+rnd(5),privateSites=Array.from({length:k},(_,j)=>"s"+r+":"+j);
  let arm=[from,...privateSites,"v"];
  assert(!arm.includes(other),"opposite pole");
  for(let i=1;i+1<arm.length;i++){assert(!interiors.has(arm[i]),"shared chord interior");interiors.add(arm[i])}
  ar.push(arm);
 }
 for(let i=0;i<ar.length;i++)for(let j=i+1;j<ar.length;j++){
  let A=ar[i],B=ar[j];assert(A.slice(0,-1).every(x=>!B.slice(0,-1).includes(x)),"chord arm collision");
  const lo=Math.min(A[0],B[0]),hi=Math.max(A[0],B[0]);assert(hi>lo,"same base");
 }
 chordFixtures++;chordArms+=ar.length;
}
console.log("Repair/fold geometry fixtures "+graphs+" (leaf deletions "+br1+"); early/invalid skipped "+skip+"; rooted walks "+walks+"; dyadic cycle lifts "+cycles);
console.log("Lift outcomes: "+JSON.stringify(counts));
console.log("Length-four full-boundary geodesic relations "+relation);
console.log("Private chord matching fixtures "+chordFixtures+"; arms "+chordArms);
console.log("All controls passed. Synthetic geometry, not dyadic-free witnesses or inherited theorem replay.");
