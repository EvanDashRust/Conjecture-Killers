// Pass 696 arithmetic and geometric controls; no dyadic/counterexample search.
let seed=696;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function ck(x,s){if(!x)throw Error(s);}
let trees=0,classes=0,chains=0,midpoints=0,exponents=0;
for(let rep=0;rep<1800;rep++){
 let w=[],mass=[1];for(let j=0;j<mass.length&&j<100;j++){let p=mass[j];if(j>0&&rnd(3)===0)continue;let k=2+rnd(4);for(let a=0;a<k;a++){let u=p/k;mass.push(u);w.push(u);}}
 let bin=new Map();for(let u of w){let a=Math.floor(-Math.log2(u)+1e-10);bin.set(a,(bin.get(a)||0)+u);chains++;}
 for(let val of bin.values()){ck(val<=1+1e-8,"antichain mass");classes++;}
 ck(w.reduce((s,u)=>s+u*u,0)<=2+1e-8,"square mass");trees++;
}
for(let k=4;k<=400;k++)for(let a of [0,1,7,50]){let x=a+Math.ceil(k/2),r=Math.floor((k-1)/2);ck(x-r>=a+1&&x+r<=a+k,"radial interval");ck(r>=k/4,"constant width");midpoints++;}
for(let j=0;j<=250;j++){let e=j/1000,a=(1+e)/(5+e),b=4/(5+e),p=6/(5+e);ck(Math.abs(2*a-(1+e)*b/2)<1e-12,"cancel initial radius");ck(Math.abs(a+b-1)<1e-12,"mean weights");ck(Math.abs(1.5*b-p)<1e-12&&p>=8/7-1e-12&&a<=5/21+1e-12,"explicit exponent");exponents++;}
console.log({trees,classes,chains,midpoints,exponents});
