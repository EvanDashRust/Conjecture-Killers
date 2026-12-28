// Pass371 controls: local spare elimination and gap transfer on finite graphs.
"use strict";
function ok(x,m){if(!x)throw Error(m);}
let seed=371;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n);}
function paths(G,s,t){let P=new Set,used=new Set([s]);function dfs(v,l){if(v===t){P.add(l);return;}for(let u of G.get(v))if(!used.has(u)){used.add(u);dfs(u,l+1);used.delete(u);}}dfs(s,0);return [...P].sort((a,b)=>a-b);}
function clone(G){return new Map([...G].map(([v,N])=>[v,new Set(N)]));}
function add(G,a,b){if(!G.has(a))G.set(a,new Set);if(!G.has(b))G.set(b,new Set);ok(a!==b&&!G.get(a).has(b),"simple insertion");G.get(a).add(b);G.get(b).add(a);}
function del(G,v){for(let u of G.get(v))G.get(u).delete(v);G.delete(v);}
function squarefree(G){for(let [a,N] of G)for(let b of G.keys())if(b>a){let k=0;for(let u of N)if(G.get(b).has(u))k++;if(k>=2)return false;}return true;}
function conn(G,omit=null){let A=[...G.keys()].filter(v=>v!==omit);if(!A.length)return true;let q=[A[0]],seen=new Set(q);for(let i=0;i<q.length;i++)for(let v of G.get(q[i]))if(v!==omit&&!seen.has(v)){q.push(v);seen.add(v);}return seen.size===A.length;}
function twoConn(G){return G.size>=3&&[...G.keys()].every(v=>conn(G,v));}
function dyadic(G){let n=G.size;for(let L=4;L<=n;L*=2)for(let s of G.keys()){let seen=new Set([s]);function dfs(v,d){if(d===L-1)return G.get(v).has(s);for(let u of G.get(v))if(u>s&&!seen.has(u)){seen.add(u);if(dfs(u,d+1))return true;seen.delete(u);}return false;}if(dfs(s,0))return true;}return false;}
function reduce(G,s,t,z){
 let H=clone(G),[a,b]=H.get(z),rem=[],type;
 if(!H.get(a).has(b)){del(H,z);add(H,a,b);type="suppress";}
 else if(H.size===3){del(H,z);type="triangle";}
 else{
  const low=v=>v!==s&&v!==t&&H.get(v).size===3;
  let la=low(a),lb=low(b);
  if(la&&lb){let c=[...H.get(a)].find(v=>v!==z&&v!==b),d=[...H.get(b)].find(v=>v!==z&&v!==a);ok(c!==d&&!H.get(c).has(d),"double square exclusion");del(H,z);del(H,a);del(H,b);add(H,c,d);type="hard";}
  else if(la||lb){if(lb)[a,b]=[b,a];let c=[...H.get(a)].find(v=>v!==z&&v!==b);ok(!H.get(c).has(b),"single square exclusion");del(H,z);del(H,a);add(H,c,b);type="one-low";}
  else{del(H,z);type="delete";}
 }
 return {H,type};
}
// Build 3-port graphs from a cubic Hamiltonian base, using subdivisions or
// triangular collars. Filter square-free and 2-connected, not assumed dyadic-free.
let fixtures=0,discard=0,pathChecks=0,gapChecks=0,nearCases=0,avoidInputs=0,types={};
for(let trial=0;trial<1200;trial++){
 let n=6+2*rng(4),G=new Map,base=Array.from({length:n},(_,i)=>i);
 for(let i=0;i<n;i++)add(G,i,(i+1)%n);
 let matching=null;
 for(let k=0;k<100;k++){let p=base.slice();for(let j=p.length-1;j>0;j--){let l=rng(j+1);[p[j],p[l]]=[p[l],p[j]];}let m=[];for(let j=0;j<n;j+=2)m.push([p[j],p[j+1]]);if(m.every(([a,b])=>!G.get(a).has(b))){matching=m;break;}}
 if(!matching){discard++;continue;}
 for(let [a,b] of matching)add(G,a,b);
 let edges=[];for(let [a,N] of G)for(let b of N)if(a<b)edges.push([a,b]);
 let roots=[],next=n;
 for(let j=0;j<3;j++){
  let q=rng(edges.length),[a,b]=edges.splice(q,1)[0];G.get(a).delete(b);G.get(b).delete(a);let z=next++;roots.push(z);
  if(rng(2)){let u=next++,v=next++;add(G,a,u);add(G,u,z);add(G,z,v);add(G,v,u);add(G,v,b);}
  else{add(G,a,z);add(G,z,b);}
 }
 if(!squarefree(G)||!twoConn(G)){discard++;continue;}
 let [s,t,z]=roots,{H,type}=reduce(G,s,t,z);types[type]=(types[type]||0)+1;
 ok(twoConn(H)&&[...H].every(([v,N])=>N.size>=(v===s||v===t?2:3)),"degree and connectivity");
 let P=paths(G,s,t),Q=paths(H,s,t),short=type==="hard"?2:type==="delete"?0:1,shift=type==="hard"?3:type==="one-low"?2:1;
 for(let p of P){ok(Q.some(q=>q<=p&&q>=p-shift),"forward menu bound");pathChecks++;}
 for(let q of Q){ok(P.some(p=>p>=q&&p<=q+short),"short lift");pathChecks++;}
 for(let i=1;i<P.length;i++)if(P[i]-P[i-1]>shift){
  let a=P[i-1],b=P[i],alpha=Q.filter(q=>q<=a).at(-1),beta=Q.find(q=>q>a);
  ok(beta-alpha>=b-a-shift&&alpha<=a,"gap transfer");gapChecks++;
 }
 if(!dyadic(G)){avoidInputs++;if(dyadic(H))nearCases++;}
 fixtures++;
}
// Abstract menu gap transfer and weak interval arithmetic.
let menuTests=0,largeGapTests=0,intervalTests=0;
for(let i=0;i<20000;i++){
 let r=1+rng(2),s=3*r,Q=[1+rng(10)],n=2+rng(10);
 for(let k=1;k<n;k++)Q.push(Q.at(-1)+1+rng(15));
 let P=[...new Set(Q.map(q=>q+rng(s+1)))].sort((a,b)=>a-b);
 for(let j=1;j<P.length;j++)if(P[j]-P[j-1]>s){let x=P[j-1],a=Q.filter(q=>q<=x).at(-1),b=Q.find(q=>q>x);ok(b-a>=P[j]-x-s,"abstract gap");largeGapTests++;}
 menuTests++;
 let l=2+rng(80),hard=rng(2),raw=Array.from({length:l+4},(_,i)=>l+i),M=new Set;
 for(let q of raw){if(rng(2))M.add(q);else{M.add(q+(hard?2:1));if(hard)M.add(q+3);}}
 let A=[...M].sort((a,b)=>a-b);
 ok(A.at(-1)-2*A[0]>=(hard?-1:1),"effective weak menu");
 ok(A.every((a,i)=>!i||a-A[i-1]<=(hard?3:2)),"gap closeness");intervalTests++;
}
console.log(JSON.stringify({fixtures,discard,types,pathChecks,gapChecks,avoidInputs,nearCases,menuTests,largeGapTests,intervalTests},null,2));
