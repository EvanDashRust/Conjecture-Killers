/* Pass 405 independent arithmetic and graph controls. Node.js; no external imports. */
"use strict";
let state=0x405d3c1;
function rand(n){state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)%n;}
function ok(x,msg){if(!x)throw Error(msg);}
const pow=(x)=>x>0n&&(x&(x-1n))===0n;
function hasPower(l,u){l=BigInt(l);u=BigInt(u);let d=4n;while(d<l)d*=2n;return d<=u;}
function preceding(l){let d=2n;while(2n*d<l)d*=2n;return d;}
const out={repeatRuns:0,tightRepeatArcs:0,crossingRepeatPairs:0,nestedRepeatPairs:0,twoRunTripleChecks:0,twoRunPairChecks:0,residueCycles:0,girthGraphs:0,chargedIncidences:0,privateRunMatches:0,rankGraphs:0,packedLowCycles:0,signedCycleChecks:0,equalPhasePairs:0,equalPhaseAvoidingPairs:0,equalPhaseSmall:0,equalPhaseAntipodal:0};
function rail(n,offset=0){
 let F=[0],C=[0],bare=[];
 for(let i=0;i<n-1;i++){let b=((i+offset)&1)===0;bare.push(b);F.push(F[i]+(b?1:2+rand(11)));C.push(C[i]+(b?1:-1));}
 return {F,C,bare,n};
}
function seg(R,a,b){return [Math.abs(R.F[b]-R.F[a]),R.C[Math.max(a,b)]-R.C[Math.min(a,b)]];}
function line(a,b){let L=[];for(let i=a;;i+=a<b?1:-1){L.push(i);if(i===b)break;}return L;}
for(let r=0;r<1600;r++){
 const R=rail(24+rand(35),rand(2)),arcs=[];
 for(let i=0;i+1<R.n;i++)for(let j=i+1;j<R.n;j++){
  if(!R.bare[i]||!R.bare[j-1]||((j-i)&1)===0)continue;
  let [s,c]=seg(R,i,j);ok(c===1,"tight rail sign");
  if(pow(BigInt(s+1))){arcs.push([i,j]);out.tightRepeatArcs++;}
 }
 for(let i=0;i<arcs.length;i++)for(let j=i+1;j<arcs.length;j++){
  let [a,c]=arcs[i],[b,d]=arcs[j];
  if(a>b){[a,b]=[b,a];[c,d]=[d,c];}
  if(!(a<b&&b<c&&d!==c))continue;
  let x=Math.min(c,d),y=Math.max(c,d);
  if(b>=x)continue;
  let [l1,s1]=seg(R,a,b),[l2,s2]=seg(R,x,y);
  let L=l1+l2+4;
  ok(s1===0&&s2===0&&L%2===0,"overlap parity/sign");
  const cycle=["X",...line(a,b),"Y",...line(d,c)];
  ok(new Set(cycle).size===cycle.length,"actual two-label cycle");
  ok(hasPower(L,2*L-4),"overlap must hit power");
  if(c<d)out.crossingRepeatPairs++;else out.nestedRepeatPairs++;
 }
 out.repeatRuns++;
}
for(let r=0;r<4000;r++){
 const A=rail(24,rand(2)),B=rail(24,rand(2));
 const parityA=rand(2),parityB=rand(2),u=[],v=[];
 while(u.length<3){let i=2*rand(12)+parityA;if(!u.includes(i))u.push(i);}
 while(v.length<3){let i=2*rand(12)+parityB;if(!v.includes(i))v.push(i);}
 let hits=0;
 for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){
  let [l1,s1]=seg(A,u[i],u[j]),[l2,s2]=seg(B,v[i],v[j]);
  let L=l1+l2+4;ok(s1===0&&s2===0,"same-parity rail signs");
  if(L%2===0){ok(hasPower(L,2*L-4),"even paired lower");hits++;}
  out.twoRunPairChecks++;
 }
 ok(hits>0,"three shared labels cannot all be odd pairs");out.twoRunTripleChecks++;
}
for(let r=0;r<14000;r++){
 const p=1n<<BigInt(2+rand(9)), k=2+rand(Number(p/2n)-1);
 let L=0n;
 for(let i=0;i<k;i++){
  const q=1n+(BigInt(rand(100000))<<(BigInt(rand(70))));
  L+=p*q+2n;
 }
 ok(hasPower(L,2n*L-2n*BigInt(k)),"residue obstruction");
 out.residueCycles++;
}
function modulus(h){let t=1;while(2**(2*t)<h+1)t++;let p=4;while(p<4*t)p*=2;return p;}
function graph(n){return Array.from({length:n},()=>new Set());}
function add(G,a,b){G[a].add(b);G[b].add(a);}
function dist(G,a,b,max){let q=[a],d=new Map([[a,0]]);for(let i=0;i<q.length;i++){let u=q[i];if(u===b)return d.get(u);if(d.get(u)===max)continue;for(let v of G[u])if(!d.has(v)){d.set(v,d.get(u)+1);q.push(v);}}return Infinity;}
function orient(G){let H=G.map(s=>new Set(s)),remain=H.length,charge=Array(H.length).fill(0),arcs=[];const done=new Set();
 while(remain){let u=H.findIndex((s,i)=>!done.has(i)&&s.size<=2);ok(u>=0,"girth degeneracy");
  done.add(u);remain--;for(let v of H[u]){arcs.push([u,v]);charge[u]++;H[v].delete(u);}H[u].clear();}
 return {charge,arcs};
}
for(let r=0;r<800;r++){
 const h=2+rand(40),s=2+rand(60),p=modulus(h),G=graph(h+s);
 for(let t=0;t<5*(h+s);t++){
  let a=rand(h),b=h+rand(s);if(!G[a].has(b)&&dist(G,a,b,p-1)>=p)add(G,a,b);
 }
 let {charge,arcs}=orient(G);
 ok(charge.every(x=>x<=2),"outdegree cap");
 ok(arcs.length===G.reduce((a,s)=>a+s.size,0)/2,"orientation completeness");
 out.chargedIncidences+=arcs.length;out.girthGraphs++;
}
function matchClones(neighbors,k){const owners=new Map();
 function augment(i,seen){for(let v of neighbors[Math.floor(i/k)]){if(seen.has(v))continue;seen.add(v);if(!owners.has(v)||augment(owners.get(v),seen)){owners.set(v,i);return true;}}return false;}
 for(let i=0;i<neighbors.length*k;i++)ok(augment(i,new Set()),"private run Hall");
 return owners.size;
}
for(let run=0;run<80;run++){
 const h=2+rand(5),p=modulus(h),k=2+rand(3),d=4*p*(k+1),r=h*d;
 const charges=Array(h+r).fill(0),adj=Array.from({length:h},()=>new Set());
 const Gs=Array.from({length:2*p},()=>graph(h+r));
 for(let i=0;i<h;i++)for(let j=0;j<d;j++)add(Gs[rand(2*p)],i,h+i*d+j);
 for(let G of Gs){let {arcs}=orient(G);for(let [u,v] of arcs){charges[u]++;if(u>=h)adj[v].add(u-h);}}
 ok(charges.every(x=>x<=4*p),"combined charge");
 for(let a of adj)ok(a.size>=4*p*k,"retained run contacts");
 out.privateRunMatches+=matchClones(adj,k);
}
function rank(G,active){
 let seen=new Set(),n=0,e=0,c=0;for(let u of active){n++;e+=[...G[u]].filter(v=>active.has(v)).length;if(seen.has(u))continue;c++;let q=[u];seen.add(u);for(let i=0;i<q.length;i++)for(let v of G[q[i]])if(active.has(v)&&!seen.has(v)){seen.add(v);q.push(v);}}
 return e/2-n+c;
}
function core(G,active){let C=new Set(active);let changed=true;while(changed){changed=false;for(let u of C)if([...G[u]].filter(v=>C.has(v)).length<2){C.delete(u);changed=true;}}return C;}
const key=(a,b)=>a<b?a+":"+b:b+":"+a;
function kernelCycle(G,C){
 let N=G.map((s)=>[...s].filter(v=>C.has(v))),B=[...C].filter(u=>N[u].length===3),branch=new Set(B);
 let seen=new Set();
 for(let u of C){if(seen.has(u))continue;let q=[u];seen.add(u);for(let i=0;i<q.length;i++)for(let v of N[q[i]])if(!seen.has(v)){seen.add(v);q.push(v);}if(q.every(v=>N[v].length===2))return {sites:q,b:0};}
 let used=new Set(),edges=[];
 for(let a of B)for(let x of N[a]){
  if(used.has(key(a,x)))continue;let path=[a,x],prev=a,u=x;used.add(key(a,x));
  while(!branch.has(u)){let v=N[u].find(z=>z!==prev);ok(v!==undefined,"degree-two trace");used.add(key(u,v));path.push(v);prev=u;u=v;}
  edges.push({a,b:u,path});
 }
 let A=Array.from({length:G.length},()=>[]);
 for(let i=0;i<edges.length;i++){let {a,b}=edges[i];A[a].push(i);A[b].push(i);}
 let best=null;
 for(let i=0;i<edges.length;i++){
  let {a,b}=edges[i];if(a===b){best=[i];break;}
  let Q=[a],prev=new Map([[a,[-1,-1]]]);
  for(let j=0;j<Q.length&&!prev.has(b);j++)for(let id of A[Q[j]])if(id!==i){let e=edges[id],v=e.a===Q[j]?e.b:e.a;if(!prev.has(v)){prev.set(v,[Q[j],id]);Q.push(v);}}
  if(!prev.has(b))continue;let path=[i],u=b;while(u!==a){let [v,id]=prev.get(u);path.push(id);u=v;}if(!best||path.length<best.length)best=path;
 }
 ok(best!==null,"nonempty cubic kernel cycle");
 const sites=new Set(),degrees=new Map(),use=new Set();
 for(let id of best){let P=edges[id].path;for(let j=0;j<P.length-1;j++){let a=P[j],b=P[j+1];ok(!use.has(key(a,b)),"private kernel chain");use.add(key(a,b));sites.add(a);sites.add(b);degrees.set(a,(degrees.get(a)||0)+1);degrees.set(b,(degrees.get(b)||0)+1);}}
 ok([...degrees.values()].every(d=>d===2),"kernel cycle lift");
 return {sites:[...sites],b:[...sites].filter(u=>branch.has(u)).length};
}
for(let run=0;run<1400;run++){
 let n=10+rand(80),G=graph(n);
 for(let j=0;j<20*n;j++){let a=rand(n),b=rand(n);if(a!==b&&G[a].size<3&&G[b].size<3&&!G[a].has(b))add(G,a,b);}
 let active=new Set(Array.from({length:n},(_,i)=>i)),mu=rank(G,active),K=2*Math.ceil(Math.log2(2*mu+1))+2,packed=0;
 // Original-degree rank identity, allowing degree-zero sites as explicit exceptions.
 let degree=Array(4).fill(0);for(let s of G)degree[s.size]++;
 let c=mu-G.reduce((a,s)=>a+s.size,0)/2+n;
 ok(degree[3]-degree[1]-2*degree[0]===2*(mu-c),"handshake rank");
 while(rank(G,active)>0){
  let before=rank(G,active),C=core(G,active),w=kernelCycle(G,C);
  ok(w.b<=K-1,"kernel Moore cycle bound");
  for(let u of w.sites){ok(active.delete(u),"disjoint packed low cycle");}
  let loss=before-rank(G,active);ok(loss>=1&&loss<=w.b+1,"rank loss");packed++;
 }
 ok(packed*K>=mu,"rank packing count");out.rankGraphs++;out.packedLowCycles+=packed;
}
for(let run=0;run<12000;run++){
 let n=3+rand(100),marked=Array.from({length:n},()=>rand(7)===0);
 let x=marked.filter(Boolean).length;if(x===0){if(n%2)continue;}
 let c=Array(n).fill(0),begin=x?marked.indexOf(true):0,prev=0;
 for(let j=0;j<n;j++){let i=(begin+j)%n,next=(i+1)%n;
  c[i]=(!marked[i]&&!marked[next])?(prev?-prev:(rand(2)?1:-1)):(rand(2)?1:-1);
  prev=!marked[i]&&!marked[next]?c[i]:0;
 }
 let sign=c.reduce((a,b)=>a+b,0);ok(sign<=3*x,"marked cycle signed cost");
 let L=0;for(let v of c)L+=v===1?1:2+rand(10000);
 let U=2*L-sign;
 if(L>=4&&!hasPower(L,U)){let D=preceding(BigInt(L));ok(BigInt(L)-D>=1n&&BigInt(L)-D<=BigInt(Math.floor((3*x-1)/2)),"near power offset");}
 out.signedCycleChecks++;
}
for(let r=0;r<18000;r++){
 let x1=1+rand(10),x2=1+rand(10),j1=1+rand(Math.floor((3*x1-1)/2)),j2=1+rand(Math.floor((3*x2-1)/2));
 let D=2**(7+rand(14)),A=D+j1,A2=D+j2,B=3*(x1+x2)+6,J=Math.floor((B-1)/2),T=j1+j2+8;
 if(D<=4*(T+J+1))continue;
 let m1=Math.floor(A/2),m2=Math.floor(A2/2),u,v;
 switch(rand(3)){case 0:u=1+rand(m1);v=1+rand(m2);break;
 case 1:u=1+rand(Math.min(T,m1));v=1+rand(Math.min(T,m2));break;
 default:u=m1-rand(Math.min(T,m1));v=m2-rand(Math.min(T,m2));}
 let ls=[u+v+4,u+A2-v+4,A-u+v+4,A-u+A2-v+4];
 out.equalPhasePairs++;
 if(ls.some(L=>hasPower(L,Math.max(L,2*L-B))))continue;
 out.equalPhaseAvoidingPairs++;
 if(ls[0]<=T-1){ok(u<=T&&v<=T,"small equal-phase contacts");out.equalPhaseSmall++;}
 else {ok(ls[0]>=D+1&&u>=A/2-T&&v>=A2/2-T,"antipodal equal-phase contacts");out.equalPhaseAntipodal++;}
}
console.log(JSON.stringify(out,null,2));
