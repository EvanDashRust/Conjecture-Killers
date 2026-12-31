// Pass 603: deterministic synthetic arithmetic and physical hierarchy controls.
// No repository code or external dependencies. Run with node check_pass603.js.
let state=0x6032026;
const rnd=n=>((state=(Math.imul(state,1664525)+1013904223)>>>0)%n);
const assert=(b,m)=>{if(!b)throw Error(m)};
const range=n=>Array.from({length:n},(_,i)=>i);
const unique=a=>[...new Set(a)].sort((x,y)=>x-y);
function sum(A,B){let x=0n; for(const a of A)x|=1n<<BigInt(a);let y=0n;for(const b of B)y|=x<<BigInt(b);const s=[];for(let i=0;y;i++,y>>=1n)if(y&1n)s.push(i);return s;}
function excess(A){let l=A[0],p=l,e=-l;for(const x of A.slice(1)){if(x!==p+1)l=x;e=Math.max(e,x-2*l);p=x;}return e;}
const gamma=.25,delta=.15,c=.1,C=2,kappa=Math.min(gamma,c/2);
let menus=0,small=0,big=0,cycles=0,avoids=0,points=0,syntheticArith=0;
function arithmetic(A,ell,u){
 const p=A.map(a=>a.at(-1)),d=A.map(a=>a[0]),g=A.map((a,i)=>Math.max(0,Math.ceil((c*p[i]-excess(a))/C)-1));
 for(let i=0;i<A.length;i++){assert(p[i]-2*d[i]>=2+gamma*p[i]-1e-8,"raw margin");assert(A[i].length-1>=delta*p[i],"density");assert(A[i].some((x,j)=>j&&x===A[i][j-1]+1),"unit pair");assert(excess(A[i])>=c*p[i]-C*(g[i]+1)-1e-8,"omission");}
 const G=Math.max(0,...g),Q=Math.ceil(2*(C*(G+1)+1)/c),E=Math.ceil(12*Q/delta);
 let S=[0],Wsmall=0,ks=0,WL=0,eL=0,kL=0;
 for(let i=0;i<A.length;i++){
  if(p[i]<=Q){S=sum(S,A[i]);Wsmall+=p[i];ks++;small++;}else{WL+=p[i];eL+=excess(A[i]);kL++;big++;assert(excess(A[i])-1>=c*p[i]/2-1e-8,"large positive excess");}
 }
 assert(excess(S)-ks>=gamma*Wsmall-12*(E+1)-1e-8,"small bank charge");
 let all=[u];for(const a of A)all=sum(all,a);points+=all.length;
 const W=Wsmall+WL;
 assert(excess(all)>=excess(S)+eL-u,"independent interval sum");
 assert(excess(all)>=kappa*W-ell-12*(E+1)-1e-8,"whole cycle bill");
 assert(all.at(-1)===W+u,"actual maximum");
 const hit=all.some(x=>x>=4&&(x&(x-1))===0);
 if(!hit&&all[0]>=3){avoids++;assert(excess(all)<=-3,"dyadic exclusion");assert(all.at(-1)<=2*(ell+12*(E+1))/kappa+ell+1e-7,"max bound");}
 cycles++;menus+=A.length;
}
for(let t=0;t<1800;t++){
 const k=1+rnd(9),ell=2+rnd(8),A=[];
 for(let j=0;j<k;j++){
  const p=12+rnd(240),d=1+rnd(Math.floor(p/4)),a=[d,d+1,p];
  if(rnd(3)===0)for(let x=d;x<=p;x++)a.push(x);
  else for(let x=d+2;x<p;x++)if(rnd(100)<25)a.push(x);
  while(unique(a).length-1<delta*p)a.push(d+rnd(p-d+1));
  A.push(unique(a));
 }
 const u=rnd(k+ell+1); if(A.reduce((s,a)=>s+a[0],u)>=3)arithmetic(A,ell,u);
}
for(const p of [8,64,512]){const a=range(p).filter(x=>x>0&&(x%7===0||x%7===3));a.push(p);
 // Add unit pair for a separate controlled synthetic menu, not the Pass 602 countercontrol.
 const A=unique([...a,1,2]);if(A.length-1>=delta*p&&p-2*A[0]>=2+gamma*p)
 for(let j=0;j<6;j++)arithmetic([A,A],2+j,rnd(3+j));
}
for(let j=3;j<200;j++)arithmetic([],j,j);
for(let j=0;j<100;j++){
 // Nonempty one-menu dyadic-free example: every attained number plus u is between 16 and 32.
 // This need not have the raw margin, so do not count it unless it satisfies all inputs.
 const A=[3,4,5,6,7,8,9,10,11,12],u=14+rnd(4),ell=u+1;
 arithmetic([A],ell,u);
}
let graphTests=0,actualCycles=0,packedCycles=0,chargedCycles=0,volumeTests=0,rankTests=0;
for(let trial=0;trial<500;trial++){
 let vid=0;const nodes=[],edges=new Set();const key=(a,b)=>a<b?a+"/"+b:b+"/"+a;
 const edge=(a,b)=>{assert(a!==b&&!edges.has(key(a,b)),"simple edge");edges.add(key(a,b));};
 const fresh=()=>vid++;
 function make(a,b,depth,parent){
  const n=4+rnd(2),v=[a,b,...range(n-2).map(fresh)],id=nodes.length;
  const N={id,v,depth,parent,slots:new Map(),children:[],large:rnd(3)===0};nodes.push(N);
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(i||j!==1){
   const A=v[i],B=v[j],s={a:A,b:B,parts:[],children:[]};N.slots.set(key(A,B),s);
   if(depth<3&&rnd(100)<22){const k=1+rnd(2);let left=A;
    for(let z=0;z<k;z++){
     const x=rnd(2)?left:fresh();if(x!==left){edge(left,x);s.parts.push([left,x]);}
     const y=z===k-1&&rnd(2)?B:fresh();
     const child=make(x,y,depth+1,id);s.parts.push(child);s.children.push(child.id);N.children.push(child.id);left=y;
    }
    if(left!==B){edge(left,B);s.parts.push([left,B]);}
   }else{edge(A,B);s.parts.push([A,B]);}
  }
  return N;
 }
 const root=make(fresh(),fresh(),0,-1);
 function through(N){const w=N.v[2+rnd(N.v.length-2)];return join([slotPath(N,N.v[0],w),slotPath(N,w,N.v[1])]);}
 function join(a){assert(a.length>0,"empty paths");const out=a[0].slice();for(const p of a.slice(1)){assert(out.at(-1)===p[0],"join ends");out.push(...p.slice(1));}return out;}
 function slotPath(N,a,b){const s=N.slots.get(key(a,b));assert(s,"slot");const p=join(s.parts.map(x=>Array.isArray(x)?x:through(x)));return a===s.a?p:p.reverse();}
 function descendants(id){return [id,...nodes[id].children.flatMap(descendants)];}
 const pool=[];
 for(const N of nodes){
  for(let t=0;t<12;t++){
   const v=N.v.slice();for(let i=v.length-1;i>0;i--){let j=rnd(i+1);[v[i],v[j]]=[v[j],v[i]];}
   const r=v.slice(0,3+rnd(v.length-2)),walk=r.map((a,i)=>[a,r[(i+1)%r.length]]);
   if(walk.some(([a,b])=>!N.slots.has(key(a,b))))continue;
   const path=join(walk.map(([a,b])=>slotPath(N,a,b)));
   assert(path[0]===path.at(-1)&&new Set(path.slice(0,-1)).size===path.length-1,"real cycle");
   for(let i=1;i<path.length;i++)assert(edges.has(key(path[i-1],path[i])),"real edge");
   const usedChildren=walk.flatMap(([a,b])=>N.slots.get(key(a,b)).children);
   const offers=N.large?[N.id]:usedChildren.flatMap(descendants).filter(i=>nodes[i].large);
   pool.push({top:N.id,path:path.slice(0,-1),target:offers.length?offers[rnd(offers.length)]:-1});actualCycles++;
  }
 }
 for(let i=pool.length-1;i>0;i--){let j=rnd(i+1);[pool[i],pool[j]]=[pool[j],pool[i]];}
 const used=new Set(),charges=new Map(),pairs=new Set();
 for(const r of pool){if(r.path.some(v=>used.has(v)))continue;r.path.forEach(v=>used.add(v));packedCycles++;
  if(r.target<0)continue;chargedCycles++;charges.set(r.target,(charges.get(r.target)||0)+1);
  if(r.target!==r.top){const k=r.target+"/"+r.top;assert(!pairs.has(k),"two packed cycles through same child");pairs.add(k);}
 }
 for(const [id,num] of charges){const N=nodes[id];assert(num<=Math.floor(N.v.length/2)+N.depth,"descendant charging cap");}
 const keep=new Set();for(const N of nodes)if(N.large){for(let id=N.id;id>=0;id=nodes[id].parent)keep.add(id);}
 const fringe=nodes.filter(N=>!keep.has(N.id)&&(N.parent<0||keep.has(N.parent)));
 const ks=nodes.filter(n=>keep.has(n.id)),mass=ks.reduce((s,n)=>s+n.v.length,0);
 const size=fringe.reduce((s,n)=>s+new Set(descendants(n.id).flatMap(i=>nodes[i].v)).size,0);
 assert(vid<=mass+size,"retained + fringe physical order");volumeTests++;
 function rank(id){const rr=nodes[id].children.filter(i=>keep.has(i)).map(rank).sort((a,b)=>b-a);return !rr.length?0:rr[0]+Number(rr[1]===rr[0]);}
 if(keep.size){const r=rank(0),h=1+Math.max(...ks.map(n=>n.depth)),b=Math.max(1,...ks.map(n=>n.children.length));assert(keep.size<=h*(1+b*h)**r,"rank count");rankTests++;}
 graphTests++;
}
console.log(JSON.stringify({arithmetic:{cycles,menus,small,big,points,avoids},geometry:{graphTests,actualCycles,packedCycles,chargedCycles,volumeTests,rankTests}}));

