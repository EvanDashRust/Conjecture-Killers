// Finite arithmetic checks for the written (unbounded-radius) period lemma.
function gcd(a,b){while(b){let t=a%b;a=b;b=t;}return a;}
function nextPower(x){let d=1;while(d<x)d*=2;return d;}
let connectivity=0, progression=0, bands=0;
for(let h=1;h<=256;h++){
 let D=nextPower(2*h+1),a=D-2*h,b=2*D-2*h,g=gcd(a,b);
 let p=a+b-g;
 let dsu=Array.from({length:p},(_,i)=>i);
 function root(i){while(dsu[i]!=i){dsu[i]=dsu[dsu[i]];i=dsu[i];}return i;}
 for(let i=0;i<p;i++)for(let d of [a,b])if(i+d<p)dsu[root(i+d)]=root(i);
 let c=new Map();for(let i=0;i<p;i++){let k=i%g,r=root(i);if(c.has(k)&&c.get(k)!==r)throw Error("connectivity");c.set(k,r);}
 if(new Set(c.values()).size!==g)throw Error("component count");
 connectivity++;
 for(let s=1;s<=g;s*=2){let A=a/s,B=b/s,G=g/s;if(gcd(A,B)!==G)throw Error("normalized gcd");progression++;}
 for(let H=2;H<=2*(h-1);H++){let lo=2+2*H,hi=4*h-2+2*H;if(nextPower(lo)>hi)throw Error("band");bands++;}
}
console.log({connectivity,progression,bands});
