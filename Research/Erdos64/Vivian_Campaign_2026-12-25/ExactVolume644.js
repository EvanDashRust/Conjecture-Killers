// Pass 644 companion weighted-depth and collective transfer arithmetic controls.
const ck=(b,m)=>{if(!b)throw Error(m)};
let seed=644;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
const pow2=x=>x>0&&Number.isInteger(Math.log2(x));
const U=()=>({N:0,d:1,kind:"u",Q:[]});
function S(d,depth){
 let children=[],rem=d;
 while(rem>0){
   let l=1+rnd(rem);
   if(l===d)l=d-1; if(l<1)l=1;
   if(depth>0&&l>=3&&!pow2(l)&&rnd(3)!==0)children.push(P(l,depth-1));
   else for(let i=0;i<l;i++)children.push(U());
   rem-=l;
 }
 if(children.length===1)return children[0];
 let N=children.reduce((a,c)=>a+c.N,0)+children.length-1,Q=[];
 for(let i=0;i<children.length;i++){
   if(i)Q.push([children[i-1].kind==="u"&&children[i].kind==="u",0]);
   Q.push(...children[i].Q);
 }return{N,d,kind:"s",Q};
}
function P(d,depth){
 const children=Array.from({length:2+rnd(3)},()=>S(d,depth));
 let c=children.reduce((x,y)=>x.N<=y.N?x:y);
 return{N:children.reduce((a,b)=>a+b.N,0),d,kind:"p",Q:c.Q.map(([low,dep])=>[low,dep+1])};
}
function chk(N,D,Q){
 let lows=Q.filter(v=>v[0]),q=lows.length,hi=D-q;
 ck(Q.length===D,"path length");
 ck(Q.reduce((s,[l,t])=>s+2**t,0)<=N,"weighted order bound");
 ck(lows.reduce((s,[l,t])=>s+t,0)>=hi,"depth charge");
 ck(N>=2*D-q,"linear order loss");
 if(D){ck(q>0,"low site");const t=hi/q,f=Math.floor(t);
   ck(N+1e-8>=hi+q*2**f*(1+t-f),"discrete relative entropy");}
 return q;
}
let cores=0,aggregates=0,maxN=0,maxDep=0;
for(let i=0;i<1500;i++){
 let N=0,D=0,Q=[];
 for(let j=0;j<8;j++){
   const d=2+rnd(36),depth=rnd(6),a=(d>=3&&!pow2(d)&&rnd(2))?P(d,depth):S(d,depth);
   chk(a.N,a.d-1,a.Q);N+=a.N;D+=a.d-1;Q.push(...a.Q);
   maxN=Math.max(maxN,a.N);maxDep=Math.max(maxDep,...a.Q.map(x=>x[1]));cores++;
 }
 chk(N,D,Q);aggregates++;
}
let intervalSystems=0,retentionSystems=0;
for(let k=0;k<10000;k++){
 let n=10+rnd(100),starts=[],A=[];
 for(let x=0;x<n;x++)if(rnd(3)===0){let y=rnd(n);if(y===x)continue;A.push({a:Math.min(x,y),b:Math.max(x,y),x});}
 let kept=[];A.sort((a,b)=>(b.b-b.a)-(a.b-a.a));
 for(const v of A)if(kept.every(w=>v.b<w.a||w.b<v.a))kept.push(v);
 ck(A.length<=4*kept.reduce((s,v)=>s+v.b-v.a,0),"greedy span count");
 intervalSystems++;
 // Each source interval survives; each target is skipped by at most one different interval.
 let m=1+rnd(8),source=rnd(m),target=rnd(m+1);if(target===source)target=m;
 let ok=0;
 for(let mask=0;mask<2**m;mask++)if((mask&(1<<source))&&(target===m||!(mask&(1<<target))))ok++;
 ck(ok>=2**m/4,"local target retention");
 // Dense source survives if its own owner and a distinct covering interval (if any) are unchosen.
 let own=rnd(m+1),cover=rnd(m+1),keep=0;
 for(let mask=0;mask<2**m;mask++)if((own===m||!(mask&(1<<own)))&&(cover===m||!(mask&(1<<cover))))keep++;
 ck(keep>=2**m/4,"dense reference retention");retentionSystems++;
}
console.log(JSON.stringify({cores,aggregates,maxN,maxDep,intervalSystems,retentionSystems}));
