// Pass 701 optional-detour, actual BFS, and multi-source-fibre geometry controls.
// Synthetic triangle patches stand in for the all-contact unit property, not true minimal counterexamples.
let seed=701;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};const ck=(b,m)=>{if(!b)throw Error(m);};
function graph(){let n=0,E=[];return{v(){return n++;},edge(u,v){E.push([u,v]);},get n(){return n;},E,chain(u,v,len){let x=u;for(let j=1;j<len;j++){let y=this.v();this.edge(x,y);x=y;}this.edge(x,v);}};}
function adj(n,E,U=null){const A=Array.from({length:n},()=>[]);for(const [u,v] of E)if(!U||(U.has(u)&&U.has(v))){A[u].push(v);A[v].push(u);}return A;}
function bfs(A,roots){const d=Array(A.length).fill(Infinity),pa=Array(A.length).fill(-1),label=Array(A.length).fill(-1),q=[...roots];for(const r of roots){d[r]=0;label[r]=r;}for(let i=0;i<q.length;i++)for(const w of A[q[i]])if(d[w]===Infinity){d[w]=d[q[i]]+1;pa[w]=q[i];label[w]=label[q[i]];q.push(w);}return{d,pa,label};}
function toRoot(x,F){let p=[];for(let v=x;v!==-1;v=F.pa[v])p.push(v);return p;}
function realPath(A,p){ck(new Set(p).size===p.length,"simple physical path");for(let i=1;i<p.length;i++)ck(A[p[i-1]].includes(p[i]),"literal physical edge");}
function pairPaths(A,S,p,q){
 // Small synthetic fibre search, both paths avoid S internally and have distinct starts.
 const sset=new Set(S);
 function list(start,target,avoid){let out=[];function go(path,seen){let x=path.at(-1);if(x===target){out.push(path.slice());return;}for(const y of A[x])if(!seen.has(y)&&!avoid.has(y)&&!sset.has(y)){seen.add(y);path.push(y);go(path,seen);path.pop();seen.delete(y);}}go([start],new Set([start]));return out;}
 for(const s of S)for(const r of list(s,p,new Set([q])))for(const z of S)if(z!==s&&!r.includes(z)){let h=list(z,q,new Set(r));if(h.length)return[r,h[0]];}return null;
}
function widthMenu(c){return [...new Set([0,c.p-c.d,c.p-c.d+1])];}
let fixtures=0,candidates=0,direct=0,straddle=0,small=0,dirtyLoss=0,largeLoss=0,selected=0,unfolds=0,greedyChecks=0,conflictChecks=0,optionalLifts=0,arith=0,intervalChecks=0,actualBand=0,protected=0;
for(let trial=0;trial<120;trial++){
 const H=graph(),r=12+rand(18),P=Array.from({length:r+1},()=>H.v()),patches=[];
 const directMode=trial%3===0,conflictMode=!directMode&&trial%7===2;let kill=null;
 for(let i=0;i<r;i++)H.edge(P[i],P[i+1]);
 // External return ensures 2-connectivity; its length exceeds the selected geodesic.
 const oldN=H.n;H.chain(P[0],P[r],r+4);const returnInterior=Array.from({length:H.n-oldN},(_,i)=>oldN+i);
 for(let i=1;i<r-1;i+=2){
  if(directMode){let w=H.v();H.edge(P[i],w);H.edge(w,P[i+1]);patches.push([P[i],P[i+1],w]);}
  else {
   let a=H.v(),b=H.v(),c=H.v();H.edge(a,b);H.edge(b,c);H.edge(c,a);
   H.edge(P[i],a);let dest=conflictMode?P[i+2]:P[i+1],len=(conflictMode||trial%3===1)?1:5+rand(3),first=H.n;if(len>1&&kill===null&&trial%5===1)kill=first;H.chain(b,dest,len);patches.push([a,b,c]);
  }
 }
 const AU=new Set(Array.from({length:H.n},(_,i)=>i));if(kill!==null)AU.delete(kill);
 if(trial%4===0&&returnInterior.length)AU.delete(returnInterior[Math.floor(returnInterior.length/2)]);
 const A=adj(H.n,H.E,AU),AH=adj(H.n,H.E),F=bfs(A,P),pIndex=new Map(P.map((x,i)=>[x,i])),boundary=new Set([...AU].filter(v=>AH[v].some(w=>!AU.has(w))));
 ck(bfs(AH,[P[0]]).d[P.at(-1)]===r,"selected actual geodesic");
 const G=new Map(P.map(v=>[v,[]]));for(const v of AU)if(F.label[v]>=0)G.get(F.label[v]).push(v);
 let cand=[],Amax=trial%5===0?3:28,K=2,Delta=Math.max(...AH.map(a=>a.length)),Fball=h=>1+Delta*Array.from({length:h},(_,i)=>(Delta-1)**i).reduce((s,x)=>s+x,0),B=4*(Amax+K+3+1),t=0;
 for(const S of patches){
  if(Math.min(...S.map(x=>F.d[x]))>K)continue;t++;
  let hits=S.filter(x=>pIndex.has(x)).sort((a,b)=>pIndex.get(a)-pIndex.get(b));let left,right;
  if(hits.length){
   if(hits.includes(P[0])||hits.includes(P.at(-1)))continue;
   ck(hits.length>=2,"direct distinct contacts");left=[hits[0]];right=[hits.at(-1)];direct++;
  }else if(new Set(S.map(x=>F.label[x])).size>=2){
   let a=S[0],b=S.find(x=>F.label[x]!==F.label[a]),p=toRoot(a,F).reverse(),q=toRoot(b,F).reverse();
   left=p.slice(0,p.findIndex(x=>S.includes(x))+1);right=q.slice(0,q.findIndex(x=>S.includes(x))+1);straddle++;
  }else{
   const p=F.label[S[0]],fib=G.get(p),V=new Set(fib);
   if(fib.length>Amax){largeLoss++;continue;}
   if(fib.some(x=>boundary.has(x))){dirtyLoss++;continue;}
   const q=H.n,Ax=Array.from({length:H.n+1},(_,v)=>v===q?[]:A[v].filter(w=>V.has(w)&&V.has(v))),out=new Map();
   for(const v of fib){const w=A[v].find(x=>!V.has(x));if(w!==undefined){out.set(v,w);Ax[v].push(q);Ax[q].push(v);}}
   let pair=pairPaths(Ax,S,p,q);ck(pair!==null,"small clean fibre two links");let [p1,p2]=pair;left=p1.reverse();
   let w=out.get(p2.at(-2));ck(F.label[w]!==p,"different forest root");right=[...toRoot(w,F).reverse(),...p2.slice(0,-1).reverse()];small++;unfolds++;
  }
  if(pIndex.get(left[0])>pIndex.get(right[0]))[left,right]=[right,left];
  const x=left.at(-1),y=right.at(-1);ck(x!==y&&S.includes(x)&&S.includes(y),"distinct actual triangle contacts");
  const z=S.find(v=>v!==x&&v!==y),rev=right.slice(0,-1).reverse();
  const p=[...left,y,...rev],q=[...left,z,y,...rev];realPath(AH,p);realPath(AH,q);ck(q.length===p.length+1,"actual unit detour");
  const l=pIndex.get(p[0]),u=pIndex.get(p.at(-1)),d=u-l;
  ck(d>=1&&p.length-1>=d&&q.length-1-d<=B,"nonnegative bounded menu");const base=P.slice(l,u+1),support=new Set([...S,...p,...q,...base]);
  for(const w of p.concat(q))if(pIndex.has(w))ck(pIndex.get(w)>=l&&pIndex.get(w)<=u,"no baseline outside span");cand.push({l,u,p:p.length-1,d,path:p,long:q,support,S});candidates++;
 }
 ck(cand.length>=Math.max(0,t-2-Fball(K)*(AU.size/Amax+boundary.size))-1e-9,"candidate lower bound");
 for(const c of cand){const dd=bfs(AH,[c.S[0]]).d;for(const z of cand)if(c!==z&&[...z.support].some(v=>c.support.has(v))){ck(dd[z.S[0]]<=8*B,"conflicting patches are physically near");conflictChecks++;}}
 const chosen=[],seen=new Set();for(const c of cand)if([...c.support].every(v=>!seen.has(v))){chosen.push(c);for(const v of c.support)seen.add(v);}selected+=chosen.length;
 ck(chosen.length+1e-9>=cand.length/Fball(8*B),"greedy disjoint support bound");greedyChecks++;
 chosen.sort((a,b)=>a.l-b.l);let route=[],at=0,inc=0;
 for(const c of chosen){route.push(...P.slice(at,c.l));let k=rand(3);route.push(...(k===0?P.slice(c.l,c.u+1):k===1?c.path:c.long));inc+=k===0?0:c.p-c.d+k-1;at=c.u+1;}
 route.push(...P.slice(at));realPath(AH,route);ck(route[0]===P[0]&&route.at(-1)===P.at(-1)&&route.length-1===r+inc,"optional concatenation");optionalLifts++;fixtures++;
}
function sums(menus){let W=menus.reduce((s,a)=>s+Math.max(...a),0),yes=new Uint8Array(W+1);yes[0]=1;let k=0;for(const a of menus){let z=new Uint8Array(W+1);for(let i=0;i<=k;i++)if(yes[i])for(const j of a)z[i+j]=1;k+=Math.max(...a);yes=z;}return yes;}
for(let trial=0;trial<100;trial++){let B=2+rand(6),n=100+rand(350),menus=[];for(let i=0;i<n;i++){let a=rand(B);menus.push([0,a,a+1]);}let y=sums(menus),H0=12*B*B;for(let i=H0;i<=y.length-1-H0;i++){ck(y[i],"uneven interval check");intervalChecks++;}}
for(let j=0;j<6000;j++){
 let D=2**(5+rand(14)),B=1+rand(10),H0=12*B*B,a=1+rand(Math.max(1,D/8)),g=a+Math.ceil(H0)+rand(Math.max(1,D/8));if(g>D/2)continue;
 let lo=D/2-g+a+Math.ceil(H0/2),hi=Math.floor((D-H0-1)/2);if(lo>hi)continue;
 let x=lo+rand(hi-lo+1),y=lo+rand(hi-lo+1),z=rand(a),L=x+y-2*z+1;ck(L+H0<=D&&L+2*g-H0>=D,"actual band inequality");arith++;
}
// A literal synthetic resonance: two length-430 BFS branches, independent triangle detours, real closing edge.
{
 const H=graph(),root=H.v(),r=430,legs=[],banks=[];
 for(let j=0;j<2;j++){let P=[root];for(let i=0;i<r;i++){let w=H.v();H.edge(P.at(-1),w);P.push(w);}legs.push(P);let bank=[];
  for(let i=3;i<r-3;i+=3){let a=H.v(),b=H.v(),c=H.v();H.edge(a,b);H.edge(b,c);H.edge(c,a);H.edge(P[i],a);H.edge(b,P[i+1]);bank.push({i,p:[P[i],a,b,P[i+1]],q:[P[i],a,c,b,P[i+1]],S:[a,b,c]});}banks.push(bank);
 }
 H.edge(legs[0].at(-1),legs[1].at(-1));const A=adj(H.n,H.E),T=bfs(A,[root]),D=1024,B=3,H0=12*B*B,a=1,g=160,lo=D/2-g+a+Math.ceil(H0/2),hi=Math.floor((D-H0-1)/2);
 ck(r>=lo&&r<=hi&&legs.every(P=>T.d[P.at(-1)]===r),"actual resonant band");
 function ancestor(x,h){while(T.d[x]>h)x=T.pa[x];return x;}
 ck(ancestor(legs[0].at(-1),a)!==ancestor(legs[1].at(-1),a),"distinct physical BFS labels");
 for(let j=0;j<2;j++){let P=legs[j],b=banks[j];ck(3*b.length>=g,"rich protected branch");for(const p of b){for(const x of p.S)ck(T.d[x]<=r&&ancestor(x,a)===P[a],"actual protected forest support");protected++;}}
 const L=2*r+1,need=D-L,N=banks.flat().length,plan=Array(N).fill(0);let remain=need;
 // 2 and 3 span all integers except one; choose a simple exact decomposition.
 let n3=remain%2,n2=(remain-3*n3)/2;ck(n2>=0&&n2+n3<=N,"target exact optional menu");
 for(let i=0;i<n2;i++)plan[i]=2;for(let i=n2;i<n2+n3;i++)plan[i]=3;
 function route(P,bank,off){let out=[],at=0;bank.forEach((c,j)=>{out.push(...P.slice(at,c.i));let v=plan[off+j];out.push(...(v===0?P.slice(c.i,c.i+2):v===2?c.p:c.q));at=c.i+2;});out.push(...P.slice(at));return out;}
 let x=route(legs[0],banks[0],0),y=route(legs[1],banks[1],banks[0].length),cyc=[...x,...y.slice(1).reverse(),root];
 ck(cyc.length===D+1&&cyc[0]===cyc.at(-1),"actual dyadic length");realPath(A,cyc.slice(0,-1));ck(A[cyc.at(-2)].includes(root),"actual closing root edge");actualBand++;
}
ck(fixtures===120&&direct>0&&straddle>0&&small>0&&selected>0&&intervalChecks>0&&actualBand===1&&dirtyLoss>0&&selected<candidates,"nonvacuous");
console.log(JSON.stringify({fixtures,candidates,direct,straddle,small,dirtyLoss,largeLoss,selected,unfolds,greedyChecks,conflictChecks,optionalLifts,arith,intervalChecks,actualBand,protected}));
