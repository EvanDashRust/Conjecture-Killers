// Pass 995: bounded rich-slot lateness arithmetic and fixed cap.
const assert=(x,s)=>{if(!x)throw Error(s)};
let a=0,b=0;
for(let Q=10;Q<=200;Q++)for(let H=1;H<=20;H++)for(let p=1;p<=H;p++)for(let l=1;l<=p;l++)for(let f=0;f<=220;f+=3){
 if(f+l<=Q)continue;for(let t of [1,p]){assert(f+t>Q-H,'late actual route');a++}
 if(f<=Q-H)assert(false,'two old labels contradict fixed interval');
}
for(let W=1;W<=10;W++)for(let K=2;K<=40;K++)for(let k=0;k<W;k++){assert(k*K+k+1<=(W-1)*K+W,'unrich slot max');b++}
console.log('Late moderate-slot price checks '+a+'; fixed unrich cap checks '+b);
// Counting exceptional labels: an actual skeleton of n sites with r
// rich slots, two possible enormous slots and coefficient M, is covered
// by at most 2+2r distinct marked sites, not repeated contact multiplicity.
let c=0;for(let M=1;M<=50;M++)for(let n=4;n<=400;n++){let r=Math.max(0,Math.ceil((n-2*M)/(2*M)));assert(n<=2*M*(1+r),'marked order arithmetic');assert(Math.max(0,r-2)>=n/(2*M)-3-1e-12,'moderate count');c++}
console.log('Marked-order count checks '+c);assert(a&&b&&c,'nonvacuity');console.log('All controls passed; actual marked and skeleton theorems remain explicit inputs.');
