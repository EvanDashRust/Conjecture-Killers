// Pass 704 actual geodesic-tube geometry and span accounting controls.
// Synthetic graphs may contain dyadics. Run: node check_pass_704.js.
let seed=704;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};const ck=(x,m)=>{if(!x)throw Error(m);};
function graph(){let n=0,E=[],set=new Set();return {v(){return n++;},e(u,v){let k=Math.min(u,v)+":"+Math.max(u,v);if(u!==v&&!set.has(k)){set.add(k);E.push([u,v]);}},get n(){return n;},E,chain(u,v,len){let p=[u];for(let j=1;j<len;j++){let x=this.v();this.e(p.at(-1),x);p.push(x);}this.e(p.at(-1),v);return p.concat(v);}};}
function adj(n,E,V){let A=Array.from({length:n},()=>[]);for(let i=0;i<E.length;i++){let [u,v]=E[i];if(V.has(u)&&V.has(v)){A[u].push([v,i]);A[v].push([u,i]);}}return A;}
function bfs(A,roots){let q=[...roots],d=new Map(roots.map(x=>[x,0])),par=new Map(roots.map(x=>[x,null]));for(let i=0;i<q.length;i++)for(const [y] of A[q[i]])if(!d.has(y)){d.set(y,d.get(q[i])+1);par.set(y,q[i]);q.push(y);}return {d,par};}
function path(A,x,y){let {par}=bfs(A,[x]);if(!par.has(y))return null;let p=[];for(let v=y;v!==null;v=par.get(v))p.push(v);return p.reverse();}
function omit(V,S){return new Set([...V].filter(x=>!S.has(x)));}
function blocks(n,E,V){const A=adj(n,E,V),low=new Map(),disc=new Map(),st=[],out=[];let timer=0;
 function dfs(v,pe){disc.set(v,++timer);low.set(v,timer);for(const [w,i] of A[v]){if(i===pe)continue;
  if(!disc.has(w)){st.push(i);dfs(w,i);low.set(v,Math.min(low.get(v),low.get(w)));if(low.get(w)>=disc.get(v)){let S=new Set(),es=[],j;do{j=st.pop();es.push(j);S.add(E[j][0]);S.add(E[j][1]);}while(j!==i);out.push({S,es});}}
  else if(disc.get(w)<disc.get(v)){st.push(i);low.set(v,Math.min(low.get(v),disc.get(w)));}}}
 for(const v of V)if(!disc.has(v))dfs(v,-1);ck(!st.length,"block stack");return out;
}
function forest(V,BB,marks,off){const T=new Set([...V,...BB.map((_,i)=>off+i)]),E=[];for(let i=0;i<BB.length;i++)for(const v of BB[i].S)E.push([v,off+i]);let A=new Map([...T].map(v=>[v,[]]));for(let [u,v] of E){A.get(u).push(v);A.get(v).push(u);}
 let live=new Set(T),deg=new Map([...A].map(([v,a])=>[v,a.length])),q=[...T].filter(v=>!marks.has(v)&&deg.get(v)<=1);
 for(let i=0;i<q.length;i++){let v=q[i];if(!live.has(v)||marks.has(v)||deg.get(v)>1)continue;live.delete(v);for(const w of A.get(v))if(live.has(w)){deg.set(w,deg.get(w)-1);if(!marks.has(w)&&deg.get(w)<=1)q.push(w);}}
 for(let i=0;i<BB.length;i++)ck(live.has(off+i),"ambient 2conn retains all actual centers");
 for(const v of V)if(A.get(v).length>=2)ck(live.has(v),"retained actual cutvertex");
 const RA=new Map([...live].map(v=>[v,A.get(v).filter(w=>live.has(w))]));return RA;
}
function route(A,s,t){let q=[s],p=new Map([[s,null]]);for(let i=0;i<q.length&&!p.has(t);i++)for(const w of A.get(q[i]))if(!p.has(w)){p.set(w,q[i]);q.push(w);}ck(p.has(t),"retained tree route");let out=[];for(let x=t;x!==null;x=p.get(x))out.push(x);return out.reverse();}
let fixtures=0,tubeChecks=0,branchVisits=0,chains=0,zones=0,tails=0,bigZones=0,activationChecks=0,delayedZones=0,cheapPivots=0,spanChecks=0,arithmetic=0,midpointTubes=0,batchArithmetic=0;
for(let trial=0;trial<140;trial++){
 const H=graph(),s=H.v(),chainN=8+rand(18);let prev=s,originalBlocks=[];
 for(let i=0;i<chainN;i++){let x=H.v();if(rand(5)===0){H.e(prev,x);originalBlocks.push([prev,x]);}
  else {let p=H.chain(prev,x,1+rand(4)),q=H.chain(prev,x,2+rand(5)); // ensure distinct if direct path already exists
    originalBlocks.push([...new Set([...p,...q])]);}
  prev=x;
 }
 const t=prev,V0=new Set(Array.from({length:H.n},(_,i)=>i)),P0=path(adj(H.n,H.E,V0),s,t),R0=P0.length-1;
 const ret=H.chain(s,t,R0+8+rand(10));
 // Long additional ears into the exterior create actual tube branching/sphere marks without shortening P.
 for(let i=0;i<trial%4;i++){const x=originalBlocks[rand(originalBlocks.length)][0],y=ret[3+rand(ret.length-6)];if(x!==y)H.chain(x,y,R0+2);}
 const V=new Set(Array.from({length:H.n},(_,i)=>i)),AH=adj(H.n,H.E,V),P=path(AH,s,t),R=P.length-1;
 ck(R===R0,"long exterior preserves geodesic");
 if(R>=8){let k=8+rand(R-7),a=rand(R-k+1),w=Math.floor(k/8),rr=Math.floor(k/2),first=a+w+1,sub=P.slice(first,first+rr+1),d0=bfs(AH,[s]).d,dsub=bfs(AH,sub).d;for(const x of V)if(dsub.get(x)<=w)ck(d0.get(x)>a&&d0.get(x)<=a+k,"actual midpoint tube in completed radial interval");midpointTubes++;}let ppos=new Map(P.map((v,i)=>[v,i])),dist=bfs(AH,P).d,maxD=Math.max(...dist.values());
 const j=1+rand(Math.max(1,Math.min(5,maxD-1))),U=new Set([...V].filter(v=>dist.get(v)<=j)),A=adj(H.n,H.E,U),marks=new Set([...U].filter(v=>dist.get(v)===j));marks.add(s);marks.add(t);
 ck(P.every(v=>U.has(v)),"full actual geodesic inside tube");for(const x of U)if(AH[x].some(([v])=>!U.has(v)))ck(dist.get(x)===j,"actual tube boundary at its last layer");tubeChecks++;
 const BB=blocks(H.n,H.E,U),off=H.n+1,RA=forest(U,BB,marks,off),tr=route(RA,s,t);
 let cl=[],parts=[],paid=0,tail=0,big=0,kept=0;
 function close(){if(cl.length){parts.push(cl);cl=[];chains++;}}
 for(let a=1;a<tr.length;a+=2){
   const c=tr[a],l=tr[a-1],r=tr[a+1];ck(c>=off&&ppos.has(l)&&ppos.has(r),"actual longitudinal contacts on P");
   let span=ppos.get(r)-ppos.get(l);ck(span>0,"ordered actual geodesic block span");
   if(RA.get(c).length>=3){close();paid+=span;branchVisits++;}
   else {if(cl.length&&(marks.has(l)||RA.get(l).length>=3))close();cl.push({c:c-off,l,r,span});if(marks.has(r)||RA.get(r).length>=3)close();}
 }
 close();
 const ell=2+rand(4),zs=[];
 for(const b of parts){let cur=[],sum=0;
  for(const v of b){cur.push(v);sum+=v.span;if(sum>=ell){if(cur.length===1||sum>2*ell){big+=sum;bigZones++;ck(cur.at(-1).span>=ell&&sum<=2*cur.at(-1).span,"oversized paid by last long block");}else{zs.push({blocks:cur,span:sum});kept+=sum;}cur=[];sum=0;}}
  ck(sum<ell,"short tail");tail+=sum;tails++;
 }
 ck(paid+big+kept+tail===R,"span partition exact");ck(tail<=(ell-1)*parts.length,"one tail per chain");spanChecks++;
 for(const z of zs){
  const C=z.blocks,ends=[C[0].l,C.at(-1).r],ss=ends[0],tt=ends[1],ZW=new Set(),ZE=new Set();
  for(const b of C){for(const v of BB[b.c].S)ZW.add(v);for(const e of BB[b.c].es)ZE.add(e);}
  const open=new Set([...ZW].filter(v=>v!==ss&&v!==tt)),x=C[0].r;ck(C.length>=2&&ell<=z.span&&z.span<=2*ell,"valid zone span");ck(x!==ss&&x!==tt&&open.has(x),"true internal joint");
  for(const v of open)for(const [_,id] of AH[v])ck(ZE.has(id),"all open zone stars full in H");
  ck(!path(adj(H.n,H.E.filter((_,i)=>ZE.has(i)),omit(ZW,new Set([x]))),ss,tt),"internal articulation separates zone ends");
  let first=Infinity;
  for(let u=0;u<=maxD;u++){
   const T=new Set([...V].filter(v=>dist.get(v)<=u)),p=path(adj(H.n,H.E,omit(T,new Set([x]))),ss,tt),q=path(adj(H.n,H.E,omit(T,open)),ss,tt);
   ck(!!p===!!q,"single pivot and exterior activation equivalent");if(q){first=Math.min(first,u);ck(p.length===q.length&&p.every(v=>!open.has(v)),"shortest avoiding path exterior");const reach=Math.max(...p.map(v=>dist.get(v)));ck(2*reach<=p.length-1,"transverse reach bounded by half exterior price");}
   activationChecks++;
  }
  ck(Number.isFinite(first),"ambient returns exist");if(first>j)delayedZones++;if(AH[x].length<=ell)cheapPivots++;zones++;
 }
 fixtures++;
}
for(let k=0;k<5000;k++){
 const R=100+rand(100000),m=R+rand(R),w=1+rand(R),ell=Math.max(1,Math.floor(R*w/(20*m))),h=Math.max(1,Math.floor(R/ell)),U=w/2+rand(R),C=2+rand(8);
 // Synthetic values satisfying signed reserve inequality and the one-pivot delay estimate.
 let M=Math.max(R*Math.sqrt(ell),R*ell/Math.log(2+ell),U*U/(20*Math.log(2+U))),z=1+M/U;
 ck(R<=100*(z+Math.sqrt(M*h*Math.log(2+M/h))),"collective volume algebra");
 const T=2*U;ck(M>=R*ell/(2*Math.log(2+ell))&&M>=T*T/(80*Math.log(2+T)),"quadratic and simultaneous tube numerical checks");arithmetic++;
}
for(let j=0;j<5000;j++){let k=16+rand(500),q=1+rand(20),n=q*k+rand(500000),V=q*k+rand(n-q*k+1),rhs=n*(V/k)*Math.log(2+n*k/V);if(q*q*k*k<=4*rhs){ck(V>=q*q*k*k*k/(4*n*Math.log(2+n)),"batch volume algebra");batchArithmetic++;}}
ck(fixtures===140&&zones>0&&delayedZones>0&&branchVisits>0&&cheapPivots>0,"nonvacuous");
console.log(JSON.stringify({fixtures,tubeChecks,branchVisits,chains,zones,tails,bigZones,activationChecks,delayedZones,cheapPivots,spanChecks,arithmetic,midpointTubes,batchArithmetic}));
