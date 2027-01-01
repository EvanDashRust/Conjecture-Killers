// Pass 703 finite geometry/arithmetic controls. Synthetic graphs may contain dyadics.
let seed=703;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};const ck=(x,m)=>{if(!x)throw Error(m);};
function graph(){let n=0,E=[],set=new Set();return {v(){return n++;},e(u,v){let k=Math.min(u,v)+":"+Math.max(u,v);if(u!==v&&!set.has(k)){set.add(k);E.push([u,v]);}},get n(){return n;},E,chain(u,v,len){let p=[u];for(let j=1;j<len;j++){let x=this.v();this.e(p.at(-1),x);p.push(x);}this.e(p.at(-1),v);return p.concat(v);}};}
function adj(n,E,V){let A=Array.from({length:n},()=>[]);for(let i=0;i<E.length;i++){let [u,v]=E[i];if(V.has(u)&&V.has(v)){A[u].push([v,i]);A[v].push([u,i]);}}return A;}
function bfs(A,x){let q=[x],d=new Map([[x,0]]),par=new Map([[x,null]]);for(let i=0;i<q.length;i++)for(const [y] of A[q[i]])if(!d.has(y)){d.set(y,d.get(q[i])+1);par.set(y,q[i]);q.push(y);}return {d,par};}
function path(A,x,y){let {par}=bfs(A,x);if(!par.has(y))return null;let p=[];for(let v=y;v!==null;v=par.get(v))p.push(v);return p.reverse();}
function omit(V,S){return new Set([...V].filter(x=>!S.has(x)));}
function blocks(n,E,V){const A=adj(n,E,V),low=new Map(),disc=new Map(),st=[],out=[];let timer=0;
 function dfs(v,pe){disc.set(v,++timer);low.set(v,timer);for(const [w,i] of A[v]){if(i===pe)continue;
  if(!disc.has(w)){st.push(i);dfs(w,i);low.set(v,Math.min(low.get(v),low.get(w)));if(low.get(w)>=disc.get(v)){let s=new Set(),j;do{j=st.pop();s.add(E[j][0]);s.add(E[j][1]);}while(j!==i);out.push(s);}}
  else if(disc.get(w)<disc.get(v)){st.push(i);low.set(v,Math.min(low.get(v),disc.get(w)));}}}
 for(const v of V)if(!disc.has(v))dfs(v,-1);ck(!st.length,"block stack");return out;
}
let serialFixtures=0,pivotChecks=0,activationChecks=0,bridgePivots=0,highPivots=0,pathFixtures=0,curveChecks=0,monotoneChecks=0,blockSplits=0,wholeBlock=0,chargeChecks=0,ampChecks=0;
for(let trial=0;trial<180;trial++){
 const H=graph(),s=H.v(),joints=[],pieces=3+rand(5);let prev=s,inter=new Set();
 for(let i=0;i<pieces;i++){
  let x=H.v();if(i<pieces-1){joints.push(x);inter.add(x);}
  if(rand(3)===0){H.e(prev,x);bridgePivots++;}
  else {let k=2+rand(3);for(let j=0;j<k;j++){let y=H.v();inter.add(y);H.e(prev,y);H.e(y,x);if(j===0&&rand(2))H.e(prev,x);} }
  prev=x;
 }
 const t=prev,open=new Set([...inter].filter(x=>x!==s&&x!==t));
 H.chain(s,t,3+rand(12));if(rand(2))H.chain(s,t,4+rand(10));
 const V=new Set(Array.from({length:H.n},(_,i)=>i)),A=adj(H.n,H.E,V),dist=bfs(A,s).d,ecc=Math.max(...dist.values()),r=Math.max(...[...open,s,t].map(x=>dist.get(x)));
 let Ufull=Infinity;for(let u=r;u<=ecc;u++){
  const B=new Set([...V].filter(v=>dist.get(v)<=u)),ext=path(adj(H.n,H.E,omit(B,open)),s,t);if(ext){Ufull=Math.min(Ufull,u);ck(ext.every(x=>!open.has(x)),"true exterior path");}
  for(const x of joints){
   let q=path(adj(H.n,H.E,omit(B,new Set([x]))),s,t);ck(!!q===!!ext,"delete one joint iff exterior exists");if(q){ck(q.every(y=>!open.has(y)),"any simple avoiding path exterior");ck(q.length===ext.length,"shortest avoiding equals shortest exterior");}
   pivotChecks++;if(A[x].length>=4)highPivots++;
  }activationChecks++;
 }
 ck(Number.isFinite(Ufull),"ambient exterior activation");serialFixtures++;
}
// Actual BFS geodesics and the count of separating (not unrelated pendant) cutvertices.
for(let trial=0;trial<250;trial++){
 const H=graph(),n0=8+rand(28),S=Array.from({length:n0},()=>H.v());for(let i=0;i<n0;i++)H.e(i,(i+1)%n0);
 for(let i=0;i<rand(7);i++){let a=rand(n0),b=rand(n0);if(a!==b)H.chain(a,b,2+rand(4));}
 const V=new Set(Array.from({length:H.n},(_,i)=>i)),A=adj(H.n,H.E,V),root=rand(H.n),b=bfs(A,root),ecc=Math.max(...b.d.values()),r=2+rand(ecc-1),t=[...V].find(v=>b.d.get(v)===r),P=path(A,root,t);
 ck(P.length===r+1,"actual radius geodesic");
 let prev=new Set(P.slice(1,-1));
 for(let u=r;u<=ecc;u++){
  const B=new Set([...V].filter(x=>b.d.get(x)<=u)),cuts=new Set();
  for(let j=1;j<P.length-1;j++){
   const F=omit(B,new Set([P[j]])),AF=adj(H.n,H.E,F),global=!!path(AF,root,t),local=!!path(AF,P[j-1],P[j+1]);ck(global===local,"neighbor bypass iff separating joint activated");if(!global)cuts.add(P[j]);curveChecks++;
  }
  ck([...cuts].every(v=>prev.has(v)),"monotone separating curve");prev=cuts;monotoneChecks++;
  // P segments split at cutvertices that separate the endpoints, allowing shared boundaries.
  const BB=blocks(H.n,H.E,B),indices=[0,...P.map((v,i)=>cuts.has(v)?i:-1).filter(i=>i>=0),P.length-1];for(let j=0;j+1<indices.length;j++){
   const pp=P.slice(indices[j],indices[j+1]+1);ck(BB.some(S=>pp.every(v=>S.has(v))),"each leg in one actual block");blockSplits++;
  }if(!cuts.size){ck(BB.some(S=>S.size>2&&P.every(v=>S.has(v))),"all activated prefix in one real nonbridge block");wholeBlock++;}
 }
 ck(prev.size===0,"ambient 2-connectivity activates all joints");pathFixtures++;
}
// Synthetic finite charge ledger: expensive chains and long block visits.
for(let trial=0;trial<2000;trial++){
 let h=1+rand(20),D=1+rand(30),L=1+rand(30),allDeg=0,badJ=0,badB=0,badP=0,longP=0;
 for(let i=0;i<h;i++){let k=2+rand(10),deg=Array.from({length:k-1},()=>2+rand(100)),p=Array.from({length:k},()=>1+rand(50));
  allDeg+=deg.reduce((s,x)=>s+x,0);longP+=p.filter(x=>x>L).reduce((s,x)=>s+x,0);
  if(deg.every(x=>x>D)){badJ+=deg.length;badB+=k;badP+=p.reduce((s,x)=>s+x,0);}
 }
 ck(badJ*D<=allDeg&&badB<=badJ+h&&badP<=L*(allDeg/D+h)+longP,"cheap pivot ledger");chargeChecks++;
}
// Numeric checks for inverse square-root cost, weaker arbitrary-degree and cheap-joint amplification.
for(let j=0;j<3000;j++){
 let r=16+rand(20000),eps=(1+rand(25))/100,K=1+rand(5),C=1+rand(4),m=K*r**(1+eps),M=Math.max(r*r/Math.log(2+r),r+rand(10000)**2),d=m,
 U=Math.max(r,C*(r+d+Math.sqrt(M*Math.log(2+M)))*(0.5+rand(50)/100)),T=2*U,q=2/(1+eps);
 // Very loose explicit constants only as arithmetic controls, not analytic estimates.
 ck(M>=T**q/((100*C*K)**3*Math.log(2+T)),"arbitrary-degree amplification");
 let U2=Math.max(r,C*(r+Math.sqrt(M*Math.log(2+M)))*(0.5+rand(50)/100)),T2=2*U2;
 ck(M>=T2*T2/((100*C)**3*Math.log(2+T2)),"cheap-joint near quadratic amplification");ampChecks++;
}
ck(serialFixtures===180&&pivotChecks>0&&highPivots>0&&pathFixtures===250&&wholeBlock>0&&chargeChecks===2000&&ampChecks===3000,"nonvacuous");
console.log(JSON.stringify({serialFixtures,pivotChecks,activationChecks,bridgePivots,highPivots,pathFixtures,curveChecks,monotoneChecks,blockSplits,wholeBlock,chargeChecks,ampChecks}));
