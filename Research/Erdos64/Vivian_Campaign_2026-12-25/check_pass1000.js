// Pass 1000: exact plain-run reset and forbidden-window arithmetic.
const assert=(x,s)=>{if(!x)throw Error(s)},next=x=>2**Math.ceil(Math.log2(x));
let runs=0,steps=0,crossings=0;
let seed=65537,rnd=n=>(seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n;
for(let gap of [2,8,40,150])for(let den of [4,10,20,100])for(let W of [1,3,10]){
 let p=16*gap*den+10000,l=Math.floor(p*(den-1)/den),r=0;
 for(let k=0;k<4000&&p>=16*gap*den;k++){
  p-=2;r++;if(r>=gap||rnd(9)===0){l=Math.floor(p*(den-1)/den);r=0}else l+=2;
  assert(2*den*l<=(2*den-1)*p,'bounded reset margin');steps++;
  let d=Math.max(1,Math.floor(p/(8*den))),u=l+W,T=next(d+l);
  if(T>d+u){assert(p+u>=T,'next window reached by maximum upper range');crossings++}
 }
 runs++;
}
console.log('Bounded reset traces '+runs+'; exact steps '+steps+'; initial-safe window tests '+crossings);
let audit=0;for(let p=1000;p<=20000;p+=137){
 let Q=next(0.6*p);assert(Q>=.6*p&&Q<=1.2*p+1e-8,'dyadic selection');
 let y=Math.floor(p/4),R=20;
 for(let b of [0,y])for(let a of [0,Math.max(0,y-R)]){let lo=(Q-b-a-R)/2,hi=(Q-b-a)/2;assert(lo>=.03*p-1&&hi<=.61*p,'reflected range');audit++}
}
console.log('Reflected-stop arithmetic checks '+audit);assert(steps&&crossings&&audit,'nonvacuity');console.log('All finite arithmetic controls passed; analytic inputs not certified.');
