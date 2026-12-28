// Pass 377 — synthetic logical and physical projection controls.
// No synthetic graph is claimed to be a dyadic-free candidate.
'use strict';
function ck(x,msg){if(!x)throw Error(msg);}
let seed=37764;function rand(n){seed=(1664525*seed+1013904223)>>>0;return(seed>>>8)%n;}
const bit=i=>1n<<BigInt(i);
function pop(v){let n=0;while(v){v&=v-1n;n++;}return n;}
function basis(V){const B=new Map();for(let v of V){while(v){let p=v.toString(2).length-1;if(B.has(p))v^=B.get(p);else{B.set(p,v);break;}}}return B;}
function contains(B,v){while(v){let p=v.toString(2).length-1;if(!B.has(p))return false;v^=B.get(p);}return true;}
function makeGraph(n){return {n,E:[],A:Array.from({length:n},()=>[])};}
function add(G,a,b){ck(a!==b&&!G.A[a].some(([v])=>v===b),'simple');let i=G.E.length;G.E.push([a,b]);G.A[a].push([b,i]);G.A[b].push([a,i]);return i;}
function mask(G){return bit(G.E.length)-1n;}
function cycles(G,M=mask(G)){
 let out=new Set();
 for(let s=0;s<G.n;s++){function go(v,seen,e,len){
  for(const [u,i] of G.A[v])if(M&bit(i)){
    if(u===s&&len>=3)out.add(e|bit(i));
    if(u>s&&!(seen&bit(u)))go(u,seen|bit(u),e|bit(i),len+1);
  }
 }go(s,bit(s),0n,1);}
 return [...out];
}
function comp(G,M,omit=-1){
 const comps=[],seen=new Set(omit<0?[]:[omit]);
 for(let i=0;i<G.n;i++)if(!seen.has(i)){
  const Q=[i];seen.add(i);
  for(let j=0;j<Q.length;j++)for(const [u,k] of G.A[Q[j]])if((M&bit(k))&&!seen.has(u)){seen.add(u);Q.push(u);}
  comps.push(Q);
 }
 return comps;
}
function tree(G,M,protect=0n){
 const par=Array.from({length:G.n},(_,i)=>i);let T=0n;
 function find(i){while(i!==par[i])i=par[i];return i;}
 function take(i){const [a,b]=G.E[i],x=find(a),y=find(b);if(x===y)return false;par[x]=y;T|=bit(i);return true;}
 let close=-1;
 for(let i=0;i<G.E.length;i++)if(protect&bit(i)&&!take(i)){ck(close<0,'unicyclic');close=i;}
 for(let i=0;i<G.E.length;i++)if(M&bit(i)&&!(T&bit(i)))take(i);
 if(close>=0)T|=bit(close);
 ck((T&protect)===protect,'protection');ck(comp(G,T).length===comp(G,M).length,'spanning');
 return T;
}
function bridgeSet(G,M){let b=0n,n=comp(G,M).length;for(let i=0;i<G.E.length;i++)if(M&bit(i)&&comp(G,M^bit(i)).length>n)b|=bit(i);return b;}
function blocks(G,M){
 let st=[],disc=Array(G.n).fill(-1),low=[],timer=0,B=[];
 function dfs(v,parent){
  disc[v]=low[v]=timer++;
  for(const [u,i] of G.A[v])if((M&bit(i))&&i!==parent){
   if(disc[u]<0){st.push(i);dfs(u,i);low[v]=Math.min(low[v],low[u]);
      if(low[u]>=disc[v]){let b=0n,j;do{j=st.pop();b|=bit(j);}while(j!==i);B.push(b);}}
   else if(disc[u]<disc[v]){st.push(i);low[v]=Math.min(low[v],disc[u]);}
  }
 }
 for(let v=0;v<G.n;v++)if(disc[v]<0)dfs(v,-1);
 ck(B.reduce((a,b)=>a|b,0n)===M,'blocks cover');return B;
}
function verts(G,M){const vs=new Set();for(let i=0;i<G.E.length;i++)if(M&bit(i))for(const v of G.E[i])vs.add(v);return [...vs];}
function deg(G,v,M){return G.A[v].filter(([u,i])=>M&bit(i)).length;}
function wheel(n){const G=makeGraph(n);for(let i=1;i<n;i++){add(G,0,i);add(G,i,i===n-1?1:i+1);}
 for(let a=1;a<n;a++)for(let b=a+1;b<n;b++)if(!G.A[a].some(([v])=>v===b)&&rand(100)<18)add(G,a,b);
 return G;}
