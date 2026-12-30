// Pass 525 synthetic exchange, price and physical hub-cycle controls.
let seed=52530;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(v,s){if(!v)throw Error(s)}
let stats={localAlgebra:0,packingFixtures:0,components:0,crossingParents:0,interiorShort:0,hubFixtures:0,projectedCircuits:0,loopCycles:0,parallelCycles:0,forestFixtures:0,physicalCycleVertices:0,absorptionProfiles:0};
for(let i=0;i<20000;i++){
 let h=1+R(100),u=R(100),K=4+R(40),A=1+R(30),cut=4*A*(K+1),k=R(80),l=R(h+1),M=k*cut+R(30);
 if(M<=A*(h+K*(k+u+l))){ok(3*k<=h+u,"large-parent count");ok(3*(k+u+l)<=4*(h+u),"local packing budget");stats.localAlgebra++}
}
// Exact global count packing on small random physical graphs, and actual U boundary.
// Does not presume fixtures are dyadic-free; checks only the elementary exchange.
for(let t=0;t<400;t++){
 let n=8+R(5),adj=Array.from({length:n},()=>new Set()),edges=[];function add(a,b){if(a===b||adj[a].has(b))return;adj[a].add(b);adj[b].add(a);edges.push([a,b])}
 for(let i=0;i<n;i++)add(i,(i+1)%n);for(let i=0,d=R(15);i<d;i++)add(R(n),R(n));
 let L=3+R(2),all=1<<n,cycles=new Set();
 for(let a=0;a<n;a++){function dfs(v,mask,len){for(let w of adj[v])if(w>=a){if(w===a&&len>=L)cycles.add(mask);else if(!(mask&(1<<w)))dfs(w,mask|(1<<w),len+1)}}dfs(a,1<<a,1)}
 let by=Array.from({length:n},()=>[]);for(let c of cycles)for(let i=0;i<n;i++)if(c&(1<<i))by[i].push(c);
 let memo=new Map([[0,[]]]);
 function pack(mask){if(memo.has(mask))return memo.get(mask);let bit=mask&-mask,i=31-Math.clz32(bit),best=pack(mask^bit);for(let c of by[i])if((c&mask)===c){let x=pack(mask^c);if(x.length+1>best.length)best=[...x,c]}memo.set(mask,best);return best}
 let X=1<<R(n),W=pack((all-1)^X),S=X;for(let i=0,d=1+R(5);i<d;i++)S|=1<<R(n);
 let todo=(all-1)&~S;
 while(todo){let a=31-Math.clz32(todo&-todo),q=[a],U=1<<a,H=0;todo&=~(1<<a);
  for(let i=0;i<q.length;i++)for(let b of adj[q[i]])if(S&(1<<b))H|=1<<b;else if(todo&(1<<b)){todo&=~(1<<b);U|=1<<b;q.push(b)}
  let h=qpc(H),k=0,u=0,l=0,R0=L+1+R(3);for(let p of W)if(p&U){if((p&U)===p){if(qpc(p)<=R0)u++;else k++}else{ok(p&H,"parent crosses no boundary");l++}}
  ok(l<=h,"crossing parent count");ok(pack(U).length<=k+u+l,"packing exchange");stats.components++;stats.crossingParents+=l;stats.interiorShort+=u
 }
 stats.packingFixtures++
}
function qpc(x){let n=0;while(x){x&=x-1;n++}return n}
// Physical source path with hubs singleton, remaining bins actual consecutive paths.
// Every arm interval positive enough to pay an arbitrary selected bin turn.
for(let trial=0;trial<1000;trial++){
 let n=40+R(65),a=2+R(8),hubs=new Set();for(let i=0,d=1+R(8);i<d;i++)hubs.add(R(n));
 let bins=[],part=Array(n).fill(-1),b=[];
 function flush(){if(!b.length)return;let i=bins.length;bins.push(b);for(let v of b)part[v]=i;b=[]}
 for(let i=0;i<n;i++){if(hubs.has(i)){flush();b=[i];flush()}else{b.push(i);if(b.length===a)flush()}}flush();
 let free=Array.from({length:n},(_,i)=>i).filter(i=>!hubs.has(i)),H=[...hubs],bank=[];
 for(let j=0,d=2+R(30);j<d&&free.length;j++){
  let x=free.splice(R(free.length),1)[0],y=H[R(H.length)];if(j%4===0&&free.length)y=free.splice(R(free.length),1)[0];let lo=2+R(7),hi=2*lo+2*a+1;
  bank.push({x,y,u:part[x],v:part[y],lo,hi})
 }
 // Find first projected circuit by building a forest, including loops and parallel pairs.
 let A=Array.from({length:bins.length},()=>[]),cyc=null;
 for(let i=0;i<bank.length;i++){let e=bank[i];if(e.u===e.v){cyc=[{id:i,from:e.u,to:e.v}];break}
  let prev=Array(bins.length).fill(-1),pe=Array(bins.length),q=[e.v];prev[e.v]=e.v;
  for(let j=0;j<q.length&&prev[e.u]<0;j++)for(let [v,id]of A[q[j]])if(prev[v]<0){prev[v]=q[j];pe[v]=id;q.push(v)}
  if(prev[e.u]>=0){cyc=[{id:i,from:e.u,to:e.v}];let rev=[];for(let v=e.u;v!==e.v;v=prev[v])rev.push({id:pe[v],from:prev[v],to:v});cyc.push(...rev.reverse());break}
  A[e.u].push([e.v,i]);A[e.v].push([e.u,i])
 }
 if(!cyc){ok(bank.length<bins.length,"forest count");stats.forestFixtures++;continue}
 let oriented=cyc.map(c=>{let e=bank[c.id];return e.u===c.from?{s:e.x,t:e.y,lo:e.lo,hi:e.hi}:{s:e.y,t:e.x,lo:e.lo,hi:e.hi}});
 let turns=[],lower=0,upper=0;
 for(let i=0;i<oriented.length;i++){
  let e=oriented[i],f=oriented[(i+1)%oriented.length],x=e.t,y=f.s,turn=[x];ok(part[x]===part[y],"wrong part turn");if(x!==y)for(let v=x;v!==y;){v+=Math.sign(y-x);turn.push(v)}
  ok(turn.length<=a,"turn length");turns.push(turn);lower+=e.lo+turn.length-1;upper+=e.hi+turn.length-1
 }
 let D=4;while(D<lower)D*=2;ok(D<=upper,"interval misses dyadic");
 let remaining=D-lower,uid=n,lift=[],E=new Set(),key=(a,b)=>a<b?a+","+b:b+","+a;
 for(let i=0;i<n-1;i++)E.add(key(i,i+1));
 for(let i=0;i<oriented.length;i++){let e=oriented[i],k=e.lo+Math.min(e.hi-e.lo,remaining);remaining-=k-e.lo;let p=[e.s];for(let j=1;j<k;j++)p.push(uid++);p.push(e.t);for(let j=1;j<p.length;j++)E.add(key(p[j-1],p[j]));lift.push(...p.slice(0,-1),...turns[i].slice(0,-1))}
 ok(remaining===0&&lift.length===D&&new Set(lift).size===lift.length,"physical dyadic lift");ok(lift.every((v,i)=>E.has(key(v,lift[(i+1)%lift.length]))),"cycle edge");
 stats.hubFixtures++;stats.projectedCircuits++;if(cyc.length===1)stats.loopCycles++;if(cyc.length===2)stats.parallelCycles++;stats.physicalCycleVertices+=lift.length
}
for(let i=0;i<5000;i++){
 let B=1+R(20),T=4*B+R(100),m=1+R(1000),s0=R(200),J=R(10000),q=R(1000);
 if(q<=m/T+s0+B*(J+q)/T){ok(q<=2*(m/T+s0+B*J/T),"absorption");stats.absorptionProfiles++}
}
console.log(JSON.stringify(stats));console.log("All synthetic local packing, error absorption and physical hub-cycle tests passed. No dyadic-free fixture or unrestricted proof asserted.");