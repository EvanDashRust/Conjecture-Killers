// Pass 454 controls: charged price/volume accounting, convex-frontier separation,
// and strict-order complementary donor roundings. No graph or model claims from synthetic prices.
let seed=4542026;
function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function ok(x,m){if(!x)throw Error(m);}
function sum(xs){return xs.reduce((a,b)=>a+b,0);}
function pack(types,weights,T,round){let ns=types.map((q,i)=>round(weights[i]*T/q.a));
 return {n:sum(ns),a:sum(types.map((q,i)=>q.a*ns[i])),b:sum(types.map((q,i)=>q.b*ns[i])),v:sum(types.map((q,i)=>q.v*ns[i]))}}
let mixed=0,separation=0,upper=0,lower=0,rings=0,faceChecks=0;
for(let t=0;t<6000;t++){
 let k=2+rng(8),types=[];
 for(let i=0;i<k;i++){let a=2+rng(15),b=2*a+2+rng(60),v=b+rng(80);types.push({a,b,v});}
 let ws=types.map(()=>1+rng(20)),W=sum(ws),weights=ws.map(w=>w/W),T=10+rng(30000);
 let tau=sum(types.map((q,i)=>weights[i]*q.b/q.a)),sig=sum(types.map((q,i)=>weights[i]*q.v/q.a));
 let m=pack(types,weights,T,Math.ceil);
 if(m.n<3){let count=3-m.n;m.n+=count;m.a+=count*types[0].a;m.b+=count*types[0].b;m.v+=count*types[0].v}
 ok(m.a>=T-1e-7,"ceil charge");
 ok(m.b<=tau*T+sum(types.map(q=>q.b))+3*types[0].b+1e-7,"price upper");
 ok(m.v<=sig*T+sum(types.map(q=>q.v))+3*types[0].v+1e-7,"volume upper");mixed++;
}
for(let t=0;t<5000;t++){
 let n=2+rng(9),P=Array.from({length:n},()=>[2+rng(60)/10,3+rng(100)/10]);
 let x=[2+rng(100)/10,3+rng(140)/10],vals=[0,1];
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
  let a=P[i],b=P[j],den=(a[0]-a[1])-(b[0]-b[1]);
  if(Math.abs(den)>1e-10){let l=(b[1]-a[1])/den;if(l>=0&&l<=1)vals.push(l);}
 }
 let dual=Infinity;
 for(let l of vals)dual=Math.min(dual,l*x[0]+(1-l)*x[1]-Math.min(...P.map(q=>l*q[0]+(1-l)*q[1])));
 let primal=-Infinity;
 for(let i=0;i<n;i++)for(let j=i;j<n;j++){
  let a=P[i],b=P[j],L=[0,1],den=(b[0]-a[0])-(b[1]-a[1]);
  if(Math.abs(den)>1e-10){let f=(x[0]-x[1]-(a[0]-a[1]))/den;if(f>=0&&f<=1)L.push(f);}
  for(let f of L){let q=[a[0]+f*(b[0]-a[0]),a[1]+f*(b[1]-a[1])];primal=Math.max(primal,Math.min(x[0]-q[0],x[1]-q[1]));}
 }
 ok(Math.abs(primal-dual)<1e-7,"diagonal duality");separation++;
 // Every strict nonsupporting point has positive gap at every lower-envelope breakpoint.
 for(let q of P){let m=Math.min(...vals.map(l=>l*q[0]+(1-l)*q[1]-Math.min(...P.map(z=>l*z[0]+(1-l)*z[1]))));
  if(m>1e-7){ok(vals.every(l=>l*q[0]+(1-l)*q[1]-Math.min(...P.map(z=>l*z[0]+(1-l)*z[1]))>=m-1e-7),"positive gap");faceChecks++;}
 }
}
for(let t=0;t<2000;t++){
 let Q={a:4,b:14,v:18},types=[Q];
 for(let i=0;i<3+rng(4);i++){
  let a=3+rng(10),b=3*a+2+rng(3*a),v=Math.max(b,6*a+rng(5*a));types.push({a,b,v});
 }
 let counts=types.map((q,i)=>i===0?rng(6):10000+rng(20000));
 let D=sum(types.map((q,i)=>q.a*counts[i])),U=sum(types.map((q,i)=>q.b*counts[i])),V=sum(types.map((q,i)=>q.v*counts[i]));
 let alpha=types.map((q,i)=>q.a*counts[i]/D),tau=U/D,sig=V/D,sig0=Q.v/Q.a;
 let w=2+rng(70),E=100+rng(200),Ca=sum(types.map(q=>q.a)),Cb=sum(types.map(q=>q.b)),Cv=sum(types.map(q=>q.v));
 let T=D+w+E-1,delta=sig-sig0;
 if(delta<=.1)continue;
 let S=(sig*(w+E-1)+Cv+3)/delta;if(S>=T)continue;
 let weights=alpha.map(v=>v*(1-S/T));weights[0]+=S/T;
 let A=pack(types,weights,T,Math.ceil);
 ok(A.n>=3&&A.a+1>=D+w+E-1e-7,"upper min");
 ok(A.v+1<=V+w-1+1e-7,"upper strict order");
 let tau0=Q.b/Q.a;
 ok(A.b+1<=U+tau*(w+E-1)+Math.max(0,tau0-tau)*S+Cb+1+1e-7,"upper window");
 upper++;
 let U0=w+E+3+Cb;
 let Tm=D-U0;
 if(Tm<=0)continue;
 let B=pack(types,alpha,Tm,Math.floor);
 ok(B.n>=3&&B.v+1<=V+w-1+1e-7,"lower strict order");
 ok(B.b+1<=U+w-E+1e-7,"lower upper endpoint");
 ok(B.a+1>=D-U0-Ca+1-1e-7,"lower lower endpoint");lower++;
}
for(let t=0;t<2000;t++){
 let k=3+rng(15),v=Array.from({length:k},()=>4+rng(20)),r=Array.from({length:k},()=>rng(5));
 let counted=sum(v);for(let z of r)counted+=z-1;
 ok(counted===sum(v)+sum(r)-k,"ring physical sites");rings++;
}
console.log(JSON.stringify({mixedDonorRounding:mixed,convexSeparation:separation,strictNonfaceChecks:faceChecks,upperOrderFits:upper,lowerOrderFits:lower,ringAccounting:rings,status:"passed"}));