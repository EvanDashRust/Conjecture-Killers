// Pass 996: exact prefix, plain-run, top-tail and order ledgers.
// Short-deletion, cheap visit and marked-cap theorems are separate inputs.
const assert=(x,s)=>{if(!x)throw Error(s)};
let cases=0;
let seed=1234567,rnd=n=>(seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n;
for(let m of [10000,50000,100000,200000,1000000])for(let z=1;z<=20;z++){
 let s=Math.max(3,Math.floor(Math.log2(m))),T=s;let seq=Array.from({length:Math.ceil(m/3)},()=>({plain:true,c:2}));for(let j=0;j<T;j++){let t=rnd(seq.length);seq[t]={plain:false,c:1+rnd(s)}}
 let cost=0,best=0,cur=0,nonplain=0,plain=0;
 for(let a of seq){if(cost+a.c>m/4)break;cost+=a.c;if(a.plain){plain++;cur++;best=Math.max(best,cur)}else{nonplain+=a.c;cur=0}}
 assert(cost>m/4-s-1&&cost<=m/4,'prefix reach');
 assert(nonplain<=T*s,'nonplain budget');
 assert(plain*2+nonplain===cost,'exact payment');
 assert(best>=Math.ceil(plain/(T+1)),'long plain run');cases++;
}
let drop=0,tail=0;
for(let m=10000;m<=100000;m+=1000)for(let L=0;L<100;L+=10)for(let s=1;s<=50;s+=5){
 const f=Math.floor(m/4)+s, W=3;
 for(let p of [m-f-L+W,m-f-L+W+1,m-f]){
   if(p+f>m-L+W&&p+f<=m){assert(p>m-L-f&&p>=m/2,'large selected body');assert(p-(m-L-f)<=L,'inherited top loss');tail++}
 }
 for(let l of [Math.floor(m/50),Math.floor(m/10),Math.floor(m/4)])if(l>=416){let S=2**Math.floor(Math.log2(l/32));assert(S<=l/32&&S>l/64,'dyadic cutoff');assert((l-8*S-6)/14>=l/20,'many costly opposing branches');drop++}
}
console.log('Actual-prefix synthetic ledgers '+cases+'; dyadic plain-run counts '+drop+'; inherited-tail checks '+tail);
assert(cases&&drop&&tail,'nonvacuity');
console.log('All finite arithmetic controls passed; guarded asymptotic inputs not certified.');
