// Pass 1013, finite controls for the boundary and buffer bookkeeping.
// Does not test the external asymptotic typical-arm theorem.
"use strict";
function run(){
 let graphs=0,bodyCases=0,negative=0,treeCases=0,pairChecks=0;
 function assert(b,s){if(!b)throw Error(s);}
 const n=5, all=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)all.push([i,j]);
 for(let mask=0;mask<1<<all.length;mask++){
   graphs++;const E=all.filter((_,i)=>mask>>i&1);
   for(let S=1;S<1<<n;S++)for(let U=1;U<1<<n;U++){
     if(S&U)continue;
     const us=Array.from({length:n},(_,i)=>i).filter(i=>U>>i&1);if(us.length<2)continue;
     for(let i=0;i<us.length;i++)for(let j=i+1;j<us.length;j++){
       const ports=(1<<us[i])|(1<<us[j]),interior=U&~ports;
       const full=E.every(([a,b])=>!((interior>>a&1)&&!(U>>b&1)||(interior>>b&1)&&!(U>>a&1)));
       const boundary=E.some(([a,b])=>(interior>>a&1)&&(S>>b&1)||(interior>>b&1)&&(S>>a&1));
       if(full){assert(!boundary,"full interior contacts cut");bodyCases++;}
       else if(boundary)negative++;
     }
   }
 }
 // Complete binary tree of 8 entrance leaves, with two private arm/body sites at each.
 const T=Array.from({length:14},(_,i)=>[i+1,Math.floor(i/2)]);
 const k=8,leaves=Array.from({length:k},(_,i)=>7+i),A=leaves.map((v,i)=>[v,15+2*i,16+2*i]);
 const E=T.concat(A.flatMap(([v,x,y])=>[[v,x],[x,y]])),N=31;
 const dist=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>i===j?0:Infinity));
 for(const [a,b] of E)dist[a][b]=dist[b][a]=1;
 for(let q=0;q<N;q++)for(let a=0;a<N;a++)for(let b=0;b<N;b++)dist[a][b]=Math.min(dist[a][b],dist[a][q]+dist[q][b]);
 function treePath(a,b){let L=[],R=[];while(a!==b){if(a>b){L.push(a);a=Math.floor((a-1)/2);}else{R.push(b);b=Math.floor((b-1)/2);}}return L.concat([a],R.reverse());}
 for(let a=0;a<N;a++)for(let b=a;b<N;b++)for(let radius=0;radius<=3;radius++){
   const U=new Set(Array.from({length:N},(_,i)=>i).filter(i=>Math.min(dist[a][i],dist[b][i])<=radius));
   const kept=A.map((z,i)=>z.every(v=>!U.has(v))?i:-1).filter(i=>i>=0);
   assert(k-kept.length<=U.size,"discard bound");
   let components=0;const classOf=new Map();
   for(let i=0;i<15;i++)if(!U.has(i)&&!classOf.has(i)){components++;let q=[i];classOf.set(i,components);for(let h=0;h<q.length;h++)for(const [a,b] of T){let v=a===q[h]?b:b===q[h]?a:-1;if(v>=0&&!U.has(v)&&!classOf.has(v)){classOf.set(v,components);q.push(v);}}}
   assert(components<=2*U.size+1,"tree component bound");
   for(let i=0;i<kept.length;i++)for(let j=i+1;j<kept.length;j++){
     const x=kept[i],y=kept[j];if(classOf.get(leaves[x])!==classOf.get(leaves[y]))continue;
     const support=new Set([...A[x],...A[y],...treePath(leaves[x],leaves[y])]);
     assert([...support].every(v=>!U.has(v)),"buffer support");pairChecks++;
   }
   // The sibling pair supports are disjoint, so deleting U hits at most |U|.
   let intact=0;for(let i=0;i<k;i+=2){const P=[...A[i],...A[i+1],...treePath(leaves[i],leaves[i+1])];if(P.every(v=>!U.has(v)))intact++;}
   assert(intact>=k/2-U.size,"disjoint pair survival");treeCases++;
 }
 return {graphs,bodyCases,negativeMissingIncidenceCases:negative,treeCases,pairChecks};
}
if(typeof console!=="undefined")console.log(JSON.stringify(run(),null,2));
