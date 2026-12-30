// Variable-mesh signed seed controls, full finite sumsets in all cases.
let state=594771;function rnd(n){state=(Math.imul(state,1664525)+1013904223)>>>0;return state%n;}function ck(x,m){if(!x)throw Error(m);}
function uniq(a){return [...new Set(a)].sort((a,b)=>a-b);}
function sum(A,B){return uniq(A.flatMap(a=>B.map(b=>a+b)));}
function mixed(A){return A.some(x=>x%2===0)&&A.some(x=>x%2===1);}
let total=0,nonempty=0,checked=0,regular=0,general=0,noMixed=0;
for(let mode=0;mode<2;mode++)for(let tr=0;tr<1000;tr++){
 let Q=3+rnd(9),G=Q+rnd(6),m=2*G+2*Q+3+rnd(8),V=[],tuples=[];
 let candidates=[];
 for(let w=-(Q-1);w<=Q-1;w++)for(let c=1;c<=Q;c++)for(let d=1;d<=Q;d++){
  let a=c+w,b=d+2-w;if(a>=1&&a<=Q&&b>=1&&b<=Q)candidates.push({a,b,c,d,w});
 }
 const forceMono=tr%9===0,opts=forceMono?candidates.filter(z=>new Set([z.a,z.b,z.c,z.d].map(x=>x%2)).size===1):candidates;for(let j=0;j<m;j++){let z=opts[rnd(opts.length)];tuples.push(z);V.push(uniq([z.a,z.b,z.c,z.d]));}
 for(let j=0,n=2+rnd(4);j<n;j++){
  let lo=1+rnd(5),hi=lo+10*G+rnd(15*G),S=[lo];
  if(forceMono){while(S.at(-1)+2<=hi)S.push(Math.min(S.at(-1)+2*(1+rnd(Math.floor(G/2))),hi-((hi-lo)%2)));}else if(mode===0){while(S.at(-1)<hi)S.push(Math.min(hi,S.at(-1)+1+rnd(G)));}
  else if(rnd(2)===0){while(S.at(-1)+2<=hi)S.push(Math.min(S.at(-1)+2*(1+rnd(Math.floor(G/2))),hi-((hi-lo)%2)));}
  else {S=[];for(let p=0;p<2;p++){let start=lo+((lo%2===p)?0:1),end=hi-((hi%2===p)?0:1);S.push(start);let x=start;
   while(x<end){x=Math.min(end,x+2*(1+rnd(Math.floor(G/2))));S.push(x);}}}
  V.push(uniq(S));
 }
 let pivot=V.findIndex(mixed),bucket=new Map();
 for(let j=0;j<m;j++)if(j!==pivot){let w=tuples[j].w;if(!bucket.has(w))bucket.set(w,[]);bucket.get(w).push(j);}
 let pairs=[];for(let list of bucket.values())for(let j=0;j+1<list.length;j+=2)pairs.push([list[j],list[j+1]]);
 ck(pairs.length>=G,"pair count");pairs=pairs.slice(0,G);let skip=new Set(pairs.flat()),loSeed=0,loss=0;
 for(let [i,j] of pairs){const A=tuples[i],B=tuples[j];ck(A.a+B.b-A.c-B.d===2,"switch");loSeed+=A.c+B.d;for(let u of [i,j])loss+=V[u].at(-1)-V[u][0];}
 let seedMenu=Array.from({length:G+1},(_,i)=>loSeed+2*i),D=V.reduce((x,y)=>x+y[0],0),P=V.reduce((x,y)=>x+y.at(-1),0),all=V.reduce(sum,[0]),E;
 if(pivot<0){noMixed++;E=loss;}else if(mode===0){E=loss+V[pivot].at(-1)-V[pivot][0];}
 else E=loss+G;
 let restr=seedMenu; for(let i=0;i<V.length;i++)if(!skip.has(i)){let A=V[i];if(i===pivot&&mode===0){let t=A.findIndex((x,j)=>j+1<A.length&&x%2!==A[j+1]%2);ck(t>=0,"mixed pair");A=A.slice(t,t+2);}restr=sum(restr,A);} let attainedEven=all.some(a=>a%2===0),inBand=0;
 if(attainedEven){let set=new Set(restr);for(let x=D+E+((D+E)%2);x<=P-E;x+=2){ck(set.has(x),"even interval gap");inBand++;}}
 if(inBand)nonempty++;checked+=inBand;
 if(mode===0)general++;else regular++;total++;
}
console.log(JSON.stringify({total,nonempty,checked,general,regular,noMixed}));