let exactCuts=0,pathBanks=0,connectorPaths=0;
for(let trial=0;trial<600;trial++){
 const n=5+rnd(7),all=(1<<n)-1,adj=Array(n).fill(0),weight=Array.from({length:n},()=>Array(n).fill(0));
 function add(a,b){if(a===b||weight[a][b])return;adj[a]|=1<<b;adj[b]|=1<<a;weight[a][b]=weight[b][a]=1+rnd(20);}
 for(let i=1;i<n;i++)add(i,rnd(i));for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd(5)===0)add(i,j);
 const pop=x=>{let k=0;while(x){x&=x-1;k++;}return k;};
 const neigh=x=>{let y=0;for(let i=0;i<n;i++)if(x>>i&1)y|=adj[i];return y&~x;};
 let num=1,den=1;for(let x=1;x<=all;x++){const k=pop(x);if(k>n/2)continue;const v=pop(neigh(x));if(v*den<num*k){num=v;den=k;}}
 const m=1+rnd(Math.floor(n/2)),order=range(n);for(let j=n-1;j>0;j--){const i=rnd(j+1);[order[i],order[j]]=[order[j],order[i]];}
 const A=order.slice(0,m).reduce((s,v)=>s|(1<<v),0),B=order.slice(m,2*m).reduce((s,v)=>s|(1<<v),0);
 let best=n;
 for(let cut=0;cut<=all;cut++){const f=pop(cut);if(f>=best)continue;let reached=A&~cut;for(;;){const next=reached|(neigh(reached)&~cut);if(next===reached)break;reached=next;}
  if(!(reached&B)){assert(f*(num+den)>=num*m,"separator tradeoff");best=f;exactCuts++;}
 }
 assert(best===Math.min(best,n)&&best*(num+den)>=num*m,"minimum cut");
 // A greedy disjoint path packing to check the total fixed connector bill (not max flow).
 let used=0,bill=0,count=0;for(;;){const q=[],prev=Array(n).fill(-2);for(let i=0;i<n;i++)if((A&~used)>>i&1){q.push(i);prev[i]=-1;}
 let end=-1;for(let qi=0;qi<q.length;qi++){const v=q[qi];if(B>>v&1){end=v;break;}for(let j=0;j<n;j++)if((adj[v]&~used)>>j&1&&prev[j]===-2){prev[j]=v;q.push(j);}}
 if(end<0)break;count++;for(let v=end;v>=0;v=prev[v]){used|=1<<v;if(prev[v]>=0)bill+=weight[v][prev[v]];}}
 const budget=weight.reduce((s,row)=>s+row.slice().sort((a,b)=>b-a).slice(0,2).reduce((a,b)=>a+b,0),0)/2;
 assert(bill<=budget&&bill<=20*n,"degree-two bill");pathBanks++;connectorPaths+=count;
}
console.log(JSON.stringify({connector:{graphs:600,improvingCuts:exactCuts,pathBanks,connectorPaths}}));
