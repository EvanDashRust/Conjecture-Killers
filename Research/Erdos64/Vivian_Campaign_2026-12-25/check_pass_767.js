// Pass767: finite arithmetic/record controls supplement the general proofs.
let seed=178237;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function gcd(a,b){while(b){let t=a%b;a=b;b=t}return a}
function powerAbove(n){let d=1;while(d<=n)d*=2;return d}
let periodic=0,windowCases=0,dense=0,captures=0;
for(let h=1;h<=64;h++){
 let D=powerAbove(2*h),a=D-2*h,b=2*D-2*h,g=gcd(a,b);
 for(let trial=0;trial<40;trial++){
  let n=a+b-g+rand(4*b),bad=new Set;for(let i=0;i<n;i++)if(rand(7)<2)bad.add(i);
  let par=Array.from({length:n},(_,i)=>i);function root(i){while(par[i]!==i){par[i]=par[par[i]];i=par[i]}return i}
  function join(i,j){let a=root(i),b=root(j);if(a!==b)par[a]=b}
  for(let i=0;i<n;i++)if(!bad.has(i))for(let d of [a,b])if(i+d<n&&!bad.has(i+d))join(i,i+d);
  let comps=new Set;for(let i=0;i<n;i++)if(!bad.has(i))comps.add(root(i));
  if(comps.size>g+3*bad.size)throw Error("component bound");periodic++;
  // b-shift only: random disjoint length-b windows and component labels.
  let col=Array(n).fill(-1);for(let i=0;i<n;i++)if(!bad.has(i))col[i]=(i>=b&&col[i-b]>=0)?col[i-b]:i;
  let w=[],p=0;while(p+b<=n){w.push(p);p+=b+rand(b+1)}
  let mismatches=0;
  for(let j=0;j+1<w.length;j++)for(let t=0;t<b;t++){
   let i=w[j]+((t-w[j])%b+b)%b,z=w[j+1]+((t-w[j+1])%b+b)%b;
   if(col[i]>=0&&col[z]>=0&&col[i]!==col[z])mismatches++;
  }
  if(mismatches>bad.size)throw Error("window charge");windowCases++;
 }
}
for(let trial=0;trial<10000;trial++){
 let s=2<<rand(4),a=rand(s-1),b=a+1+rand(s-a-1),N=2+rand(70),EA=new Set,EB=new Set;
 for(let i=0;i<N;i++){if(rand(8)===0)EA.add(i);if(rand(8)===0)EB.add(i)}
 let E=EA.size+EB.size,delta=b-a;
 for(let sign of [0,1]){
  let J=N-1-E-sign;
  for(let j=0;j<=J;j++){
   let found=false;
   for(let i=0;i+j+sign<N;i++){
    if(!sign&&!EA.has(i)&&!EB.has(i+j)){if((i+j)*s+b-(i*s+a)!==delta+j*s)throw Error("price");found=true;break}
    if(sign&&!EB.has(i)&&!EA.has(i+j+1)){if((i+j+1)*s+a-(i*s+b)!==s-delta+j*s)throw Error("price");found=true;break}
   }
   if(!found)throw Error("dense segment");dense++;
  }
 }
 let m=1+rand(200),p=1;while(p<m)p*=2;if(p-m>m-1&&m!==1)throw Error("power capture");captures++;
}
console.log("holey two-shift connectivity controls",periodic);
console.log("disjoint-window total mismatch controls",windowCases);
console.log("dense residue segment checks",dense,"power-grid capture checks",captures);
console.log("PASS");