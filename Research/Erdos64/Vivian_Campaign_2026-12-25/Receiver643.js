// Pass 643: authored arithmetic controls.
const check=(z,msg)=>{if(!z)throw Error(msg)};
let images=0,intervals=0,bands=0;
for(let D=1;D<=25;D++){
 const T=2**Math.ceil(Math.log2(2*D+1));
 const P=[];for(let p=1;p<=D;p*=2)P.push(p);
 for(let x=0;x<=40;x++)for(let y=x;y<=40;y++)for(let p of P)for(let q of P){
  if(x===y&&p===q)continue;
  const I=[x+p,x-p+T],J=[y+q,y-q+T],S=new Set([...I,...J]);
  check(I[0]!==I[1]&&J[0]!==J[1],"owner internal");
  check(S.size>=3,"two offerings need three images");
  if(x===y)check(S.size===4,"same start different powers");
  if(S.size===3){
   const u=p+q+Math.abs(x-y);
   check(u<=T&&Number.isInteger(Math.log2(u)),"collision power");
  }
  images++;
 }
}
let seed=643;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
for(let k=0;k<30000;k++){
 const n=100+rnd(600),L=rnd(60),U=1+rnd(100),a=rnd(n),b=a+rnd(U+1);
 let as=new Set,actual=0;
 for(let i=0;i<n;i++){if(rnd(3)===0)continue;const q=Math.max(0,Math.min(n-1,i+rnd(2*L+1)-L));
  if(q>=a-U&&q<=b+U){as.add(i);actual++;}
 }
 check(actual===as.size&&actual<=b-a+2*U+2*L+1,"one enlarged interval");
 intervals++;
}
for(let k=12;k<=24;k++){
 const B=2**k,R=B*B+B/8-B/128-2,H=B/128;
 const low= B/32-3, hi=17*B/64-3;
 check(B/4-6+12>B/4&&hi-3+B/32<B/2,"internal mixed");
 check(B/4-3+15>B/4&&hi+low+24+2*H<B/2,"external mixed");
 check(2*(B/4-3)+7>B/2&&2*hi+24+2*H<B,"external two high");
 check(B/4-3-2*H>0&&2*hi+24+2*H<B,"cross-bin residue");
 const loRes=B/8-4*H,hiRes=B/8+H+4*H+2*hi+24;
 check(loRes>2&&hiRes<B&&R>2*B,"closure residue");
 check(B*B/4+(R-(3*B*B/4+H))>B,"closure lower length");
 let first=12,last=12;while(2*last+6<=B/32){last*=2;}last/=2;
 check(first<=last&&2*last+6<=B/32&&2*last+6>B/64,"low bands");
 bands++;
}
console.log(JSON.stringify({images,intervals,bands}));
