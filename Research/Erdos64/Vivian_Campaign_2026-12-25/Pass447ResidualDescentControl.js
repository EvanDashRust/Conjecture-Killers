// Pass 447: finite checks of the residual source-gate closure and separator.
"use strict";
function assert(v,m){if(!v)throw Error(m);}
let seed=447123;
function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
let trials=0,positiveCut=0,nonemptyReach=0,largestCut=0;
for(let trial=0;trial<12000;trial++){
 const k=2+rnd(5), n=3+rnd(18), j=rnd(Math.min(k,n+1));
 const source=i=>i, inn=v=>k+2*v, out=v=>k+2*v+1, N=k+2*n;
 // Each used path has a distinct source and a private set of ordinary sites.
 const perm=Array.from({length:n},(_,i)=>i);
 for(let i=n-1;i>0;i--){let h=rnd(i+1);[perm[i],perm[h]]=[perm[h],perm[i]];}
 let paths=[],idx=0;
 for(let s=0;s<j;s++){let max=n-idx-(j-s-1),len=1+rnd(Math.min(max,4));paths.push(perm.slice(idx,idx+len));idx+=len;}
 let adj=Array.from({length:n},()=>new Set()), sn=Array.from({length:k},()=>new Set()),used=new Set();
 const key=(a,b)=>a*N+b;
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(rnd(5)===0){adj[a].add(b);adj[b].add(a);}
 for(let s=0;s<k;s++)for(let a=0;a<n;a++)if(rnd(5)===0)sn[s].add(a);
 for(let s=0;s<j;s++){
  const pp=paths[s];sn[s].add(pp[0]);used.add(key(s,inn(pp[0])));
  for(let i=0;i<pp.length;i++){
   let v=pp[i];used.add(key(inn(v),out(v)));
   if(i+1<pp.length){let w=pp[i+1];adj[v].add(w);adj[w].add(v);used.add(key(out(v),inn(w)));}
  }
 }
 let ar=Array.from({length:N},()=>[]);
 function forward(a,b,unit=false){if(!unit||!used.has(key(a,b)))ar[a].push([b,1]);if(used.has(key(a,b)))ar[b].push([a,0]);}
 for(let v=0;v<n;v++){forward(inn(v),out(v),true);for(let w of adj[v])forward(out(v),inn(w));}
 for(let s=0;s<k;s++)for(let v of sn[s])forward(s,inn(v));
 // Targets and supernodes excluded for the early search.
 let dist=Array(N).fill(Infinity);
 for(let s=j;s<k;s++)dist[s]=0;
 for(let i=0;i<N;i++){let changed=false;for(let a=0;a<N;a++)if(isFinite(dist[a]))for(let [b,c]of ar[a])if(dist[a]+c<dist[b]){dist[b]=dist[a]+c;changed=true;}if(!changed)break;}
 const T=Array.from({length:k},(_,s)=>s).filter(s=>isFinite(dist[s]));
 const A=Array.from({length:n},(_,v)=>v).filter(v=>isFinite(dist[out(v)]));
 const C=Array.from({length:n},(_,v)=>v).filter(v=>isFinite(dist[inn(v)])&&!isFinite(dist[out(v)]));
 const as=new Set(A), cs=new Set(C);
 assert(T.some(s=>s>=j),"no unused source");
 assert(C.length<T.length,"separator budget");
 assert(C.length<=j,"too many cut vertices");
 for(let s of T)for(let v of sn[s])assert(as.has(v)||cs.has(v),"unrestored gate neighbor");
 for(let v of A)for(let w of adj[v])assert(as.has(w)||cs.has(w),"unrestored ordinary neighbor");
 for(let s=0;s<j;s++){let path=paths[s],cut=path.filter(v=>cs.has(v));assert(cut.length<=1,"multiple cuts on path");if(cut.length)assert(T.includes(s),"cut does not reach used gate");}
 let stable=false;
 for(let c=0;c<=2*N;c+=2){
  let f=x=>A.filter(v=>dist[out(v)]<=x).length;
  let g=x=>T.filter(s=>dist[s]<=x).length;
  if(f(c)===f(c+2)&&g(c)===g(c+2)){
   // Then all reached nodes are already reached by c+1.
   assert(dist.every(x=>!isFinite(x)||x<=c+1),"false plateau");stable=true;break;
  }
 }
 assert(stable,"missing plateau");
 trials++;if(C.length)positiveCut++;if(A.length)nonemptyReach++;largestCut=Math.max(largestCut,C.length);
}
console.log(JSON.stringify({trials,positiveCut,nonemptyReach,largestCut},null,2));
