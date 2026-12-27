// Weighted induced forest/actual-cycle parity controls over F2[x,y,z]/(x²,y²,z²).
function run(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 let seed=0x64d306;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
 const N=8;function mul(a,b){let c=0;for(let i=0;i<N;i++)if(a&(1<<i))for(let j=0;j<N;j++)if((b&(1<<j))&&!(i&j))c^=1<<(i|j);return c}
 function divSeries(A){let C=Array(A.length).fill(0);for(let k=1;k<A.length;k++){let v=A[k];for(let i=1;i<k;i++)v^=mul(A[i],C[k-i]);C[k]=v}return C}
 const bit=x=>1<<x, low=x=>31-Math.clz32(x&-x), pow=(x)=>x>0&&(x&(x-1))===0;
 let count={graphs:0,roots:0,weightedTests:0,markerTests:0,tailoredTests:0,tailoredCyclic:0,tailoredSupportMax:0,spectrumRoots:0,cyclePackingTests:0};
 function analyze(n,E){
  let a=Array.from({length:n},()=>[]);for(let [u,v] of E){a[u].push(v);a[v].push(u)}if(a.some(x=>x.length>3))return;
  count.graphs++;
  let paths=[],cycles=[],p=[];
  for(let s=0;s<n;s++){
   function dfs(u,mask){if(u>s)paths.push({mask,u:s,v:u,l:p.length-1,a:p.length});
     for(let v of a[u]){if(v===s&&p.length>=3&&p[1]<u&&p.every(x=>x>=s))cycles.push({mask,l:p.length});
       if(!(mask&bit(v))){p.push(v);dfs(v,mask|bit(v));p.pop()}}
   }p=[s];dfs(s,bit(s));
  }
  let Uall=(1<<n)-1, cap=n+3;
  let rootSets=[0], ev=a.map((v,i)=>v.length<=2?i:-1).filter(i=>i>=0);
  if(ev.length>=2){let u=ev[rnd(ev.length)],v=ev.filter(x=>x!==u)[rnd(ev.length-1)];rootSets.push(bit(u)|bit(v))}
  if(ev.length>=4&&rnd(3)===0){let z=[...ev],mask=0;for(let j=0;j<4;j++)mask|=bit(z.splice(rnd(z.length),1)[0]);rootSets.push(mask)}
  function right(C,A){
   function packCycles(used,j){let ans=1;for(let z=j;z<cycles.length;z++){let c=cycles[z];if(!(used&c.mask)&&C[c.l])ans^=mul(C[c.l],packCycles(used|c.mask,z+1))}return ans}
   function root(used,rem){if(!rem)return packCycles(used,0);let u=low(rem),ans=0;
     for(let p of paths){if(p.u!==u&&p.v!==u||!C[p.l+2])continue;let v=p.u===u?p.v:p.u, pair=bit(u)|bit(v);if(!(rem&bit(v))||(p.mask&A)!==pair||(p.mask&used))continue;
       ans^=mul(C[p.l+2],root(used|p.mask,rem^pair))}
     return ans;
   }return root(0,A);
  }
  function left(S,A){
   let ans=0;
   for(let I=0;I<=Uall;I++){
    let comp=new Array(n).fill(-1),id=0,forest=true;
    for(let u=0;u<n;u++)if((I&bit(u))&&comp[u]<0){let q=[u],edges=0;comp[u]=id;for(let i=0;i<q.length;i++)for(let v of a[q[i]])if(I&bit(v)){edges++;if(comp[v]<0){comp[v]=id;q.push(v)}}if(edges!==2*(q.length-1)){forest=false;break}id++}
    if(!forest)continue;let target=0;for(let u=0;u<n;u++)if((I&A)&bit(u))target^=bit(comp[u]);
    let pBy=Array.from({length:n},()=>[]);
    for(let p of paths){if(p.a%2||!S[p.a+1]||(p.mask&I)||((p.mask&A)&~(bit(p.u)|bit(p.v))))continue;
     let ls=[p.u,p.v].map(u=>(A&bit(u))?[0]:a[u].filter(v=>I&bit(v)).map(v=>bit(comp[v])));
     if(!ls[0].length||!ls[1].length)continue;
     // comp masks can be up to 2^n-1, so store actual XOR toggles using a map.
     let parity=new Set();for(let x of ls[0])for(let y of ls[1]){let v=x^y;if(parity.has(v))parity.delete(v);else parity.add(v)}
     if(parity.size)pBy[low(p.mask)].push({mask:p.mask,w:S[p.a+1],parity:[...parity]})
    }
    let memo=new Map();
    function rec(rem,par){if(!rem)return par===target?1:0;let k=rem+":"+par;if(memo.has(k))return memo.get(k);let u=low(rem),v=0;
      for(let p of pBy[u])if((p.mask&rem)===p.mask)for(let z of p.parity)v^=mul(p.w,rec(rem^p.mask,par^z));memo.set(k,v);return v}
    ans^=rec(Uall^I,0);
   }return ans;
  }
  let S=Array(cap).fill(0);S[1]=1;
  for(let k=3;k<cap;k+=2)S[k]=rnd(256);
  let C=divSeries(S);
  for(let A of rootSets){count.roots++;count.weightedTests++;assert(left(S,A)===right(C,A),"weighted identity");}
  // Three independent nilpotent markers at distinct odd lengths 3,5,7.
  let D=Array(cap).fill(0);
  for(let k=1;k<cap;k*=2)D[k]=1;
  for(let [j,s] of [3,5,7].entries())if(s<cap)D[s]^=1<<(1<<j);
  let TA=divSeries(D);
  for(let k=0;k<cap;k++){
   if(k%2===0)assert(!TA[k],"not odd");
   if(k>0){
    let val=pow(k+1)?1:0; // k=2^j-1 includes k=1.
    for(let [j,s] of [3,5,7].entries())if(k>=s&&pow(k-s+2)&&k-s+2>=2)val^=1<<(1<<j);
    assert(TA[k]===val,"marker alphabet");
   }
  }
  for(let A of rootSets){count.markerTests++;assert(left(TA,A)===right(D,A),"joint marker identity")}
  if(cycles.every(c=>!pow(c.l))){
   let odd=l=>{while(l%2===0)l/=2;return l},bases=new Set(cycles.map(c=>odd(c.l)));
   let s=Array(cap).fill(0),c=Array(cap).fill(0);s[1]=1;
   for(let l=1;l<cap;l++){
     let v=0;for(let j=1;j<l;j++)v^=s[j]&c[l-j];
     if(l>1&&l%2&&bases.has(l))s[l]=v;
     c[l]=s[l]^v;
     if(l%2===0)assert(c[l]===c[l/2],"tailored recurrence");
     if(l>1&&s[l])assert(l%2&&bases.has(l),"alphabet outside spectrum");
   }
   assert(cycles.every(o=>!c[o.l]),"tailored cycle not killed");
   assert(left(s,0)===1,"tailored parity not odd");count.tailoredTests++;
   if(cycles.length){count.tailoredCyclic++;count.tailoredSupportMax=Math.max(count.tailoredSupportMax,...s.flatMap((v,i)=>v&&i>1?[i-1]:[0]))}
   // For empty A, the marker coefficient is exactly parity of vertex-disjoint
   // specified odd cycles; use a separate direct enumeration for each monomial.
   let val=left(TA,0);
   for(let mask=0;mask<8;mask++){let lengths=[3,5,7].filter((_,j)=>mask&bit(j));
     function cp(i,used){if(i===lengths.length)return 1;let z=0;for(let c of cycles)if(c.l===lengths[i]&&!(c.mask&used))z^=cp(i+1,used|c.mask);return z}
     assert(((val>>mask)&1)===cp(0,0),"joint odd-cycle marker");count.cyclePackingTests++;
   }
   for(let A of rootSets)if(A){let roots=a.map((_,i)=>i).filter(u=>A&bit(u));if(roots.length===2){
      // Also forbid every observed shifted terminal length, except missing
      // dyadic target assumed absent; force all such colors to vanish.
      let relevant=paths.filter(p=>(bit(p.u)|bit(p.v))===A);
      if(relevant.every(p=>!pow(p.l+2))){let b=new Set([...bases,...relevant.map(p=>odd(p.l+2))]);
       let ss=Array(cap).fill(0),cc=Array(cap).fill(0);ss[1]=1;
       for(let l=1;l<cap;l++){let v=0;for(let j=1;j<l;j++)v^=ss[j]&cc[l-j];if(l>1&&l%2&&b.has(l))ss[l]=v;cc[l]=ss[l]^v}
       assert(left(ss,A)===0,"root spectrum tailored");count.spectrumRoots++;
      }
   }}
  }
 }
 for(let n=2;n<=5;n++){
  let es=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)es.push([u,v]);
  for(let mask=0;mask<2**es.length;mask++)analyze(n,es.filter((_,j)=>mask&(1<<j)));
 }
 for(let n of [6,7,8,12])for(let rep=0;rep<(n===12?20:650);rep++){
  let es=[],deg=Array(n).fill(0),pairs=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)pairs.push([u,v]);
  for(let i=pairs.length-1;i>0;i--){let j=rnd(i+1);[pairs[i],pairs[j]]=[pairs[j],pairs[i]]}
  for(let [u,v] of pairs)if(deg[u]<3&&deg[v]<3&&rnd(5)<2){es.push([u,v]);deg[u]++;deg[v]++}
  analyze(n,es);
 }
 return count;
}
console.log(JSON.stringify(run()));
