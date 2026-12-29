// Pass 468: independent controls for absolute suffix loss, reflection geometry,
// local coloring triple count, and span-adaptive rate arithmetic.
function assert(x,m){if(!x)throw Error(m)}
function pop(x){let n=0;while(x){x&=x-1;n++}return n}
let prefixChecks=0,suffixChecks=0,unflaggedChecks=0,bandPairs=0,bandPoints=0,colorings=0,triples=0,clusterChecks=0,rateChecks=0;
for(let r=1;r<=15;r++)for(let mask=(1<<(r-1));mask<(1<<r);mask++){
 let max=0,first=0;
 for(let u=1;u<=r;u++){const ex=2*pop(mask&((1<<u)-1))-u;if(ex>max){max=ex;first=u}}
 for(let L=1;L<=5;L++){
  prefixChecks++;
  if(max>=L){
   assert(first>=L&&(mask>>(first-1)&1),"first maximizing prefix");
   for(let v=0;v<first;v++){
    const n=pop(mask&(((1<<first)-1)^((1<<v)-1)));
    assert(2*n>first-v,"strict suffix");suffixChecks++;
   }
  }else if(pop(mask)>=r/2-L){
   for(let v=0;v<r;v++){
    const n=pop(mask&(((1<<r)-1)^((1<<v)-1)));
    assert(n>=(r-v)/2-2*L,"absolute suffix error");unflaggedChecks++;
   }
  }
 }
}
for(const t of [16,32,64,128])for(const h of [4,8,12,16]){
 if(h>=t/2)continue;
 for(let mode=0;mode<2;mode++){
  const P=mode?2*t:t,margin=mode?h+1:1,lo=mode?2*t-h+1:t,hi=mode?2*t-1:2*t-h;
  const W=mode?Math.floor(t/4):Math.floor(h/4);
  for(let ri=lo;ri<=hi;ri++)for(let rk=lo;rk<=hi;rk++)for(let d=1;d<=W;d++){
   const Lb=1,Ub=ri,Lc=2*P-rk-d,Uc=2*P-1-d;
   assert(Math.max(Lb,Lc)===Lc&&Math.min(Ub,Uc)===Ub,"overlap suffix geometry");
   for(let x=margin;x<=d-margin;x++){
    assert(P-x>=Lc&&P-x<=Ub,"reflection interior point");bandPoints++;
   }
   bandPairs++;
  }
 }
}
// Every triple in a sufficiently tight center cluster creates a same-color pair
// at one of the three midpoint reflections. Count exceptions literally.
for(let w=5;w<=13;w++)for(let mask=0;mask<1<<w;mask++){
 colorings++;
 const bit=i=>mask>>i&1,ex=Array(w).fill(0);
 for(let r=0;r<w;r++)for(let d=1;r-d>=0&&r+d<w;d++)if(bit(r-d)===bit(r+d))ex[r]++;
 for(let r=0;r<w;r++)for(let s=r+1;s<w;s++)for(let t=s+1;t<w;t++){
  const a=r+s-t,b=s+t-r,c=t+r-s;
  if(Math.min(a,b,c)<0||Math.max(a,b,c)>=w)continue;
  assert(bit(a)===bit(c)||bit(a)===bit(b)||bit(b)===bit(c),"binary triple conflict");triples++;
 }
 for(let A=0;A<=3;A++){
  // Use only centers with a real guard so the reflection arguments remain
  // inside the coloring interval in a middle-centered cluster.
  const centers=[];for(let i=1;i<w-1;i++)if(ex[i]<=A)centers.push(i);
  const m=centers.length;
  assert(m<=12*(Math.sqrt(w*(A+1))+1),"finite cluster bound");clusterChecks++;
 }
}
let seed=744031;
function rnd(m){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return(seed>>>8)%m}
let maxNorm=0;
for(let j=0;j<10000;j++){
 const L=2**(1+rnd(16)),n=L*2**(6+rnd(16)),t=L*2**(6+rnd(20)),T=1+rnd(12),s=T*n;
 const h=Math.ceil(Math.sqrt(L*Math.min(n,t))),eta=(L/Math.min(n,t))**0.25;
 const b1=(Math.ceil(4*s/h)+1)*(Math.sqrt(h*(L+1))+1);
 const b2=(Math.ceil(4*s/t)+1)*(Math.sqrt(Math.min(t,s)*(h+L+1))+h+1);
 const norm=(b1+b2)/(T*n*eta);maxNorm=Math.max(maxNorm,norm);assert(norm<100,"span-adaptive rate");rateChecks++;
}
console.log(JSON.stringify({prefixChecks,suffixChecks,unflaggedChecks,bandPairs,bandPoints,colorings,triples,clusterChecks,rateChecks,maxNorm},null,2));