function main(){
 let graphs=0,cases=0,protectTests=0,bridgeTests=0,blockTests=0,degreeTests=0,highBoundTests=0,deleted=0,maxBridges=0,crossingTests=0;
 for(let a=0;a<350;a++){
   const G=wheel(5+rand(5)),all=mask(G);graphs++;
   let e=rand(G.E.length),C=0n;
   for(let i=0;i<G.E.length;i++)if(i!==e&&rand(100)<13)C|=bit(i);
   const t=pop(C),O=all^bit(e),M=O^C,cyc=cycles(G,M);
   for(let j=0;j<5;j++){
     cases++;const family=cyc.filter(()=>rand(100)<j*9),V=basis(family),r=V.size;
     let D=cyc.find(c=>!contains(V,c));
     if(D!==undefined){
       const T=tree(G,M,D),P=basis([...V.values()].map(v=>v&(M^T)));
       ck(P.size===r,'protected circuit quotient injective');let del=0n;for(const i of P.keys())del|=bit(i);
       ck(!(del&D),'protected circuit retained');for(const v of family)ck(v&del,'witness hit');protectTests++;
     }
     // Global spanning forest pivots.
     const T=tree(G,M),P=basis([...V.values()].map(v=>v&(M^T)));ck(P.size===r,'forest projection');
     let del=0n;for(const i of P.keys())del|=bit(i);const H=M^del;
     for(const v of family)ck(v&del,'all hit');deleted+=r;
     ck(comp(G,H).length===comp(G,M).length,'connectivity preserved');
     // H is not necessarily connected. Add original missing edges linking components only.
     let aug=H;
     for(let i=0;i<G.E.length;i++)if(!(aug&bit(i))&&comp(G,aug|bit(i)).length<comp(G,aug).length)aug|=bit(i);
     ck(comp(G,aug).length===1,'augmentation connected');const rem=all^aug,h=pop(rem),BH=bridgeSet(G,H),BA=bridgeSet(G,aug),b=pop(BA);
     ck(!(BH&~BA),'old bridges remain bridges');
     const bound=Math.max(0,Math.min(4*h-3,2**h-h-1));
     ck(b<=bound,'bridge count bound');bridgeTests++;maxBridges=Math.max(maxBridges,b);
     const seen=new Set();
     for(let i=0;i<G.E.length;i++)if(BA&bit(i)){
       const sides=comp(G,aug^bit(i));ck(sides.length===2,'bridge shore');
       const left=new Set(sides[0]);let cross=0n;
       for(let k=0;k<G.E.length;k++)if(rem&bit(k)){
         const [u,v]=G.E[k];if(left.has(u)!==left.has(v))cross|=bit(k);
       }
       ck(pop(cross)>=2,'three-edge-connectivity');ck(!seen.has(cross),'distinct crossing subsets');seen.add(cross);crossingTests++;
     }
     // All edges in a cyclic block supported by V plus carrier and bridge edges
     // model the maximal topology allowed for the high-width family.
     let high=C,totalRank=0;
     for(const B of blocks(G,M)){
       if(pop(B)===1){high|=B;continue;}
       const bv=verts(G,B),rb=pop(B)-bv.length+1;
       if(cyc.filter(c=>(c&~B)===0n).every(c=>contains(V,c))){
         high|=B;totalRank+=rb;blockTests++;
         ck(bv.length<=2*(rb+t),'supported block order');
         for(const v of bv)ck(deg(G,v,B)<=rb+1,'local degree rank');
       }
     }
     ck(totalRank<=r,'sum supported ranks');
     for(let v=0;v<G.n;v++){ck(deg(G,v,high)<=r+2*t+2,'high-width degree cap');degreeTests++;}
     ck(((high&~(C|del))&~BH)===0n,'surviving high edges are bridges');
     ck(pop(high)<=t+r+bound,'high edge count');highBoundTests++;
   }
 }
 return {graphs,cases,protectTests,bridgeTests,blockTests,degreeTests,highBoundTests,deleted,maxBridges,crossingTests};
}
function physical(){
 let graphs=0,cyclesTested=0,carrierCycles=0,crossCycles=0,rankTests=0;
 for(let i=0;i<160;i++){
   const O=wheel(5),op=mask(O)^bit(rand(O.E.length));
   // Short private chains with optional independent alternate path; topology-only.
   const P=makeGraph(O.n),owners=[],anchors=[];
   function node(){P.A.push([]);return P.n++;}
   function pe(a,b,k){const j=add(P,a,b);owners[j]=k;return j;}
   for(let k=0;k<O.E.length;k++)if(op&bit(k)){
     const [a,b]=O.E[k];anchors[k]=a;
     const mode=rand(3);
     if(mode===0)pe(a,b,k);
     else {let u=node();pe(a,u,k);pe(u,b,k);if(mode===2)pe(a,b,k);}
   }
   const Cs=cycles(P),picked=Cs.filter(c=>rand(100)<55),V=basis(picked),carrier=new Set();let projected=[];
   for(const C of picked){
     cyclesTested++;let logical=0n,own=new Set();
     for(let j=0;j<P.E.length;j++)if(C&bit(j)){
       const k=owners[j],[a,b]=P.E[j];own.add(k);
       if(a===anchors[k]||b===anchors[k])logical^=bit(k);
     }
     if(!logical){ck(own.size===1,'zero logical projection internal');carrier.add([...own][0]);carrierCycles++;}
     else{crossCycles++;const vs=verts(O,logical);ck(vs.length===pop(logical)&&vs.every(v=>deg(O,v,logical)===2),'logical simple cycle degrees');ck(own.size===pop(logical),'crossing slot use');projected.push(logical);}
   }
   let hit=0n;for(const k of carrier)hit|=bit(k);
   const r=basis(projected.filter(v=>!(v&hit))).size;ck(carrier.size+r<=V.size,'carrier count plus projected rank');rankTests++;graphs++;
 }
 return {graphs,cyclesTested,carrierCycles,crossCycles,rankTests};
}
function budget(){let rows=0;for(let U=3;U<=200;U++)for(let mu=0;mu<=98;mu++){if(3+2*mu>U)continue;rows++;
  const h=mu+1;ck(mu+Math.max(0,4*h-3)<=5*mu+1,'linear budget');if(mu===0)ck(2**h-h-1===0,'zero near support');}
 return rows;}
const result={topology:main(),projection:physical(),budgetRows:budget()};
console.log(JSON.stringify(result,null,2));
