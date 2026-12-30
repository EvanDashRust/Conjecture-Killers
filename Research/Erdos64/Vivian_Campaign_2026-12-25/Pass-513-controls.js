// Pass 513 independent finite arithmetic controls. Synthetic integer menus and
// metric fixtures are not graph realizations or a proof of any inherited lemma.
let seed=0x31f534aa; function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function check(x,msg){if(!x)throw Error(msg)}
function normalize(x){return [...new Set(x)].sort((a,b)=>a-b)}
function plus(A,B){let s=new Set();for(let a of A)for(let b of B)s.add(a+b);return [...s].sort((a,b)=>a-b)}
function sums(xs){return xs.reduce(plus,[0])}
function ext(xs){return [xs[0],xs[xs.length-1]]}
function runs(xs){let a=xs[0],b=a,R=[];for(let x of xs.slice(1)){if(x===b+1)b=x;else {R.push([a,b]);a=b=x}}R.push([a,b]);return R}
function excess(xs){return Math.max(...runs(xs).map(([a,b])=>b-2*a))}
function raw(type){
 let a,b,X;
 if(type===0){a=1+rnd(12);b=3*a+6+rnd(8);X=[a,a+1,b];for(let j=0;j<5;j++)X.push(a+rnd(b-a+1))}
 else if(type===1){a=12+rnd(9);b=4*a+25;X=Array.from({length:b-a+1},(_,i)=>a+i)}
 else {a=8+rnd(20);b=10*a+23+rnd(13);X=type===2?[a,a+1,b]:[a,a+1,...Array.from({length:Math.floor(b/2)},(_,i)=>b-Math.floor(b/2)+1+i)]}
 X=normalize(X);check(X[0]===a&&X.at(-1)===b,"extrema");check(8*(b-2*a-1)>=b,"charged margin");return X
}
const R=8,J=64,g=1/8;
let chainTotal=0,negative=0,threshold=0,rawFailures=0;
for(let test=0;test<1800;test++){
 let k=1+rnd(5),B=1+rnd(3),u=rnd(k+B+1),sets=Array.from({length:k},()=>raw(test%3===0?2:rnd(4)));
 if(test%3===0)u=k+B;
 let small=[],mod=[],high=[];
 for(let A of sets){let [a,b]=ext(A);if(b<=J)small.push(A);else if(b<=R*a){check(excess(A)>=a/4&&a>=8,"bounded ratio");mod.push(A)}else high.push(A)}
 let S=sums(small),loss=S.at(-1)-S[0]-Math.max(...runs(S).map(([a,b])=>b-a));
 let sum=sums(sets).map(x=>x+u),E=excess(sum),h=-E;
 let good=[...small,...mod].reduce((r,A)=>r+A[0],0),
     D=high.reduce((r,A)=>r+Math.max(0,1-excess(A)),0),
     Dmin=high.filter(A=>excess(A)<=0).reduce((r,A)=>r+A[0],0),
     Hmin=high.reduce((r,A)=>r+A[0],0);
 check(E+1e-9>=g*good-2*loss-B-D,"raw charged deficit");
 check(E+1e-9>=g*good-2*loss-B-2*Hmin,"fixed minima");
 check(D<=2*Dmin,"deficit to true minima");
 chainTotal++;
 if(h>0){negative++;check(D+1e-9>=h+g*good-2*loss-B,"deficit localization");if(2*loss+B<=h/4){threshold++;check(D>=3*h/4,"large deficit");check(Dmin>=3*h/8,"true minimum mass");rawFailures+=high.filter(A=>excess(A)<=0).length}}
}
// Monotone-in-s exact cutoff, checked at a wide assortment of integer scales.
let cutoff=0;
for(let e=50;e<130;e++){let s=(1n<<BigInt(e))+BigInt(rnd(100000));
 let lg=x=>BigInt((x-1n).toString(2).length);
 let L=1n+lg(s+1n),j=s/((1n<<42n)*L);
 if(j>=1n){let H=(1n<<38n)*j*(1n+lg(j+1n));check(2n*H+1n<=s/4n,"cutoff");cutoff++}
}
// Dirty line metric: all noncenter vertices marked or exceptional, so |X|<=C b
// for every induced X on the line, C=2. This checks the ball charge independent
// of the synthetic raw menu sumset inputs.
let ballCount=0,rawCount=0,smallBranch=0,largeBranch=0;
for(let test=0;test<500;test++){
 const C=2,bank=2+rnd(4),e=Array.from({length:bank},()=>128+rnd(240));
 const centers=[e[0]+10];for(let i=1;i<bank;i++)centers.push(centers[i-1]+e[i-1]+e[i]+5);
 let n=centers.at(-1)+e.at(-1)+10, used=new Set();
 for(let i=0;i<bank;i++){
   let E=e[i],r=Math.floor(E/4),bad=0,z=0,Tmin=0,D=0,insideMass=0,count=0;
   const Jsmall=20,Rsmall=8,thresholdMin=test%2?10000:1;
   let smallM=0,largeM=0,smallN=0,smallVol=0;
   for(let x=centers[i]-r;x<=centers[i]+r;x++){
     check(!used.has(x),"disjoint metric balls");used.add(x);
     if(x===centers[i])continue;bad++;
     if((x+test)%7===0){z++;continue}
     let a=E+4+rnd(5),b=10*a+23,Ej=excess([a,a+1,b])-2,h=-Ej;
     check(Math.abs(x-centers[i])>=E+Ej+3,"pair distance");
     check(h>=E/2,"raw negative surplus");
     check(b>Jsmall&&b>Rsmall*a&&excess([a,a+1,b])<1,"raw V fail");
     let delta=1-excess([a,a+1,b]);check(delta>=3*h/4&&a>=3*h/8,"individual deficit control");
     Tmin+=a;D+=delta;insideMass+=b-1;count++;
     if(a<=thresholdMin){smallM+=a;smallN++;smallVol+=b-1}else largeM+=a;
   }
   check(bad+1>r/(4*C)&&bad>=E/(64*C)&&count>=bad/2,"dirty ball count");
   check(Tmin>=E*E/(1024*C)&&D>=E*E/(1024*C),"quadratic raw charge");
   check(insideMass>=Rsmall*Tmin/2,"actual maximum implies volume");
   if(smallM>=Tmin/2){smallBranch++;check(smallN>=E*E/(2048*C*thresholdMin)&&smallVol>=Jsmall*smallN,"small-minimum count")}
   else {largeBranch++;check(largeM>=E*E/(2048*C),"large-minimum bank")}
   ballCount++;rawCount+=count;
 }
}
console.log("Independent synthetic ordinary-chain fixtures "+chainTotal+", negative-surplus "+negative+", cutoff-qualified "+threshold+", raw V-failure occurrences "+rawFailures+".");
console.log("Exact large-integer endpoint-loss cutoff checks "+cutoff+".");
console.log("Disjoint dirty-ball fixtures "+ballCount+", private raw-label occurrences "+rawCount+", small-minimum branches "+smallBranch+", large-minimum branches "+largeBranch+".");

