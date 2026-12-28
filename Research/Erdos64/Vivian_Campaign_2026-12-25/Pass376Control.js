// Pass 376: standalone finite arithmetic and cycle-space deletion controls.
// Graphs below are synthetic; no claim that they meet the main dyadic-free hypotheses.
'use strict';
function ck(ok,msg){if(!ok)throw Error(msg);}
function pop(x){let n=0;while(x){x&=x-1n;n++;}return n;}
function basis(vectors){
 const B=new Map();
 for(let v of vectors){while(v){const p=v.toString(2).length-1;if(B.has(p))v^=B.get(p);else{B.set(p,v);break;}}}
 return B;
}
function contains(B,v){while(v){const p=v.toString(2).length-1;if(!B.has(p))return false;v^=B.get(p);}return true;}
function arithmetic(){
 let rows=0,phase=0,insideOnly=0,bridgeOnly=0,extBound=0;
 for(let k=0;k<=12;k++)for(let A=0;A<=15;A++)for(let e0=0;e0<=k;e0++){
  if(A===0&&e0<2)continue;
  const loJ=A===0?1:0,hiJ=A-1+e0;
  for(let r=0;r<=k-e0;r++)for(let t=0;t<=Math.min(A,r);t++){
   if(A===0&&r!==0||A>0&&r===0&&t!==0)continue;
   for(let J=loJ;J<=hiJ;J++)for(let h=0;h<=2*(r-t);h++){
    rows++;if(A===0)bridgeOnly++;
    const e=3*(A-t)-J;
    ck(e>=2*A+1-3*t-e0,'excess');
    for(let c=0;c<=4*k+2;c++){
      const d0=Math.ceil((c+e+1)/2);
      if(c>=4*k-5){insideOnly++;ck(d0>=h,'inside-only threshold');}
      const cap=2*k-A-1-Math.ceil((c+t+3*e0)/2);
      ck(h-d0<=cap,'sharp phase bound');
      if(A>=1||e0>=2)ck(h-d0<=2*k-2-Math.ceil(c/2),'uniform bound');
      for(let d=d0;d<h;d++){phase++;ck(k>=1,'zero charge closure');ck(h-d>=1&&h-d<=2*k-2,'outside offset');extBound=Math.max(extBound,h-d);}
    }
   }
  }
 }
 return {rows,phase,insideOnly,bridgeOnly,extBound};
}
let rs=1376;function rand(n){rs=(1664525*rs+1013904223)>>>0;return (rs>>>8)%n;}
function graph(n){
 let edges=[],adj=Array.from({length:n},()=>[]);
 function add(a,b){if(adj[a].some(([v])=>v===b))return;const i=edges.length;edges.push([a,b]);adj[a].push([b,i]);adj[b].push([a,i]);}
 for(let v=1;v<n;v++)add(v,rand(v));
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(rand(100)<32)add(a,b);
 return {n,edges,adj};
}
function paths(G,x,y){
 let out=[];
 function go(v,seen,bits){if(v===y){out.push(bits);return;}for(const [u,i] of G.adj[v])if(!(seen&(1<<u)))go(u,seen|(1<<u),bits|(1n<<BigInt(i)));}
 go(x,1<<x,0n);return out;
}
function cycles(G){
 const out=new Set();
 for(let s=0;s<G.n;s++){
  function go(v,seen,bits,len){for(const [u,i] of G.adj[v]){
    if(u===s&&len>=3)out.add(bits|(1n<<BigInt(i)));
    if(u>s&&!(seen&(1<<u)))go(u,seen|(1<<u),bits|(1n<<BigInt(i)),len+1);
  }}go(s,1<<s,0n,1);
 }return [...out];
}
function connected(G,deleted=0n,omit=-1){
 const start=omit===0?1:0,seen=new Set([start]),queue=[start];
 for(let j=0;j<queue.length;j++)for(const [u,i] of G.adj[queue[j]])
   if(u!==omit&&!(deleted&(1n<<BigInt(i)))&&!seen.has(u)){seen.add(u);queue.push(u);}
 return seen.size===G.n-(omit<0?0:1);
}
function charge(G,x,y,deleted=0n,omit=-1){
 let s=0;for(let v=0;v<G.n;v++)if(v!==omit){
  const d=G.adj[v].filter(([u,i])=>u!==omit&&!(deleted&(1n<<BigInt(i)))).length;
  s+=Math.max(0,(v===x||v===y?2:3)-d);
 }return s;
}
function treeExt(G,P){
 const par=Array.from({length:G.n},(_,i)=>i);
 function find(i){while(par[i]!==i){i=par[i];}return i;}
 let T=0n;
 function add(i){const [a,b]=G.edges[i];let ra=find(a),rb=find(b);if(ra===rb)return false;par[ra]=rb;T|=1n<<BigInt(i);return true;}
 for(let i=0;i<G.edges.length;i++)if(P&(1n<<BigInt(i)))ck(add(i),'path acyclic');
 for(let i=0;i<G.edges.length;i++)if(!(T&(1n<<BigInt(i))))add(i);
 ck(pop(T)===G.n-1&&connected(G,((1n<<BigInt(G.edges.length))-1n)^T),'spanning tree');return T;
}
function rankControls(){
 let graphs=0,pathsCount=0,cyclesCount=0,subspaces=0,eligible=0,full=0,pivots=0,chargeChecks=0,costSaving=0,spareDeletion=0;
 for(let g=0;g<1000;g++){
  const G=graph(4+rand(6)),x=rand(G.n);let y=rand(G.n-1);if(y>=x)y++;
  const Ps=paths(G,x,y),Cs=cycles(G),m=G.edges.length,marker=1n<<BigInt(m),mask=marker-1n;graphs++;
  pathsCount+=Ps.length;cyclesCount+=Cs.length;
  let union=0n;for(const P of Ps)union|=P;
  let vertices=new Set();for(let i=0;i<m;i++)if(union&(1n<<BigInt(i)))for(const v of G.edges[i])vertices.add(v);
  const chainRank=pop(union)-vertices.size+1;
  ck(basis(Ps.map(P=>P|marker)).size===chainRank+1,'path-affine rank equals chain rank');
  for(let z=0;z<G.n;z++)if(z!==x&&z!==y&&G.adj[z].length===2&&connected(G,0n,z)){
    const old=charge(G,x,y),now=charge(G,x,y,0n,z);ck(now<=old+1,'spare deletion charge');spareDeletion++;
  }
  for(let trial=0;trial<12;trial++){
    const family=[];
    for(const v of Cs)if(rand(100)<(trial%4)*8)family.push(v);
    for(const p of Ps)if(rand(100)<(trial%3)*5)family.push(p|marker);
    const B=basis(family),r=B.size;subspaces++;
    const P=Ps.find(p=>!contains(B,p|marker));
    if(P===undefined){ck(r>=chainRank+1,'full marker affine family');full++;continue;}
    eligible++;
    const tree=treeExt(G,P),chords=mask^tree,proj=[...B.values()].map(v=>v&chords);
    const C=basis(proj);ck(C.size===r,'restriction injection');
    let deleted=0n;for(const i of C.keys())deleted|=1n<<BigInt(i);
    ck(pop(deleted)===r&&!(deleted&tree),'pivot chord selection');
    for(const v of family)ck((v&deleted)!==0n,'every witness hit');
    ck(connected(G,deleted),'deletion preserves connectivity');
    const k0=charge(G,x,y),k1=charge(G,x,y,deleted);
    ck(k1>=k0&&k1<=k0+2*r,'charge budget');
    chargeChecks++;if(k1<k0+2*r)costSaving++;pivots+=r;
  }
 }
 return {graphs,pathsCount,cyclesCount,subspaces,eligible,full,pivots,chargeChecks,costSaving,spareDeletion};
}
function mabelRows(){
 let cases=0;
 for(let h=1;h<=8;h++)for(let b=0;b<=60;b++)for(let x=33*h;x<=33*h+90;x++){
   const lo=b+x,hi=b+2*x+h;let D=4;while(D<lo)D*=2;
   let ok=false;for(let c=Math.floor((b+h)/2)+1;c<=b-1;c++){
      const z=x+c;if(z>0&&(z&(z-1))===0){ok=true;break;}
   }
   ck(ok===(D>hi),'Mabel shared-width row equivalence');cases++;
 }
 return cases;
}
const result={arithmetic:arithmetic(),rank:rankControls(),mabelRowEquivalences:mabelRows()};
console.log(JSON.stringify(result,null,2));
