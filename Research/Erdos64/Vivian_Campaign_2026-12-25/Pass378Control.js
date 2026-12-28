// Pass 378: finite controls for bounded-radius near-cycle rank and signed connectors.
// Synthetic graphs are not claimed dyadic-free.
'use strict';
function ck(x,s){if(!x)throw Error(s);}
const bit=i=>1n<<BigInt(i);
function pop(v){let n=0;while(v){v&=v-1n;n++;}return n;}
function basis(V){const B=new Map();for(let v of V){while(v){let p=v.toString(2).length-1;if(B.has(p))v^=B.get(p);else{B.set(p,v);break;}}}return B;}
let seed=37864;function rnd(n){seed=(1664525*seed+1013904223)>>>0;return(seed>>>8)%n;}
function graph(n){return{n,E:[],A:Array.from({length:n},()=>[])};}
function add(G,a,b){let j=G.E.length;G.E.push([a,b]);G.A[a].push([b,j]);if(a!==b)G.A[b].push([a,j]);return j;}
function cubic(n){
 const G=graph(n);for(let i=0;i<n;i++)add(G,i,(i+1)%n);
 let L=Array.from({length:n},(_,i)=>i);
 while(L.length){let a=L.splice(rnd(L.length),1)[0],can=L.filter(b=>!G.A[a].some(([u])=>u===b));
  if(!can.length)return null;let b=can[rnd(can.length)];L.splice(L.indexOf(b),1);add(G,a,b);}
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)
  if(G.A[i].filter(([v])=>G.A[j].some(([u])=>u===v)).length>=2)return null;
 return G;
}
// Enumerate simple cycles including loops and two-edge multigraph circuits, up to cap.
function cycles(G,cap,allowed=null){
 const out=new Set();
 for(let s=0;s<G.n;s++)if(!allowed||allowed.has(s)){
  for(const [u,i] of G.A[s])if(u===s&&cap>=1)out.add(bit(i));
  function dfs(v,seen,E,len){
   for(const [u,i] of G.A[v]){
    if(E&bit(i)||allowed&&!allowed.has(u))continue;
    if(u===s&&len>=1&&len+1<=cap)out.add(E|bit(i));
    if(u>s&&!(seen&bit(u))&&len+1<cap)dfs(u,seen|bit(u),E|bit(i),len+1);
   }
  }dfs(s,bit(s),0n,0);
 }
 return [...out];
}
function peel(G,rem){
 const alive=new Set(Array.from({length:G.n},(_,i)=>i));
 while(alive.size){
  let choice=-1;
  for(const v of alive){let d=0;for(const [u,i] of G.A[v])if(!(rem&bit(i))&&alive.has(u))d+=u===v?2:1;
   if(d<=2){choice=v;break;}}
  ck(choice>=0,'two degeneracy after short-cycle deletion');alive.delete(choice);
 }
}
function shortProjection(P){
 const L=2*Math.ceil(Math.log2(P.n+1))+1;
 const Cs=cycles(P,L);const B=basis(Cs);let rem=0n;for(const i of B.keys())rem|=bit(i);
 for(const c of Cs)ck(c&rem,'hit short cycles');
 peel(P,rem);
 ck(P.E.length<=2*P.n+B.size,'edge count');
 return {Cs,rank:B.size,L};
}
function branchControls(){
 let graphs=0,attempts=0,regions=0,branches=0,rich=0,boundary=0,poor=0,chosen=0,loops=0,projectionCycles=0,projectionRanks=0,rankRows=0,avoidanceRows=0;
 for(let attempt=0;attempt<20000&&graphs<350;attempt++){
  attempts++;const G=cubic(10+2*(attempt%8));if(!G)continue;graphs++;
  for(let test=0;test<5;test++){
   regions++;const h=1+rnd(Math.min(5,G.n-1)),rho=1+rnd(4),labs=[];
   while(labs.length<h){let x=rnd(G.n);if(!labs.includes(x))labs.push(x);}
   const H=new Set(labs),dist=Array(G.n).fill(Infinity),par=Array(G.n).fill(-1),pe=Array(G.n).fill(-1),lab=Array(G.n),br=Array(G.n).fill(-1),queue=[...labs];
   for(const v of labs){dist[v]=0;lab[v]=labs.indexOf(v);}
   for(let j=0;j<queue.length;j++){
    let v=queue[j];for(const [u,e] of G.A[v])if(dist[u]===Infinity){dist[u]=dist[v]+1;par[u]=v;pe[u]=e;lab[u]=lab[v];br[u]=dist[u]===1?u:br[v];queue.push(u);}
   }
   const Q=(3**rho-1)/2,sets=new Map();let far=0;
   for(let v=0;v<G.n;v++)if(dist[v]>0){
    if(dist[v]>rho){far++;continue;}let z=br[v];if(!sets.has(z))sets.set(z,[]);sets.get(z).push(v);}
   branches+=sets.size;
   let richHere=0,boundHere=0,cand=[],richVectors=[];
   const B0=2*rho+1,L0=2*Math.ceil(Math.log2(h+1))+1,J=Math.max(1,Math.floor((Q-1)/2),Math.floor((B0*L0-1)/2));
   const costs=G.E.map(()=>rnd(3)===0?[1,1]:[2+rnd(30),0]).map(([a,b])=>[a,b||2*a+1]);
   function price(bits){let a=0,b=0;for(let i=0;i<G.E.length;i++)if(bits&bit(i)){a+=costs[i][0];b+=costs[i][1];}return[a,b];}
   function checkPrice(bits,cap){
    const [a,b]=price(bits);let D=4;while(D<a)D*=2;
    if(D>b){ck(a>=4,'minimum cycle price');let prev=D/2;ck(prev>=4,'preceding power');
      ck(a-prev>0&&a-prev<=cap,'avoiding interval near offset');avoidanceRows++;}
   }
   function arm(v){let p=0n;while(!H.has(v)){p|=bit(pe[v]);v=par[v];}return p;}
   for(const [z,Ls] of sets){
    ck(Ls.length<=Q,'branch size');const S=new Set(Ls);
    if(Ls.some(v=>G.A[v].some(([u])=>dist[u]>rho))){boundHere++;boundary++;continue;}
    let long=cycles(G,Ls.length,S).find(c=>pop(c)>=4);
    if(long!==undefined){rich++;richHere++;richVectors.push(long);checkPrice(long,J);continue;}
    poor++;
    let out=[];
    for(const v of Ls)for(const [u,e] of G.A[v])if(!S.has(u))out.push([v,u,e]);
    ck(out.length>=3,'poor branch outgoing degree');
    let choices=[];
    for(const [v,u,e] of out){
      if(H.has(u)){if(u!==labs[lab[v]])choices.push({E:arm(v)|bit(e),from:lab[v],to:labs.indexOf(u),B:[z]});}
      else if(br[u]!==z){
        const len=dist[v]+dist[u]+1;
        if(lab[v]===lab[u]&&len===3)continue;
        choices.push({E:arm(v)|bit(e)|arm(u),from:lab[v],to:lab[u],B:[z,br[u]]});
      }
    }
    ck(choices.length>0,'poor branch good exit');cand.push(choices[rnd(choices.length)]);
   }
   ck(boundHere<=3*far,'outside boundary set');
   const fixed=[],used=new Set();
   for(const link of cand)if(link.B.every(z=>!used.has(z))){
     for(const z of link.B)used.add(z);fixed.push(link);
   }
   ck(cand.length<=2*(1+3*Q)*fixed.length,'greedy packing count');
   chosen+=fixed.length;
   const P=graph(h),supports=[];let all=0n;
   for(const f of fixed){
     ck(!(all&f.E),'private supports');all|=f.E;
     ck(pop(f.E)<=B0&&pop(f.E)>=(f.from===f.to?4:2),'connector length');
     if(f.from===f.to)loops++;
     add(P,f.from,f.to);supports.push(f.E);
   }
   const {Cs,rank,L}=shortProjection(P);projectionCycles+=Cs.length;projectionRanks+=rank;rankRows++;
   ck(L===L0,'length cutoff');
   const lifted=Cs.map(c=>{let bits=0n;for(let i=0;i<supports.length;i++)if(c&bit(i))bits|=supports[i];return bits;});
   ck(basis(lifted).size===rank,'private expansion injective');
   for(const bits of lifted){
     const ds=Array(G.n).fill(0);for(let i=0;i<G.E.length;i++)if(bits&bit(i)){const[a,b]=G.E[i];ds[a]++;ds[b]++;}
     ck(ds.every(d=>d===0||d===2),'physical simple cycle profile');
     ck(pop(bits)>=4,'no triangle in projection');checkPrice(bits,J);
   }
   ck(basis(richVectors).size===richHere,'rich branch rank');

  }
 }
 return{graphs,attempts,regions,branches,rich,boundary,poor,chosen,loops,projectionCycles,projectionRanks,rankRows,avoidanceRows};
}
function highArithmetic(){
 let rows=0,same=0,mixed=0;
 function interval(p,s,z){return[p+s,2*(p+s)-z];}
 for(let B=3;B<=30;B++)for(let p=4;p<=1024;p*=2)for(let q=p;q<=1024;q*=2){
   for(let s=1;2*s<B;s++)for(let t=1;2*t<B;t++){
    const [a,b]=interval(p,s,B),[c,d]=interval(q,t,B);
    if(a<2*B||c<2*B||b<a||d<c)continue;
    ck(b<2*p&&d<2*q,'miss power bands');rows++;
    if(p===q){same++;ck(a+c-2*p>=2&&a+c-2*p<=B-1,'parallel near offset');}
    else{mixed++;ck(a+c<=2*q&&b+d>=2*q,'different preceding powers exact');}
   }
 }
 return{rows,same,mixed};
}
function phaseRows(){
 let rows=0,avoiding=0;
 for(let B=1;B<=18;B++)for(let q=2;q<=20;q++)for(let L=2*q;L<=2*q+250;L++){
   let s=Math.min(B*q,L)-rnd(Math.min(B*q,L)+1),U=2*L-s;rows++;
   let D=4;while(D<L)D*=2;
   if(D<=U)continue;
   avoiding++;let p=D/2,j=L-p;
   ck(p>=4&&j>=1&&j<=Math.floor((B*q-1)/2),'short connector offset');
 }
 return{rows,avoiding};
}
function multigraphControls(){
 let graphs=0,cyclesCount=0,rankCount=0;
 for(let i=0;i<180;i++){
   let h=1+rnd(11),P=graph(h),m=rnd(2*h+1);
   for(let j=0;j<m;j++)add(P,rnd(h),rnd(h));
   const {Cs,rank}=shortProjection(P);graphs++;cyclesCount+=Cs.length;rankCount+=rank;
 }
 return{graphs,cyclesCount,rankCount};
}
const result={branches:branchControls(),signed:highArithmetic(),phase:phaseRows(),multigraph:multigraphControls()};
console.log(JSON.stringify(result,null,2));
