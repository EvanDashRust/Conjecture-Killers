// Pass441PhysicalEarControl.js
// Independent finite topology and arithmetic controls, no graph census.
function assert(b,m){if(!b)throw Error(m)}
let seed=0x4410b;function rnd(n){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed%n}
let counts={graphs:0,cycles:0,projectedCircuits:0,blocks:0,incidentPairTests:0,paddingTests:0,surplusTests:0};
for(let trial=0;trial<3000;trial++){
 let k=2+rnd(4),w=3+rnd(4),n=k*w,E=[],Q=[],free=Array.from({length:n},(_,i)=>i);
 for(let i=0;i<k;i++)for(let j=0;j<w-1;j++)E.push([i*w+j,i*w+j+1]);
 for(let z=0;z<Math.floor(n/2);z++){if(free.length<2||rnd(4)===0)break;let a=rnd(free.length),u=free[a],i=Math.floor(u/w),cand=free.filter(v=>Math.floor(v/w)!==i);if(!cand.length)break;let v=cand[rnd(cand.length)],j=Math.floor(v/w);Q.push({i,j,u:u%w,v:v%w});E.push([u,v]);free=free.filter(vv=>vv!==u&&vv!==v)}
 let adj=Array.from({length:n},()=>[]);for(let [u,v] of E){adj[u].push(v);adj[v].push(u)}
 let c=0;
 for(let s=0;s<n;s++){function dfs(u,mask,d){for(let v of adj[u])if(v===s&&d>=2){c=Math.max(c,d+1);counts.cycles++}else if(v>s&&!(mask&(1<<v)))dfs(v,mask|(1<<v),d+1)}dfs(s,1<<s,0)}
 let L=Math.max(3,c+1),par=Array.from({length:Q.length},(_,i)=>i);
 function root(i){for(;par[i]!==i;i=par[i]);return i}
 const union=(a,b)=>{par[root(a)]=root(b)};
 let g=Array.from({length:k},()=>[]);for(let i=0;i<Q.length;i++){let q=Q[i];g[q.i].push([q.j,i]);g[q.j].push([q.i,i])}
 for(let s=0;s<k;s++){
  function dfs(u,seen,es,firstTip,arrival,cost){
   for(let [v,id] of g[u]){
    if(es.includes(id))continue;
    let q=Q[id],out=q.i===u?q.u:q.v,hit=q.i===v?q.u:q.v;
    if(v===s&&es.length>=1){
     let edges=es.concat(id);
     for(let a of edges)union(edges[0],a);
     let len=cost+1+Math.abs(out-arrival)+Math.abs(firstTip-hit);
     assert(len<=c,"lifted physical circuit exceeds circumference");counts.projectedCircuits++;
    }else if(v>s&&!seen.has(v)){
     seen.add(v);dfs(v,seen,es.concat(id),es.length?firstTip:out,hit,cost+1+(es.length?Math.abs(arrival-out):0));seen.delete(v)
    }
   }
  }dfs(s,new Set([s]),[],0,0,0)
 }
 let B=new Map;for(let i=0;i<Q.length;i++){let k=root(i);if(!B.has(k))B.set(k,[]);B.get(k).push(Q[i])}
 for(let block of B.values()){let tips=new Map();for(let q of block){for(let [s,t] of [[q.i,q.u],[q.j,q.v]]){if(!tips.has(s))tips.set(s,[]);tips.get(s).push(t)}}
 for(let ts of tips.values()){
  assert(ts.length<=L,"block-degree charge");
  for(let i=0;i<ts.length;i++)for(let j=i+1;j<ts.length;j++){assert(Math.abs(ts[i]-ts[j])<L,"block tip span");counts.incidentPairTests++}
 }
 counts.blocks++;
 }
 assert(Q.length<=L*k,"total link bound");
 counts.graphs++;
}
for(let trial=0;trial<10000;trial++){
 let L=3+rnd(30),n=15+rnd(200),cut=Array.from({length:rnd(9)},()=>rnd(n)),removed=new Set();
 for(let x of cut)for(let i=Math.max(0,x-L);i<=Math.min(n-1,x+L);i++)removed.add(i);
 let S=[],s=null;for(let i=0;i<n;i++)if(!removed.has(i)){if(!s){s=[];S.push(s)}s.push(i)}else s=null;
 for(let j=1;j<S.length;j++)assert(S[j][0]-S[j-1].at(-1)>=L,"surviving piece gap");
 assert(removed.size<=(2*L+1)*cut.length,"padding budget");counts.paddingTests++;
 let r=1+rnd(8),ell=2+rnd(40),lo=0,hi=0;
 for(let i=0;i<r;i++){let a=1+rnd(30),b=2*a+ell;lo+=a+rnd(ell);hi+=b+(lo-(lo));}
 // Separate exact test of identical-bin turn addition; loops may choose a positive turn.
 let d=1+rnd(ell),a=2+rnd(50),b=2*a+ell;
 let lower=r*a+r*d,upper=r*b+r*d,D=4;while(D<lower)D*=2;
 assert(D<=upper,"positive slack fails dyadic");counts.surplusTests++;
}
let result={status:"passed",scope:"Enumerated cycles in small disjoint synthetic paths with private direct links; quotient block tips; finite padding and interval checks only.",...counts};
if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));result;