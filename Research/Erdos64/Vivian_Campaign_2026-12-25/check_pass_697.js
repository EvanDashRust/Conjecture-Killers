// Pass 697 arithmetic controls plus exact small fixtures of shore disjointness.
function ck(x,s){if(!x)throw Error(s);}
let seed=697;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
let graphs=0,pairs=0,shores=0,ledger=0,tax=0,rings=0;
for(let rep=0;rep<500;rep++){
 let n=5+rnd(6),g=Array.from({length:n},()=>new Set()),add=(a,b)=>{g[a].add(b);g[b].add(a);};
 for(let i=0;i<n;i++)add(i,(i+1)%n);
 for(let i=0;i<n;i++)if(rnd(2)){let j=rnd(n);if(i!==j&&g[i].size<3&&g[j].size<3)add(i,j);}
 let eligible=[];for(let mask=1;mask<(1<<n);mask++){if(mask&1)continue;let cut=0,ok=true;for(let v=0;v<n;v++)if(mask>>v&1){if(g[v].size!==3){ok=false;break;}for(let u of g[v])if(!(mask>>u&1))cut++;}if(ok&&cut===2)eligible.push(mask);}
 let mins=eligible.filter(m=>!eligible.some(v=>v!==m&&(v&m)===v));for(let i=0;i<mins.length;i++)for(let j=i+1;j<mins.length;j++){ck(!(mins[i]&mins[j]),"shore disjoint");pairs++;}
 shores+=mins.length;graphs++;
}
for(let k=3;k<=4;k++){let n=4*k,g=Array.from({length:n},()=>new Set()),add=(a,b)=>{g[a].add(b);g[b].add(a);};for(let i=0;i<k;i++){let p=4*i;for(let a=0;a<4;a++)for(let b=a+1;b<4;b++)if(!(a===0&&b===1))add(p+a,p+b);add(p+1,4*((i+1)%k));}let elig=[];for(let mask=2;mask<(1<<n);mask+=2){let cut=0;for(let v=0;v<n;v++)if(mask>>v&1)for(let u of g[v])if(!(mask>>u&1))cut++;if(cut===2)elig.push(mask);}let mins=elig.filter(m=>!elig.some(v=>v!==m&&(v&m)===v));ck(mins.length===k-1,'ring shore count');for(let i=0;i<mins.length;i++)for(let j=i+1;j<mins.length;j++){ck(!(mins[i]&mins[j]),'ring disjoint');pairs++;}shores+=mins.length;rings++;}
for(let rep=0;rep<1000;rep++){
 let r=2+rnd(16),C=2+rnd(20),rho=1-1/C,a=Array.from({length:r},()=>1+rnd(40)),p=a.map(x=>x);let j=rnd(r),L=Math.min(j,r-1-j),V=[a[j]];for(let k=1;k<=L;k++)V.push(V.at(-1)+a[j-k]+a[j+k]);
 let rhs=rho**L*V.at(-1);for(let k=1;k<=L;k++)rhs+=rho**(k-1)*p.slice(j-k,j+k+1).reduce((s,x)=>s+x,0);ck(a[j]<=rhs+1e-8,"discounted convolution");ledger++;
 let K0=4+rnd(100),H0=12*K0*K0,C0=3*H0,t=1+rnd(40),K=t+rnd(100),b=rnd(100);ck(2*K-t-b>=K-b,"cycle tax");if(K>=2*C0)ck(K-C0>=K/2,"heavy tax");tax++;
}
console.log({graphs,rings,pairs,shores,ledger,tax});
