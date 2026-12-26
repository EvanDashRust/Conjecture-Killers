function field(s,mod){
 const q=1<<s,mask=q-1;
 function mul(a,b){let r=0;while(b){if(b&1)r^=a;b>>=1;a<<=1;if(a&q)a^=mod}return r}
 const table=Array.from({length:q},(_,a)=>Uint16Array.from({length:q},(_,b)=>mul(a,b)));
 function pow(a,k){let r=1;while(k){if(k&1)r=table[r][a];a=table[a][a];k>>=1}return r}
 let tr=Uint8Array.from({length:q},(_,x)=>{let r=0;for(let j=0;j<s;j++){r^=x;x=table[x][x]}return r});
 if(tr.some(x=>x!==0&&x!==1)||tr.reduce((a,b)=>a+b)!==q/2)throw Error("trace");
 const funcs=[0,1].map(b=>Array.from({length:q-1},(_,a)=>a?Uint16Array.from({length:q},(_,x)=>x&&tr[x]===b?pow(x,q-1-a):0):null));
 const delta=Uint16Array.from({length:q},(_,x)=>x===0?1:0);
 return {s,q,mask,table,pow,tr,funcs,delta};
}
const power=n=>n>0&&(n&(n-1))===0,binom=(n,k)=>k>=0&&n>=k&&(k&~n)===0;
const toggle=(s,key)=>s.has(key)?s.delete(key):s.add(key);
function convAtom(a,b,alpha,beta){
 let ans=new Set(),tau=alpha^beta;
 if(alpha===beta&&power(a+b))ans.add("D");
 for(let p=1;p<=a;p*=2)if(binom(a+b-p-1,b-1))toggle(ans,tau+":"+(a+b-p));
 for(let p=1;p<=b;p*=2)if(binom(a+b-p-1,a-1))toggle(ans,tau+":"+(a+b-p));
 if(beta===0&&binom(a+b-1,b))toggle(ans,tau+":"+(a+b));
 if(alpha===0&&binom(a+b-1,a))toggle(ans,tau+":"+(a+b));
 return ans;
}
function conv(F,G){let H=new Set();for(let a of F)for(let b of G){if(a==="D")toggle(H,b);else if(b==="D")toggle(H,a);else{let [u,i]=a.split(":").map(Number),[v,j]=b.split(":").map(Number);for(let x of convAtom(i,j,u,v))toggle(H,x)}}return H}
function series(F,G){let H=new Set();for(let a of F)for(let b of G){if(a==="D"&&b==="D")toggle(H,"D");else if(a!=="D"&&b!=="D"){let [u,i]=a.split(":").map(Number),[v,j]=b.split(":").map(Number);if(u===v)toggle(H,u+":"+(i+j))}}return H}
function evalSet(F,k){let a=new Uint16Array(k.q);for(let x of F){let b=x==="D"?k.delta:((p)=>k.funcs[p[0]][p[1]])(x.split(":").map(Number));if(!b)throw Error("weight outside cutoff");for(let i=0;i<k.q;i++)a[i]^=b[i]}return a}
function literalConv(a,b,k){let r=new Uint16Array(k.q);for(let i=0;i<k.q;i++)for(let j=0;j<k.q;j++)r[i^j]^=k.table[a[i]][b[j]];return r}
function literalSeries(a,b,k){return Uint16Array.from(a,(x,i)=>k.table[x][b[i]])}
function equal(a,b){return a.length===b.length&&a.every((x,i)=>x===b[i])}
function momentAtom(a,b,s){
 const mask=(1<<s)-1;
 let res=new Set();
 for(let i=0;i<s;i++){let k=(a-(1<<i)+mask)%mask;toggle(res,k);if(!k)toggle(res,mask)}
 if(b===0){toggle(res,a)}
 return res;
}
function momentProduct(A,B){let R=new Set();for(let a of A)for(let b of B)if(!(a&b))toggle(R,a|b);return R}
function momentDirect(f,K){let a=new Set();for(let i=0;i<K.q;i++){let c=0;for(let x=0;x<K.q;x++)c^=K.table[f[x]][i===0?1:K.pow(x,i)];if(c===1)a.add(i);else if(c!==0)throw Error("nonbinary moment for basis")}return a}
function momentCoeff(B,s){return Number(B.has(0))^Number(B.has((1<<s)-1))}
function pop(n){let i=0;for(;n;n&=n-1)i++;return i}
function check(){
 const controls=[];let seed=314159;const rand=n=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed%n};
 for(let [s,m] of [[2,7],[3,11],[4,19],[5,37],[6,67],[7,131]]){
   const K=field(s,m),q=K.q;let atoms=0,pairs=0,randomNetworks=0,bundleZeroTests=0;
   for(let a=1;a<q-1;a++)for(let b=0;b<=1;b++){
      const A=momentAtom(a,b,s),O=momentDirect(K.funcs[b][a],K);if(A.size!==O.size||[...A].some(x=>!O.has(x)))throw Error("moment formula");
      if(b===1&&Math.min(...[...A].map(pop))!==pop(a)-1)throw Error("minimum degree");
      atoms++;
   }
   for(let a=1;a<=Math.min(12,q-2);a++)for(let b=1;b<=Math.min(12,q-2);b++)if(a+b<q-1)for(let u=0;u<=1;u++)for(let v=0;v<=1;v++){
      let C=convAtom(a,b,u,v),P=literalConv(K.funcs[u][a],K.funcs[v][b],K);
      if(!equal(evalSet(C,K),P))throw Error("convolution "+[s,a,b,u,v]);
      let Q=momentProduct(momentAtom(a,u,s),momentAtom(b,v,s)),D=momentDirect(P,K);
      if(Q.size!==D.size||[...Q].some(x=>!D.has(x)))throw Error("moment product");
      if(momentCoeff(Q,s)!==P[0])throw Error("zero coefficient");
      pairs++;
   }
   for(let k=0;k<150;k++){
      let remaining=q-2,terms=[];
      while(remaining&&terms.length<6){let a=1+rand(Math.min(7,remaining)),bit=rand(2);remaining-=a;terms.push({F:new Set([bit+":"+a]),O:K.funcs[bit][a]});if(rand(5)===0)break}
      while(terms.length>1){let a=terms.splice(rand(terms.length),1)[0],b=terms.splice(rand(terms.length),1)[0],par=!!rand(2);
        let F=par?conv(a.F,b.F):series(a.F,b.F),O=par?literalConv(a.O,b.O,K):literalSeries(a.O,b.O,K);
        if(!equal(evalSet(F,K),O))throw Error("network response");
        terms.push({F,O});
      }
      randomNetworks++;
   }
   for(let k=0;k<2000;k++){
      let rem=q-2,lens=[];while(rem&&lens.length<8){let a=1+rand(rem);rem-=a;lens.push(a);if(rand(4)===0)break}
      if(lens.reduce((s,a)=>s+pop(a)-1,0)<s-1)continue;
      let P=new Set([0]);for(let a of lens)P=momentProduct(P,momentAtom(a,1,s));
      if(P.size)throw Error("saturation vanishing "+[s,lens]);
      bundleZeroTests++;
   }
   controls.push({s,atoms,pairs,randomNetworks,bundleZeroTests})
 }
 return controls
}
function unionCheck(){let records=[],ct=0;for(let s=3;s<=8;s++){let q=1<<s,seed=57;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};let tested=0;for(let k=0;k<100000;k++){let left=q-2,L=[];while(left&&L.length<8){let a=1+rand(left);left-=a;L.push(a);if(rand(4)===0)break}let w=L.reduce((s,a)=>s+pop(a)-1,0),u=pop(L.reduce((s,a)=>s|a,0));if(w<u)continue;tested++;let P=new Set([0]);for(let a of L)P=momentProduct(P,momentAtom(a,1,s));if(P.size)throw Error("union obstruction");}ct+=tested;records.push({s,tested})}let P=new Set([0]);for(let a of [3,5,6])P=momentProduct(P,momentAtom(a,1,8));if(P.size)throw Error("strict example");return {ct,records,example:[3,5,6],exampleField:256,examplePolynomial:[...P]}}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(unionCheck(),null,2));