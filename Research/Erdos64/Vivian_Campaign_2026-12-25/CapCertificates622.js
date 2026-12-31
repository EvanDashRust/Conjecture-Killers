// Pass 622: literal arithmetic tests for unique complementary prices,
// near-double interval alignment, packing and serial excess.
let seed=0x622ba57;
function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function power(v){return v>=4&&(v&(v-1))===0}
function cert(a){return a.filter(x=>a.some(y=>power(x+y)))}
let rows=0,images=0,extra=0;
for(let it=0;it<16000;it++){
 let n=3+rand(14),x=[],menus=[],p=0;
 for(let i=0;i<n;i++){if(i)p+=2+rand(3);x.push(p);let cand=[];
   for(let q=1;q<=4;q++)cand.push(4<<rand(5));for(let j=0;j<6;j++)cand.push(1+rand(64));
   let a=[...new Set(cand)].filter(y=>menus.every((b,j)=>b.every(z=>!power(z+y+x[i]-x[j]))));
   a=a.filter(()=>rand(4)!==0);menus.push(a);
 }
 let H=64,S=256,im=new Set;
 for(let i=0;i<n;i++){let c=cert(menus[i]);for(let a of c){for(let y of [x[i]+a,x[i]-a+S]){if(im.has(y))throw Error("certified image collision");im.add(y);images++}}extra+=Math.max(0,c.length-1)}
 rows++;
}
console.log({rows,images,extra});
let align=0,fits=0;
for(let t=1;t<=30;t++)for(let a=3;a<=160;a++)for(let b=Math.max(a,2*a-t);b<=2*a+5;b++){
 let C=cert(Array.from({length:b-a+1},(_,i)=>i+a));if(C.length>1)continue;let Q=2**Math.floor(Math.log2(a));if(2*(a-Q)>t)throw Error("alignment");if(Q>=2*t){if(a>Q+t||b<2*Q-t)throw Error("common interval");fits++}align++
}
console.log({align,fits});
let sep=0;for(let t=1;t<=32;t++)for(let i=2;i<=12;i++)for(let j=i;j<=12;j++){
 let a=2**i,b=2**j;if(a<4*t)continue;
 for(let d=2*t;d<=b/4;d++){
  let lo=a+b+2*t+d,hi=2*(a+b)-2*t+d,target=a===b?4*a:2*b;
  if(target<lo||target>hi||!power(target))throw Error("span power");sep++
 }
}
console.log({sep});
let split=0;for(let p=4;p<=256;p++){let Q=2**Math.floor(Math.log2(p));for(let a=0;a<=p;a++)for(let b=a;b<=p;b++){
 if(a<=Q){let z=Math.min(b,Q);if(Q-z<0||Q-a>p)throw Error("left reflect")}
 if(b>=Q){let z=Math.max(a,Q);if(2*Q-b<0||2*Q-z>p)throw Error("right reflect")}split++
}}
console.log({split});
let serial=0;for(let k=1;k<=60;k++)for(let bridges=0;bridges<=k+1;bridges++){
 let l=0,u=0;for(let i=0;i<k;i++){let d=1+rand(80);l+=d;u+=2*d+1+rand(6)}l+=bridges;u+=bridges;if(u-2*l< -1)throw Error("serial excess");serial++
}
console.log({serial});