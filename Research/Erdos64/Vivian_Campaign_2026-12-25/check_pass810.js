// Pass 810 deterministic quotient/parity and routing-resource control.
// Intervals are abstract test menus, not claimed realizable dyadic-free graph regions.
// The proof is analytic; this checks multigraph decomposition and resource accounting.
let seed=810;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function assert(x,m){if(!x)throw Error(m)}
function dyadic(a,b){for(let p=1;p<=b;p*=2)if(p>=a)return true;return false}
function run(n,F,Q){
 const es=[...F.map(([u,v,l])=>({u,v,a:l,b:l})),...Q.map(([u,v,a,b])=>({u,v,a,b}))],m=es.length,h=Q.length;
 const ev=new Array(m).fill(0);let even=0,allNegative=true,allFree=true,circuits=0;
 // Enumerate every even edge-set, then decompose uniquely for this test.
 for(let mask=0;mask<1<<m;mask++){
  let deg=Array(n).fill(0);for(let j=0;j<m;j++)if(mask>>j&1){deg[es[j].u]++;deg[es[j].v]++;}
  if(deg.some(x=>x%2))continue;even++;
  for(let j=0;j<m;j++)if(mask>>j&1)ev[j]++;
  let rem=mask;
  while(rem){
   const first=31-Math.clz32(rem&-rem);
   let v=es[first].u,verts=[v],trail=[],used=0;
   while(true){
    let j=es.findIndex((e,k)=>(rem>>k&1)&&!(used>>k&1)&&(e.u===v||e.v===v));
    assert(j>=0,"Euler walk stuck");used|=1<<j;trail.push(j);
    v=es[j].u===v?es[j].v:es[j].u;
    const pos=verts.indexOf(v);
    if(pos>=0){
     let ca=0,cb=0;for(const k of trail.slice(pos)){ca+=es[k].a;cb+=es[k].b;rem^=1<<k;}
     assert(ca>=2,"non-loop cycle");circuits++;if(cb>=2*ca)allNegative=false;if(dyadic(ca,cb))allFree=false;break;
    }
    verts.push(v);
   }
  }
 }
 assert(ev.every(x=>x===0||2*x===even),"half participation");
 assert(ev.slice(F.length).every(x=>2*x===even),"chords active");
 const E=Q.reduce((s,[,,a,b])=>s+b-2*a,0);
 const cost=F.reduce((s,[,,l],j)=>s+(ev[j]?l:0),0);
 if(allNegative)assert(cost>E,"strict signed forest bound");
 // To independently check all simple circuit intervals, enumerate connected 2-regular subsets.
 let exactFree=true,exactCycles=0;
 for(let mask=1;mask<1<<m;mask++){
  let d=Array(n).fill(0),a=0,b=0;
  for(let j=0;j<m;j++)if(mask>>j&1){d[es[j].u]++;d[es[j].v]++;a+=es[j].a;b+=es[j].b;}
  if(d.some(x=>x!==0&&x!==2))continue;
  const seen=new Set([d.findIndex(x=>x)]);let change=true;
  while(change){change=false;for(let j=0;j<m;j++)if(mask>>j&1){let {u,v}=es[j];if(seen.has(u)&&!seen.has(v)){seen.add(v);change=true;}if(seen.has(v)&&!seen.has(u)){seen.add(u);change=true;}}}
  if(seen.size!==d.filter(x=>x).length)continue;exactCycles++;if(dyadic(a,b))exactFree=false;
 }
 if(exactFree){assert(allFree&&allNegative,"dyadic-free implies negative");assert(cost>E,"strict forest bound exact");}
 // Each chord's prescribed bypass is the unique tree path. Expand edges to labelled actual sites.
 let supports=[];
 for(const [s,t] of Q){
  const dfs=(x,p)=>{if(x===t)return [String(x)];for(let j=0;j<F.length;j++){let [u,v,l]=F[j];if(u!==x&&v!==x)continue;let y=u===x?v:u;if(y===p)continue;let tail=dfs(y,x);if(tail)return [String(x),...Array.from({length:l-1},(_,k)=>"e"+j+"_"+k),...tail];}return null};
  supports.push(dfs(s,-1).slice(1,-1));
 }
 let halls=0;
 if(exactFree)for(let mask=1;mask<1<<h;mask++){
  let demand=0,U=new Set;for(let j=0;j<h;j++)if(mask>>j&1){demand+=Math.max(0,Q[j][3]-2*Q[j][2]-2);for(const x of supports[j])U.add(x);}
  assert(U.size>=demand,"Hall reserve failure");halls++;
 }
 return {even,circuits,exactCycles,exactFree,allNegative,halls};
}
let total={hosts:0,even:0,circuits:0,exactCycles:0,exactFree:0,allNegative:0,halls:0,positiveMulti:0};
for(let trial=0;trial<1200;trial++){
 let n=3+rng(5),F=[],Q=[];for(let j=1;j<n;j++)F.push([j,rng(j),8+rng(100)]);
 let h=1+rng(4);for(let j=0;j<h;j++){let u=rng(n),v=rng(n-1);if(v>=u)v++;let a=2+rng(9),b=2*a+1+rng(10);Q.push([u,v,a,b]);}
 let r=run(n,F,Q);total.hosts++;for(let k of ["even","circuits","exactCycles","exactFree","allNegative","halls"])total[k]+=+r[k];
 if(r.exactFree&&h>=2)total.positiveMulti++;
}
console.log(JSON.stringify(total));