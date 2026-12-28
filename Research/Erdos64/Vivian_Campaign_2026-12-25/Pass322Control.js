// Pass 322: independent checks of the cycle-transversal, zero-slack and exchange arguments.
// Run with node Pass322Control.js. No external dependencies.
let seed=322; function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function assert(x,msg){if(!x)throw Error(msg);}
let partitionCases=0, colorNodes=0;
function colorable(groups, edges){
 const n=groups.reduce((s,g)=>s+g.length,0), adj=Array.from({length:n},()=>new Set());
 for(const [u,v] of edges){adj[u].add(v);adj[v].add(u);}
 for(const g of groups) for(let i=0;i<g.length;i++)for(let j=i+1;j<g.length;j++){adj[g[i]].add(g[j]);adj[g[j]].add(g[i]);}
 const a=Array(n).fill(-1);a[0]=0;
 function rec(k){colorNodes++;if(k===n)return true;let best=-1,mask=0,bc=4;
 for(let i=0;i<n;i++)if(a[i]<0){let m=7;for(const j of adj[i])if(a[j]>=0)m&=~(1<<a[j]);let c=(m&1)+((m>>1)&1)+((m>>2)&1);if(!c)return false;if(c<bc||(c===bc&&(best<0||adj[i].size>adj[best].size))){best=i;mask=m;bc=c;}}
 for(let l=0;l<3;l++)if(mask>>l&1){a[best]=l;if(rec(k+1))return true;}a[best]=-1;return false;}
 return rec(1);
}
function allTriples(left,g,n){if(left.length===0){partitionCases++;assert(colorable(g,Array.from({length:n},(_,i)=>[i,(i+1)%n])),"CPT countercheck");return;}
 const [first,...tail]=left;for(let i=0;i<tail.length;i++)for(let j=i+1;j<tail.length;j++)allTriples(tail.filter((x,k)=>k!==i&&k!==j),[...g,[first,tail[i],tail[j]]],n);}
for(const n of [3,6,9,12])allTriples(Array.from({length:n},(_,i)=>i),[],n);
function cycles(adj){const n=adj.length, out=[];for(let s=0;s<n;s++){let path=[s],seen=new Set([s]);function dfs(v){for(const w of adj[v]){if(w===s){if(path.length>=3&&path[1]<path[path.length-1])out.push(path.slice());}else if(w>s&&!seen.has(w)){seen.add(w);path.push(w);dfs(w);path.pop();seen.delete(w);}}}dfs(s);}return out;}
function shuffle(a){for(let i=a.length-1;i>0;i--){let j=rand(i+1);[a[i],a[j]]=[a[j],a[i]];}return a;}
function fixture(c, groups){let adj=Array.from({length:c},()=>[]), edges=[];function edge(u,v){adj[u].push(v);adj[v].push(u);edges.push([u,v]);}
 for(let i=0;i<c;i++)edge(i,(i+1)%c);
 let exterior=[], z=[];
 for(const tips of groups){let k=tips.length-2;let start=adj.length;for(let j=0;j<k;j++)adj.push([]);
 for(let j=0;j<k-1;j++)edge(start+j,start+j+1);
 if(k===1)for(const t of tips)edge(t,start);
 else {let i=0;for(let j=0;j<k;j++)for(let a=0;a<(j===0||j===k-1?2:1);a++)edge(tips[i++],start+j);}
 exterior.push({tips,vs:Array.from({length:k},(_,j)=>start+j)});
 if(tips.length%2)z.push(tips[rand(tips.length)]);
 }
 return {adj,edges,exterior,z};}
function parityJ(f,c,Z){let J=Array.from({length:f.adj.length},()=>[]);function add(u,v){J[u].push(v);J[v].push(u);}
 for(let i=0;i<c;i++)add(i,(i+1)%c);
 const zs=new Set(Z);
 for(const comp of f.exterior){let b=new Set();for(const u of comp.tips)if(!zs.has(u)){const v=f.adj[u].find(w=>w>=c);add(u,v);if(b.has(v))b.delete(v);else b.add(v);}
 for(let j=comp.vs.length-1;j>0;j--){let v=comp.vs[j],u=comp.vs[j-1];if(b.has(v)){add(u,v);b.delete(v);if(b.has(u))b.delete(u);else b.add(u);}}
 assert(b.size===0,"tree root parity");}
 for(let i=0;i<J.length;i++)assert(J[i].length%2===(i<c&&!zs.has(i)?1:0),"boundary parity");
 return J;}
