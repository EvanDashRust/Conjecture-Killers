// Sparse-label covering: exact q=max_S(|N(S)|-4|S|), verify expectation inequalities.
const pc=x=>{let c=0;while(x){x&=x-1;c++}return c};
let graphs=0,thresholds=0,viol=0,maxRatio=0;
function cover(rows,v){let b=rows.length,full=(1<<b)-1,q=0,nbr=Array(1<<b).fill(0);
 for(let s=1;s<=full;s++){let bit=s&-s,i=31-Math.clz32(bit);nbr[s]=nbr[s^bit]|rows[i];q=Math.max(q,pc(nbr[s])-4*pc(s))}
 for(let D=1;D<=b+2;D++){let Z=0;for(let j=0;j<v;j++)if(rows.filter(r=>r>>j&1).length>=D)Z|=1<<j;
   // Exact rational-friendly weaker integer high-label bound: |Z| <= 2(4b/D+q).
   if(pc(Z)*D>8*b+2*D*q)throw Error('high degree cover');
   let bad=rows.filter(r=>pc(r&~Z)>=5).length;
   // From p=1/(10D), 5*(1-1/20)-4=3/4; bad <= (40/3)Dq.
   if(3*bad>40*D*q)throw Error('bad component estimate');
   thresholds++;
 }graphs++;
}
for(let mask=0;mask<(1<<18);mask++){let rows=[mask&63,(mask>>6)&63,(mask>>12)&63];cover(rows,6)}
let seed=0x617e;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
for(let i=0;i<4000;i++){let b=3+rand(9),v=6+rand(10),rows=[];for(let j=0;j<b;j++){let z=0;for(let x=0;x<v;x++)if(rand(4)===0)z|=1<<x;rows.push(z)}cover(rows,v)}
console.log(JSON.stringify({graphs,thresholds}));
// Check the diameter and gcd estimates of the dense-ear generalization on actual disjoint substitutions.
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);let trials=0,assignments=0;
for(let iter=0;iter<10000;iter++){let n=12+rand(49),m=1+rand(n-1),positions=[];while(positions.length<m){let x=rand(n);if(!positions.includes(x))positions.push(x)}
 let ears=[];for(let x of positions){let y=rand(n);while(y===x)y=rand(n);let span=Math.abs(x-y);if(span<=1)continue;let cap=2+rand(span-1),R=new Set([cap,1+rand(cap-1)]);for(let q=1;q<=cap;q++)if(rand(4)===0)R.add(q);if(4*R.size<cap)continue;ears.push({x,lo:Math.min(x,y),hi:Math.max(x,y),R:[...R],cap,span})}
 if(!ears.length)continue;
 ears.sort((a,b)=>b.span-a.span);let kept=[],W=0;
 for(let e of ears)if(!kept.some(f=>!(e.hi<f.lo||f.hi<e.lo))){kept.push(e);W+=e.span-Math.min(...e.R)}
 // c=1/4; span disjoint greedily gives at least |records|/64 savings.
 if(64*W<ears.length)throw Error('diameter charge');
 let g=0;for(let e of ears)for(let r of e.R)g=gcd(g,e.span-r);if(!g||g>8)throw Error('divided width bound');
 assignments+=ears.length;trials++;
}
console.log(JSON.stringify({trials,assignments}));

// Greedy disjoint five-foot groups give an even sharper sparse cover when the same
// union inequality holds for every subfamily, as in the existing tree count.
let greedyTests=0;let seed2=0x617bf;function rr(n){seed2=(Math.imul(seed2,1103515245)+12345)>>>0;return seed2%n}
for(let i=0;i<10000;i++){let b=2+rr(10),v=6+rr(12),rows=[];for(let j=0;j<b;j++){let a=0;for(let x=0;x<v;x++)if(rr(5)<2)a|=1<<x;rows.push(a)}let q=0;
 for(let s=1;s<(1<<b);s++){let z=0;for(let j=0;j<b;j++)if(s>>j&1)z|=rows[j];q=Math.max(q,pc(z)-4*pc(s))}
 let S=0,g=0;for(;;){let u=rows.findIndex(r=>pc(r&~S)>=5);if(u<0)break;let a=rows[u]&~S;for(let j=0;j<5;j++){let z=a&-a;S|=z;a^=z}g++}
 if(g>q||pc(S)!==5*g||rows.some(r=>pc(r&~S)>4))throw Error('five-foot cover');greedyTests++}
console.log(JSON.stringify({greedyTests}));
