// Pass 1019: exact small projections and rectangle count controls.
"use strict";
function assert(b,s){if(!b)throw Error(s)}
function run(){
 let patterns=0,cycles=0,doubleTriangle=0,signTests=0,graphs=0,rectBoundTests=0;
 const n=5,E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)E.push([i,j]);
 function rec(k,deg,adj,sz){
  if(k===E.length){if(sz!==5||deg.some(x=>x!==2))return;patterns++;
    const doubled=adj.some(x=>x===2);if(doubled)doubleTriangle++;else cycles++;
    if(!doubled)for(let s=0;s<32;s++){
      const same=E.every(([a,b],i)=>((s>>a&1)!==(s>>b&1))||adj[i]>0);
      assert(!same,"no sign assignment on C5");signTests++;
    }else{
      // Deleting a vertex of the three-cycle leaves the isolated single edge
      // and a double edge on disjoint endpoints.
      const pair=E[adj.indexOf(2)],v=[0,1,2,3,4].find(x=>!pair.includes(x));
      const f=E.filter((e,i)=>adj[i]&&!e.includes(v));assert(f.length===2&&new Set(f.flat()).size===4,"disconnected projected triple");
    }
    return;
  }
  const [a,b]=E[k];for(let w=0;w<=Math.min(2-deg[a],2-deg[b]);w++){
    const d=deg.slice();d[a]+=w;d[b]+=w;rec(k+1,d,adj.concat(w),sz+w);
  }
 }
 rec(0,Array(5).fill(0),[],0);
 for(let p=2;p<=4;p++)for(let q=1;q<=4;q++)for(let mask=0;mask<1<<(p*q);mask++){
   const B=(i,j)=>mask>>(i*q+j)&1;
   let e=0,hom=0,R=0;
   for(let i=0;i<p;i++)for(let j=0;j<q;j++)e+=B(i,j);
   for(let i=0;i<p;i++)for(let j=0;j<p;j++){let common=0;for(let b=0;b<q;b++)common+=B(i,b)*B(j,b);hom+=common*common;}
   for(let i=0;i<p;i++)for(let j=i+1;j<p;j++)for(let a=0;a<q;a++)for(let b=a+1;b<q;b++)if(B(i,a)&&B(i,b)&&B(j,a)&&B(j,b))R++;
   assert(hom*p*p*q*q>=e**4,"two Cauchy inequalities");graphs++;
   assert(4*R>=hom-p*q*q-p*p*q,"remove repeated rows/cols");
   assert((4*R+p*q*q+p*p*q)*p*p*q*q>=e**4,"rectangle lower");rectBoundTests++;
 }
 assert(patterns===22&&cycles===12&&doubleTriangle===10,"five projections");
 return {patterns,cycles,doubleTriangle,signTests,graphs,rectBoundTests};
}
if(typeof console!=="undefined")console.log(JSON.stringify(run(),null,2));