function checkAlt(Cp,c,Z,J,full){const cp=new Set(Cp),R=Z.filter(z=>!cp.has(z)),r=R.length,x=Cp.length-c+r;
 if(x>r)return false;
 let used=new Set(Cp.map((v,i)=>[v,Cp[(i+1)%Cp.length]].sort((a,b)=>a-b).join(',')));
 let ret=0,j=0;for(let i=0;i<c;i++){let k=(i+1)%c;if(cp.has(i)&&cp.has(k)){ret++;if(!used.has([i,k].sort((a,b)=>a-b).join(',')))j++;}}
 assert(ret===c-2*r,"independent omissions give 2r missing gap edges");
 let k=Cp.filter((v,i)=>v<c&&Cp[(i+1)%Cp.length]>=c).length;
 assert(k===r+j,"exact passage accounting");assert(x>=k,"private interiors");
 assert(x===k&&k===r&&j===0,"zero slack");
 let tips=[];for(const z of R)tips.push((z+c-1)%c,(z+1)%c);
 assert(new Set(tips).size===2*r,"subcubic forces distance-three omissions");
 const old=new Map(),neu=new Map();for(const z of R){let a=(z+c-1)%c,b=(z+1)%c;old.set(a,b);old.set(b,a);}
 for(let i=0;i<Cp.length;i++)if(Cp[i]>=c){let a=Cp[(i+Cp.length-1)%Cp.length],b=Cp[(i+1)%Cp.length];assert(a<c&&b<c&&old.has(a)&&old.has(b),"private two-edge passage");neu.set(a,b);neu.set(b,a);}
 assert(neu.size===old.size,"two full matchings");
 let sizes=[],seen=new Set();for(const a of tips)if(!seen.has(a)){let q=[a];seen.add(a);let count=0;while(q.length){let v=q.pop();count++;for(let w of [old.get(v),neu.get(v)]){if(!seen.has(w)){seen.add(w);q.push(w);}}}assert(count%2===0,"alternating component");sizes.push(count/2);}
 assert(sizes.reduce((s,v)=>s+v,0)===r,"partition exchange count");
 return {r,sizes,used};
}
let fixtures=0,independent=0,distanceTwo=0,cyclesChecked=0,zeroSlack=0,alternates=0,longest=0,edgeParityChecks=0,equalTie=0,strictTie=0,blockFixtures=0,blockSubsetChecks=0,twoBlockFixtures=0;
function dist(a,b,c){return Math.min((a-b+c)%c,(b-a+c)%c);}
function compInfo(adj,cy){const set=new Set(cy),seen=new Set(),cs=[];for(let i=0;i<adj.length;i++)if(!set.has(i)&&!seen.has(i)){let q=[i],nodes=[];seen.add(i);while(q.length){const v=q.pop();nodes.push(v);for(const w of adj[v])if(!set.has(w)&&!seen.has(w)){seen.add(w);q.push(w);}}let boundary=nodes.reduce((s,v)=>s+adj[v].filter(w=>set.has(w)).length,0);cs.push({nodes,boundary});}return cs;}
function isChordless(adj,cy){const set=new Set(cy);return cy.every(v=>adj[v].filter(w=>set.has(w)).length===2);}
for(let it=0;it<1600;it++){
 let groupSizes=Array.from({length:2+rand(4)},()=>3+rand(3));let c=groupSizes.reduce((s,x)=>s+x,0);if(c>15)continue;
 let tips=shuffle(Array.from({length:c},(_,i)=>i)), gs=[];for(const n of groupSizes)gs.push(tips.splice(0,n));
 const f=fixture(c,gs);fixtures++;
 const odd=f.exterior.filter(x=>x.tips.length%2);
 for(let b=0;b<6;b++){
 const Z=odd.map(x=>x.tips[rand(x.tips.length)]);if(Z.some((x,i)=>Z.some((y,j)=>i<j&&dist(x,y,c)===1)))continue;
 independent++;if(Z.some((x,i)=>Z.some((y,j)=>i<j&&dist(x,y,c)===2)))distanceTwo++;
 const J=parityJ(f,c,Z), zs=new Set(Z), need=Array.from({length:c},(_,i)=>i).filter(i=>!zs.has(i));
 const family=cycles(J).filter(cy=>need.every(v=>cy.includes(v)));
 for(const cy of family){cyclesChecked++;const a=checkAlt(cy,c,Z,J,f.adj);if(a&&a.r){zeroSlack++;if(isChordless(f.adj,cy)){
   let before=f.exterior.filter(g=>g.tips.length%2).length,after=compInfo(f.adj,cy).filter(g=>g.boundary%2).length;
   assert(after<=before,"odd exterior potential monotonic");if(after===before)equalTie++;else strictTie++;
 }}}
 for(let i=0;i<c;i++){let j=(i+1)%c;let count=family.filter(cy=>cy.some((v,k)=>(v===i&&cy[(k+1)%cy.length]===j)||(v===j&&cy[(k+1)%cy.length]===i))).length;assert(count%2===0,"parity on real edge");edgeParityChecks++;}
 if(family.every(cy=>cy.length<=c)){longest++;for(const cy of family)if(cy.some(v=>v>=c))alternates++;assert(family.length%2===0,"fixed edge count");
 if(Z.every((v,i)=>Z.every((w,j)=>i===j||dist(v,w,c)>=3))){
 const P=new Map(),Q=new Map(), tipZ=new Map();
 for(const z of Z){let a=(z+c-1)%c,b=(z+1)%c;P.set(a,b);P.set(b,a);tipZ.set(a,z);tipZ.set(b,z);}
 for(let v=c;v<J.length;v++)if(J[v].length===2&&J[v].every(w=>P.has(w))){let [a,b]=J[v];Q.set(a,b);Q.set(b,a);}
 const rem=new Set(P.keys()),blocks=[];while(rem.size){let v=rem.values().next().value,q=[v],a=[];rem.delete(v);while(q.length){let u=q.pop();a.push(u);for(let w of [P.get(u),Q.get(u)])if(rem.delete(w))q.push(w);}if(a.every(u=>Q.has(u)))blocks.push([...new Set(a.map(u=>tipZ.get(u)))]);}
 const masks=new Set();
 for(const cy of family){const R=new Set(Z.filter(z=>!cy.includes(z)));let mask=0,covered=0;blocks.forEach((b,i)=>{let count=b.filter(z=>R.has(z)).length;assert(count===0||count===b.length,"whole block");if(count){mask|=1<<i;covered+=count;}});assert(covered===R.size,"no open block");assert(!masks.has(mask),"unique subset");masks.add(mask);blockSubsetChecks++;}
 assert(masks.size%2===0,"valid subset parity");for(let i=0;i<blocks.length;i++)assert([...masks].filter(m=>m>>i&1).length%2===0,"per-block parity");
 assert(blocks.length!==1,"lone block contradiction");if(blocks.length===2){assert(masks.size===4,"all subsets for two blocks");twoBlockFixtures++;}blockFixtures++;
 }
 }
 }
}
// Arbitrary-degree contact matching: each chosen pair receives separate physical
// boundary incidences, and spanning-tree parity is repaired in each carrier.
let contactFixtures=0, GEchecks=0, generalParityChecks=0, generalZeroSlack=0, generalNearPerfect=0, hallFailure=0, generalIndependent=0;
function allMaximum(adj){
 const n=adj.length;let best=-1,mem=[];
 function rec(mask,edges,exposed){
  if(!mask){if(edges.length>best){best=edges.length;mem=[];}if(edges.length===best)mem.push({edges:edges.slice(),exposed:exposed.slice()});return;}
  let v=0;while(!(mask>>v&1))v++;let rest=mask&~(1<<v);
  rec(rest,edges,[...exposed,v]);for(const u of adj[v])if(rest>>u&1)rec(rest&~(1<<u),[...edges,[v,u]],exposed);
 }
 rec((1<<n)-1,[],[]);return {best,mem};
}
function compsSubset(adj,allowed){let rem=new Set(allowed),out=[];while(rem.size){let v=rem.values().next().value, q=[v],a=[];rem.delete(v);while(q.length){let w=q.pop();a.push(w);for(const u of adj[w])if(rem.delete(u))q.push(u);}out.push(a);}return out;}
for(let it=0;it<350;it++){
 const c=6+rand(5), k=2+rand(4), labels=Array.from({length:k},()=>[]), A=Array.from({length:c},()=>new Set());
 for(let v=0;v<c;v++){let picks=new Set([rand(k)]);if(rand(3)===0)picks.add(rand(k));for(const i of picks)labels[i].push(v);}
 // Build a contact graph even if some carriers only have one contact.
 for(const L of labels)for(const u of L)for(const v of L)if(u!==v)A[u].add(v);
 const {best,mem}=allMaximum(A), D=new Set(mem.flatMap(m=>m.exposed)), barrier=new Set();
 for(const v of D)for(const u of A[v])if(!D.has(u))barrier.add(u);
 const blocks=compsSubset(A,D), singles=blocks.filter(b=>b.length===1).map(b=>b[0]);
 assert(blocks.length-barrier.size===c-2*best,"GE deficiency");
 for(const u of barrier){const N=[...A[u]];assert(N.some(v=>N.some(w=>w!==v&&!A[v].has(w))),"GE barrier cannot be simplicial");}
 for(const block of blocks)for(const v of block){let B=block.filter(w=>w!==v), remap=new Map(B.map((w,i)=>[w,i])), sub=B.map(w=>new Set([...A[w]].filter(x=>remap.has(x)).map(x=>remap.get(x))));
 assert(allMaximum(sub).best*2===B.length,"factor critical");}
 GEchecks++;
 let saturated=mem.some(m=>singles.every(v=>!m.exposed.includes(v)));
 if(!saturated){let witness=false;for(let bits=1;bits<(1<<singles.length);bits++){let U=singles.filter((v,i)=>bits>>i&1), N=new Set(U.flatMap(v=>[...A[v]].filter(w=>barrier.has(w))));if(N.size<U.length){witness=true;break;}}
 assert(witness,"reverse Hall singleton obstruction");hallFailure++;}
 const m=mem.find(m=>!m.exposed.some((v,i)=>m.exposed.some((w,j)=>j>i&&dist(v,w,c)===1)));if(!m)continue;generalIndependent++;if(c-2*best<=5)generalNearPerfect++;
 const n=c+k, H=Array.from({length:n},()=>[]),J=Array.from({length:n},()=>[]);
 function add(G,u,v){G[u].push(v);G[v].push(u);}
 for(let v=0;v<c;v++){add(H,v,(v+1)%c);add(J,v,(v+1)%c);}
 labels.forEach((L,i)=>L.forEach(v=>add(H,v,c+i)));
 for(const [v,w] of m.edges){const i=labels.findIndex(L=>L.includes(v)&&L.includes(w));assert(i>=0,"actual shared carrier");add(J,v,c+i);add(J,w,c+i);}
 assert(J.every((N,v)=>N.length%2===(v<c&&!m.exposed.includes(v)?1:0)),"general matching parity");
 if(best===0)continue;contactFixtures++;
 const fam=cycles(J).filter(cy=>Array.from({length:c},(_,v)=>v).every(v=>m.exposed.includes(v)||cy.includes(v)));
 for(const cy of fam){const a=checkAlt(cy,c,m.exposed,J,H);if(a&&a.r)generalZeroSlack++;}
 for(let v=0;v<c;v++){let w=(v+1)%c;let count=fam.filter(cy=>cy.some((u,i)=>(u===v&&cy[(i+1)%cy.length]===w)||(u===w&&cy[(i+1)%cy.length]===v))).length;assert(count%2===0,"general edge parity");generalParityChecks++;}
}
// Independent arithmetic audit of Mabel's new aggregate coefficient identity.
let arithmetic=0;for(let i=0;i<40000;i++){
 const [h,a,s,p,rho,d,X,w,delta,J,W,g]=Array.from({length:12},()=>rand(40));
 const b=a+2*p-2*rho,t=h-p+w,x=2*h-b,Ex=x-delta,U=x+d-X-2*w,Y=2*h-2*J-W,B=2*t-g;
 const S=12*W+24*J+8*a-4*s+5*X+4*g+6*rho-5*d+2*(p-w)+4*w+7*delta;
 const twice=56*(h+a+s)-15*(3*a+4*s+b);
 assert(twice===S+7*Ex+5*U+12*Y+4*B,"Mabel identity"); arithmetic++;
}
console.log(JSON.stringify({partitionCases,colorNodes,fixtures,independent,distanceTwo,cyclesChecked,zeroSlack,edgeParityChecks,longestParityFixtures:longest,alternates,equalTie,strictTie,blockFixtures,blockSubsetChecks,twoBlockFixtures,contactFixtures,GEchecks,generalParityChecks,generalZeroSlack,generalNearPerfect,hallFailure,generalIndependent,arithmetic},null,2));