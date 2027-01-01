// Pass 702 finite linkage geometry controls. Synthetic graphs may have dyadic cycles.
let seed=702;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};const ck=(b,m)=>{if(!b)throw Error(m);};
const bit=v=>1<<v,pop=x=>{let n=0;for(;x;x&=x-1)n++;return n;},ls=x=>{let a=[];for(;x;x&=x-1)a.push(31-Math.clz32(x&-x));return a;},mask=a=>a.reduce((s,v)=>s|bit(v),0);
function maker(){let n=0,E=[];return{v(){return n++;},e(u,v){E.push([u,v]);},get n(){return n;},E,tri(x,y){let a=this.v(),b=this.v(),c=this.v();this.e(a,b);this.e(b,c);this.e(c,a);this.e(x,a);this.e(y,b);return[a,b,c];},chain(x,y,len){const p=[x];for(let j=1;j<len;j++){let v=this.v();this.e(p.at(-1),v);p.push(v);}this.e(p.at(-1),y);p.push(y);return p;}};}
function graph(n,E,U){const A=Array.from({length:n},()=>[]);for(const [u,v] of E)if((U&bit(u))&&(U&bit(v))){A[u].push(v);A[v].push(u);}return A;}
function bfs(A,s){const q=[s],d=new Map([[s,0]]);for(let i=0;i<q.length;i++)for(const v of A[q[i]])if(!d.has(v)){d.set(v,d.get(q[i])+1);q.push(v);}return d;}
function flow(A,U,X,targets,wantPaths=false){
 const n=A.length,ss=2*n,tt=2*n+1,G=Array.from({length:2*n+2},()=>[]);
 function add(u,v,tag=null){const e={v,cap:1,rev:G[v].length,tag,orig:true},f={v:u,cap:0,rev:G[u].length,orig:false};G[u].push(e);G[v].push(f);return e;}
 const src=new Map(),sink=new Map();
 for(const v of ls(U)){add(2*v,2*v+1);for(const w of A[v])add(2*v+1,2*w,"edge");if(X&bit(v))src.set(v,add(ss,2*v));if(targets&bit(v))sink.set(v,add(2*v+1,tt));}
 let f=0;
 while(true){let q=[ss],p=new Map([[ss,null]]);for(let i=0;i<q.length&&!p.has(tt);i++)for(let j=0;j<G[q[i]].length;j++){let e=G[q[i]][j];if(e.cap&&!p.has(e.v)){p.set(e.v,[q[i],j]);q.push(e.v);}}if(!p.has(tt))break;
  for(let v=tt;v!==ss;){let [u,j]=p.get(v),e=G[u][j];e.cap--;G[v][e.rev].cap++;v=u;}f++;
 }
 if(!wantPaths)return f;
 let out=new Map(),used=new Set();
 for(const [x,e] of src)if(!e.cap){let path=[x];while(!(sink.has(path.at(-1))&&!sink.get(path.at(-1)).cap)){let v=path.at(-1),e=G[2*v+1].find(e=>e.orig&&e.tag==="edge"&&!e.cap);ck(e,"flow continuation");let y=e.v/2;ck(!path.includes(y),"simple flow route");path.push(y);}
  for(const v of path){ck(!used.has(v),"vertex-disjoint flow links");used.add(v);}out.set(x,path);
 }
 ck(out.size===f,"flow decomposition count");return {f,out};
}
function choose(A,U,targets,W){
 let best={p:-1,ids:[],X:0};
 for(let bits=(1<<W.length)-1;bits>=0;bits--){let ids=ls(bits);if(ids.length<=best.p)continue;
  function dfs(i,X){if(i===ids.length){if(flow(A,U,X,targets)===2*ids.length){best={p:ids.length,ids:[...ids],X};return true;}return false;}
   let w=W[ids[i]];for(let a=0;a<w.length;a++)for(let b=a+1;b<w.length;b++)if(dfs(i+1,X|bit(w[a])|bit(w[b])))return true;return false;}
  dfs(0,0);
 }return best;
}
function subsets(A,U,targets){const vs=ls(U&~targets),N=new Uint32Array(1<<vs.length),Bs=new Uint32Array(1<<vs.length),nb=vs.map(v=>bit(v)|mask(A[v]));
 for(let i=1;i<N.length;i++){let low=i&-i,j=31-Math.clz32(low);N[i]=N[i^low]|nb[j];Bs[i]=Bs[i^low]|bit(vs[j]);}
 return {N,Bs};
}
function geomPath(A,path){ck(new Set(path).size===path.length,"simple path");for(let j=1;j<path.length;j++)ck(A[path[j-1]].includes(path[j]),"literal edge");}
let fixtures=0,maxFlowChecks=0,submodChecks=0,nearMinSets=0,remotePatches=0,linkagePatches=0,selectedDetours=0,detourLifts=0,interferenceChecks=0,dirtyFixtures=0,remoteFixtures=0,successFixtures=0,intervalChecks=0,intervalFixtures=0;
for(let trial=0;trial<90;trial++){
 const H=maker(),mode=trial%3,r=mode===0?6:4,P=Array.from({length:r+1},()=>H.v());
 for(let i=0;i<r;i++)H.e(P[i],P[i+1]);const base=H.chain(P[0],P[r],r+1),W=[];
 if(mode===0){for(let i=0;i<3;i++)W.push(H.tri(P[2*i],P[2*i+1]));}
 else if(mode===1){const ear=H.chain(P[0],P[r],5);W.push(H.tri(ear[1],ear[2]),H.tri(ear[2],ear[3]),H.tri(ear[3],ear[4]));}
 else {W.push(H.tri(P[0],P[1]));const ear=H.chain(P[2],P[r],4);W.push(H.tri(ear[1],ear[2]),H.tri(ear[2],ear[3]));}
 ck(H.n<31,"small bitmask fixture");
 const all=(1<<H.n)-1,U=trial%4===0?all&~bit(base[2]):all;
 const A=graph(H.n,H.E,U),AH=graph(H.n,H.E,all),targets=mask(P),Z=ls(U).filter(v=>AH[v].some(w=>!(U&bit(w))));
 if(Z.length)dirtyFixtures++;
 ck(bfs(A,P[0]).get(P.at(-1))===r,"actual U geodesic");
 const best=choose(A,U,targets,W),{X,p,ids}=best,d=2*p,max=flow(A,U,X,targets,true);ck(max.f===d,"selected start flow");
 const {N,Bs}=subsets(A,U,targets);let min=Infinity,R0=0,R1=0;
 for(let i=0;i<N.length;i++){
  const val=pop(N[i]|X)-pop(Bs[i]);min=Math.min(min,val);
  if(val===d)R0|=Bs[i];if(val<=d+1){R1|=Bs[i];nearMinSets++;}
 }
 ck(min===d,"exact vertex Menger min separator");maxFlowChecks++;
 const neigh=B=>ls(B).reduce((s,v)=>s|mask(A[v])|bit(v),B),f=B=>pop(neigh(B)|X)-pop(B);
 ck(f(R0)===d,"union minimizers");const Delta=Math.max(...AH.map(a=>a.length)),outside=neigh(R1)&~R1;
 ck(f(R1)<=d+10*(Delta+1)**2*(d+Z.length),"near-minimum union boundary");
 for(let j=0;j<200;j++){
  const x=Bs[rand(Bs.length)],y=Bs[rand(Bs.length)];ck(f(x)+f(y)>=f(x|y)+f(x&y),"submodular separator");submodChecks++;
 }
 let full=0;
 for(let i=0;i<W.length;i++)if(!ids.includes(i)){
  const w=mask(W[i]),rank=flow(A,U,X|w,targets);let mn=Infinity;for(let j=0;j<N.length;j++)mn=Math.min(mn,pop(N[j]|X|w)-pop(Bs[j]));
  ck(rank===mn&&rank<=d+1,"maximal unselected patch rank and exact min");maxFlowChecks++;
  ck((w&neigh(R1))!==0,"unselected patch meets remote closed neighborhood");
  if(!(w&~R1))full++;else ck(w&outside,"remote containment or actual outside boundary");
 }
 ck(full>=W.length-p-pop(outside),"retained remote patch count");
 remotePatches+=full;if(full)remoteFixtures++;linkagePatches+=p;if(p===W.length)successFixtures++;
 const links=new Map(),idx=new Map(P.map((v,i)=>[v,i]));
 for(const i of ids){
  const wi=W[i],sis=new Set(wi);let paths=[];
  for(const x of wi)if(max.out.has(x)){let path=max.out.get(x);path=path.slice(0,path.findIndex(v=>idx.has(v))+1);let j=path.findLastIndex(v=>sis.has(v));path=path.slice(j);geomPath(A,path);paths.push(path);}
  ck(paths.length===2&&paths[0][0]!==paths[1][0],"two real trimmed starts");links.set(i,paths);
 }
 const arrows=[];
 for(const i of ids)for(const j of ids)if(i!==j&&links.get(i).flat().some(v=>W[j].includes(v)))arrows.push([i,j]);
 for(const j of ids)ck(arrows.filter(a=>a[1]===j).length<=W[j].length-2,"interference indegree");
 interferenceChecks+=arrows.length;
 const keep=[];for(const i of ids)if(!keep.some(j=>arrows.some(([u,v])=>(u===i&&v===j)||(v===i&&u===j))))keep.push(i);
 // For triangle patches each pair of true contacts has both direct and two-edge arcs.
 const C=[];
 for(const i of keep){let [l,r]=links.get(i);if(idx.get(l.at(-1))>idx.get(r.at(-1)))[l,r]=[r,l];
  const x=l[0],y=r[0],z=W[i].find(v=>v!==x&&v!==y),a=idx.get(l.at(-1)),b=idx.get(r.at(-1));
  const p=[...l.slice().reverse(),...r],q=[...l.slice().reverse(),z,...r];geomPath(A,p);geomPath(A,q);
  ck(q.length===p.length+1&&p.length-1>=b-a,"optional unit and geodesic");const support=new Set([...p,...q,...P.slice(a,b+1)]);C.push({a,b,support,p,q});
 }
 C.sort((x,y)=>x.a-y.a);let chosen=[],last=-1;
 for(const c of C)if(c.a>last){chosen.push(c);last=c.b;}
 let used=new Set();for(const c of chosen){for(const x of c.support){ck(!used.has(x),"private selected patch and interval");used.add(x);}}
 let route=[],pos=0,inc=0;for(const c of chosen){route.push(...P.slice(pos,c.a));let z=rand(3),opt=z===0?P.slice(c.a,c.b+1):z===1?c.p:c.q;route.push(...opt);inc+=opt.length-1-(c.b-c.a);pos=c.b+1;}
 route.push(...P.slice(pos));geomPath(A,route);ck(route.length-1===r+inc,"actual simultaneous optional detours");selectedDetours+=chosen.length;detourLifts++;fixtures++;
}
// Deliberate interference: two links starting in each of two patches, one traversing the other's sole unused vertex.
{
 const W=[[0,1,2],[3,4,5]],links=[[[0,5,6],[1,7]],[[3,8],[4,9]]],used=new Set();
 for(const v of links.flat(2)){ck(!used.has(v),"deliberate link disjointness");used.add(v);}
 ck(links[0].flat().some(v=>W[1].includes(v))&&!links[1].flat().some(v=>W[0].includes(v)),"one interference arrow");interferenceChecks++;
}

