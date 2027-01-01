// Exact ledgers and arithmetic controls only; no counterexample search.
let seed=694;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}function ck(x,s){if(!x)throw Error(s);}
let ledgers=0,packing=0,thresholds=0,chains=0;
for(let rep=0;rep<1200;rep++){let n=4+rnd(26),g=Array.from({length:n},()=>new Set());function add(u,v){g[u].add(v);g[v].add(u);}
 for(let i=1;i<n;i++)add(i,rnd(i));for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)if(rnd(10)===0)add(u,v);
 let root=rnd(n),d=Array(n).fill(-1),q=[root];d[root]=0;for(let i=0;i<q.length;i++)for(let v of g[q[i]])if(d[v]<0){d[v]=d[q[i]]+1;q.push(v);}
 let R=Math.max(...d),a=Array(R+2).fill(0),e=Array(R+2).fill(0),b=Array(R+2).fill(0),s=Array(R+2).fill(0),f=Array(R+2).fill(0);
 for(let u=0;u<n;u++){let j=d[u];a[j]++;s[j]+=Math.max(0,g[u].size-3);f[j]+=Math.max(0,3-g[u].size);for(let v of g[u])if(u<v){if(d[u]===d[v])e[j]++;else b[Math.min(j,d[v])]++;}}
 let coll=b.map((x,i)=>x-(a[i+1]||0)),N=0,E=0,S=0,F=0;
 for(let i=0;i<=R;i++){N+=a[i];E+=e[i]+(i?b[i-1]:0);S+=s[i];F+=f[i];let beta=E-N+1;ck(b[i]===N+2+S-F-2*beta,"ball ledger");if(i>0)ck(a[i+1]===2*a[i]+s[i]-f[i]-2*e[i]-coll[i-1]-coll[i],"layer ledger");ledgers++;}
}
for(let i=1;i<=200;i++){let delta=i/401,p=1/(1-delta),eta=(p-1)/2,K=2+i/7,c=(1-2**(-eta))/(2*K),sum=0;for(let j=0;j<200;j++)sum+=K*c*(2**j)**(-eta);ck(sum<=0.50000001,"summable roots");thresholds++;}
for(let m=1;m<1000;m++){let R=4+Math.ceil(5*(m-1)/2);ck(Math.ceil((2*R-4)/5)<=m,"center packing rounding");packing++;}
for(let k=1;k<20;k++)for(let e of [0.001,0.01,0.1,1]){let h=7,r=h+Math.ceil((k+h+1)/e)+1;ck((r+k+1)/(r-h+1)<1+e,"conditional chain");chains++;}
console.log({ledgers,packing,thresholds,chains});