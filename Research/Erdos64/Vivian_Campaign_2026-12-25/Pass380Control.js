// Pass 380: independent arithmetic, numerical countermodel and physical-route localization checks.
'use strict';
function ck(x,msg){if(!x)throw Error(msg);}
let seed=38064;function rnd(n){seed=(1664525*seed+1013904223)>>>0;return(seed>>>8)%n;}
const bit=i=>1n<<BigInt(i);
function pop(v){let n=0;while(v){v&=v-1n;n++;}return n;}
function basis(vs){const B=new Map();for(let v of vs){while(v){let p=v.toString(2).length-1;if(B.has(p))v^=B.get(p);else{B.set(p,v);break;}}}return B;}
function menu(k,R,P0){
 // Independent sum of one active interval [a,2a+1] and k-1 bare units; add
 // valid R-bounded numerical tail. Here all arithmetic is on the resulting path menu.
 const l=k-1+1+rnd(k),a=l-(k-1),u=2*a+1+k-1;
 let S=[];for(let q=l;q<=u;q++)S.push(q);
 let p=u;
 while(p<P0){p+=1+rnd(Math.max(1,Math.floor(R*p)));S.push(p);}
 for(let j=0;j<rnd(4);j++){p+=1+rnd(Math.max(1,Math.floor(R*p)));S.push(p);}
 ck(l<2*k&&p>=P0&&u-l>=1,'data');
 for(let j=1;j<S.length;j++)ck(S[j]-S[j-1]<=R*S[j-1],'gap bound');
 return {l,u,S};
}
function absorption(){
 let loops=0,full=0,prefix=0,smallestGain=Infinity;
 for(let test=0;test<4500;test++){
  const k=2+rnd(25),R=1+rnd(5),P0=6*k+4,J0=2*Math.ceil(R*P0)+2,j=J0+rnd(140),
      reserve=Math.floor(j/2),menus=Array.from({length:j},()=>menu(k,R,P0));
  let lo=0,hi=0;
  for(let i=0;i<reserve;i++){lo+=menus[i].l;hi+=menus[i].u;}
  for(let i=reserve;i<j;i++){
    const A=menus[i].S,w=hi-lo,d=A[0];let end=A.at(-1),stopped=false;
    ck(w>=R*P0,'reserve width');
    for(let z=1;z<A.length;z++)if(A[z]-A[z-1]>w+1){end=A[z-1];stopped=true;break;}
    if(stopped){ck(end>w/R,'prefix gap');prefix++;}else full++;
    const gain=end-2*d;ck(gain>=k+1,'paid positive gain');smallestGain=Math.min(smallestGain,gain);
    lo+=d;hi+=end;
  }
  ck(hi-2*lo>=0,'closing interval');
  let D=4;while(D<lo)D*=2;ck(D<=hi,'actual dyadic in aggregate arithmetic interval');loops++;
 }
 return{loops,full,prefix,smallestGain};
}
function power(x){return x>=4n&&(x&(x-1n))===0n;}
function counterModel(){
 const k=14n,shift=k-1n,R=5n,menus=[];let pairs=0,sums=0,rawGaps=0;
 for(let i=1;i<=48;i++){
   let raw=[];for(let a=4n;a<=9n;a++)raw.push(a);
   for(let j=6;j<=i+5;j++)raw.push((1n<<BigInt(j))-12n);
   raw.push((1n<<BigInt(i+5))-13n);
   raw.sort((a,b)=>a<b?-1:a>b?1:0);
   for(let j=1;j<raw.length;j++){ck(raw[j]-raw[j-1]<=R*raw[j-1],'raw gap');rawGaps++;}
   let p=raw.at(-1),d=raw[0];ck(2n*(p-2n*d)>=p-3n,'raw margin');
   const S=raw.map(v=>v+shift);
   ck(S.filter(power).length===1,'unique chosen power');menus.push(S);
 }
 for(let i=0;i<menus.length;i++)for(let j=i+1;j<menus.length;j++){
   pairs++;for(let x of menus[i])for(let y of menus[j]){ck(!power(x+y),'pair avoids all dyadics');sums++;}
 }
 // The numerical near-cycle witnesses would all have physical lower price 34.
 ck(menus.every(S=>S[0]===17n)&&!power(34n)&&34n-32n===2n,'offset two');
 return{connectors:menus.length,pairs,sums,rawGaps,independentReferencePairs:menus.length-1};
}
function graph(n){return{n,E:[],A:Array.from({length:n},()=>[])};}
function add(G,a,b){let i=G.E.length;G.E.push([a,b]);G.A[a].push([b,i]);G.A[b].push([a,i]);return i;}
function bfs(G,start,Y,omitEdge=-1){
 let Q=[start],prev=Array(G.n).fill(-1),pe=Array(G.n).fill(-1);prev[start]=start;
 for(let j=0;j<Q.length;j++){
  const v=Q[j];if(Y.has(v)){let vs=[v],es=[];while(prev[vs.at(-1)]!==vs.at(-1)){es.push(pe[vs.at(-1)]);vs.push(prev[vs.at(-1)]);}
   return{vs:vs.reverse(),es:es.reverse()};}
  for(const [u,e] of G.A[v])if(e!==omitEdge&&prev[u]<0){prev[u]=v;pe[u]=e;Q.push(u);}
 }return null;
}
function local(){
 let graphs=0,instances=0,exp=0,cycles=0,paths=0,pivots=0,packed=0,coverage=0;
 for(let i=0;i<750;i++){
  let n=6+rnd(17),G=graph(n);
  for(let v=0;v<n;v++)add(G,v,(v+1)%n);
  for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(!G.A[a].some(([u])=>u===b)&&rnd(100)<13)add(G,a,b);
  graphs++;let Y=new Set();while(Y.size<1+rnd(Math.min(5,n-1)))Y.add(rnd(n));if(!Y.size)Y.add(0);
  let r=1;for(let v=0;v<n;v++)r=Math.max(r,bfs(G,v,Y).es.length);
  let k=4*r+3,C=[],P=[],targets=new Set();
  for(let z=0;z<G.E.length;z++){
   let [a,b]=G.E[z];if(Y.has(a)&&Y.has(b)||rnd(100)>=55)continue;
   exp++;for(const v of [a,b])if(!Y.has(v))targets.add(v);
   let A=bfs(G,a,Y,z),B=bfs(G,b,Y,z);ck(A&&B,'detour exists');
   ck(A.es.length<=2*r+1&&B.es.length<=2*r+1,'short detour bound');
   let common=A.vs.find(v=>B.vs.includes(v));
   if(common!==undefined){
    let x=A.vs.indexOf(common),y=B.vs.indexOf(common),vs=A.vs.slice(0,x+1).concat(B.vs.slice(0,y).reverse());
    let es=[z,...A.es.slice(0,x),...B.es.slice(0,y)],mask=es.reduce((t,j)=>t|bit(j),0n);
    ck(vs.length===es.length&&new Set(vs).size===vs.length,'simple cycle');
    ck(vs.filter(v=>Y.has(v)).length<=1&&es.length<=k,'cycle witness');
    C.push({vs,mask});cycles++;
   }else{
    let vs=[...A.vs].reverse().concat(B.vs),es=[...A.es].reverse().concat([z],B.es);
    ck(new Set(vs).size===vs.length&&es.length<=k&&Y.has(vs[0])&&Y.has(vs.at(-1)),'private path witness');
    ck(vs.slice(1,-1).every(v=>!Y.has(v)),'no internal hubs');
    P.push({vs,inside:vs.slice(1,-1)});paths++;
   }
  }
  let cb=basis(C.map(c=>c.mask)),S=new Set();
  for(let j of cb.keys()){for(const v of G.E[j])if(!Y.has(v))S.add(v);pivots++;}
  for(const c of C)ck(c.vs.some(v=>S.has(v)),'cycle pivot hits low site');
  let T=new Set();for(const p of P)if(p.inside.every(v=>!T.has(v))){for(const v of p.inside)T.add(v);packed++;}
  for(const v of T)S.add(v);
  for(const p of P)ck(p.inside.some(v=>S.has(v)),'maximal path packing hits');
  let near=new Set(S),Q=[...S],depth=new Map(Q.map(v=>[v,0]));
  for(let j=0;j<Q.length;j++)if(depth.get(Q[j])<k)for(const[u]of G.A[Q[j]])if(!Y.has(u)&&!near.has(u)){near.add(u);Q.push(u);depth.set(u,depth.get(Q[j])+1);}
  for(const v of targets){ck(near.has(v),'endpoint in fixed low radius');coverage++;}instances++;
 }
 return{graphs,instances,expensiveWitnesses:exp,cycles,paths,pivotCoordinates:pivots,packedPaths:packed,coveredEndpoints:coverage};
}
const result={absorption:absorption(),numericalCountermodel:counterModel(),routeLocalization:local()};
console.log(JSON.stringify(result,null,2));