// Special {0,a,a+1} arithmetic: exact sumset from every option independently.
for(let z=0;z<350;z++){
 let B=1+rand(40),j=B-1+rand(80),a=Array.from({length:j},()=>rand(B));if(j===0)continue;a[0]=B-1;
 let W=a.reduce((s,x)=>s+x+1,0),sum=new Uint8Array(W+1);sum[0]=1;let w=0;
 for(const x of a){let next=new Uint8Array(W+1);for(let i=0;i<=w;i++)if(sum[i]){next[i]=1;next[i+x]=1;next[i+x+1]=1;}sum=next;w+=x+1;}
 const A=[...a].sort((x,y)=>x-y).slice(0,B-1).reduce((s,x)=>s+x,0);
 ck(A*j<=(B-1)*(W-j),"smallest lower values bound");
 for(let x=A;x<=W;x++){ck(sum[x],"one-sided exact optional menu interval");intervalChecks++;}
 if(j>=2*B)ck(W-A>=W/2,"half reserve");intervalFixtures++;
}

ck(fixtures===90&&remoteFixtures>0&&successFixtures>0&&remotePatches>0&&selectedDetours>0&&dirtyFixtures>0&&interferenceChecks>0,"nonvacuous controls");
console.log(JSON.stringify({fixtures,maxFlowChecks,submodChecks,nearMinSets,remotePatches,linkagePatches,selectedDetours,detourLifts,interferenceChecks,dirtyFixtures,remoteFixtures,successFixtures,intervalFixtures,intervalChecks}));
