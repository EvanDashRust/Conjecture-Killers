const F=(()=>{
function allowed(n){let p=1;while(p<n)p*=2;return 3*n<2*p}
const N=4096,F=new Int32Array(N+1);for(let w=0;w<=N;w++){
 if(w<2){F[w]=0;continue}
 if(w===2){F[w]=1;continue}
 if(!allowed(w)){F[w]=F[w-1];continue}
 let P=1;while(P*2<w)P*=2;
 if(P<16){F[w]=Math.floor((w-2)*2/15)+2;continue}
 let best=1,T=w-P+3;for(let a=2;a<=T-2;a++)best=Math.max(best,F[a]+F[T-a]);
 let B=Math.ceil(P/6+4)-1,T3=w-P+7;
 for(let m=2;m<=B-2&&m<=T3-4;m++){
  let u=B-m,s=Math.min(2*u,T3-m);
  for(let a=Math.max(2,s-u);a<=Math.min(u,s-2);a++)best=Math.max(best,F[m]+F[a]+F[s-a])
 }
 F[w]=Math.max(best,F[w-1]);
}
return Array.from(F);
})();
function allowed(n){let p=1;while(p<n)p*=2;return 3*n<2*p}
if(!(2n**29n*(4096n+12n)**21n<(3n*4096n)**21n))throw Error("two contraction");
if(!(3n**29n*(5n*4096n+120n)**21n<(23n*4096n-24n)**21n))throw Error("three contraction");
let checked=0;for(let W=2;W<F.length;W++){if((5n*BigInt(F[W]))**50n>6n**50n*BigInt(W)**21n)throw Error("base bound "+W);checked++}
console.log("arithmetic DP base widths",checked,"all F(W) <= (6/5) W^(21/50)");
for(let P of [32,64,128,256,512,1024,2048])console.log("P",P,"F(floor(8P/7)+2)",F[Math.floor(8*P/7)+2]);
console.log("exact contraction inequalities PASS");
if(57/24000<=1/425)throw Error("growth constant");
console.log("PASS");