let ring=0,gaps=0,aggregate=0;
for(let t=0;t<6000;t++){
 let U=1+rnd(100),C2=101+rnd(500),h=0,A=0,price=0,T=rnd(3);
 let roots=1+rnd(20);
 for(let k=0;k<roots;k++){
   let ell=1+rnd(U),cnt=rnd(30),B=0;for(let r=0;r<cnt;r++)B+=1+rnd(C2*4);
   let u=rnd(cnt+ell+1),p=B+u;
   if(p>C2*U){h++;A+=B;price+=p;T+=u-cnt+1}
 }
 check(T<=2+(U+1)*h&&price<=2*A+U*h,"enclosed route budgets");
 check((C2-1)*(T-2)<=4*A,"ring budget");
 ring++;
}
for(let t=0;t<3000;t++){
 let K=1+rnd(9),l=rnd(20),X=[rnd(10)];for(let j=0;j<8;j++)X.push(X.at(-1)+1+rnd(K));
 let Y=plus(X,Array.from({length:K+1},(_,i)=>i+l));
 check(Y.length===Y.at(-1)-Y[0]+1,"independent gap absorption");gaps++;
}
for(let t=0;t<3000;t++){
 let vals=Array.from({length:1+rnd(20)},()=>2+rnd(1000000)),Q=vals.reduce((a,b)=>a+b,0);
 check(vals.reduce((a,b)=>a+b/Math.log(2*b),0)+1e-9>=Q/Math.log(2*Q),"aggregate port-avoiding cycle mass");
 aggregate++;
}
console.log("Independent enclosed ring ledger "+ring+", gap absorption "+gaps+", aggregate cycle-mass controls "+aggregate+".");
