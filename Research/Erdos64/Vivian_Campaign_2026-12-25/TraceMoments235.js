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
function graphRoots(n,E){
 let p=Array.from({length:n},(_,i)=>i),tree=[],extra=[];
 function root(u){while(p[u]!==u)u=p[u];return u}
 for(let i=0;i<E.length;i++){let [a,b]=E[i],u=root(a),v=root(b);if(u===v)extra.push(i);else{p[u]=v;tree.push(i)}}
 let roots=new Set();for(let i=0;i<n;i++)roots.add(root(i));
 return {tree,extra,roots};
}
function literalGraph(n,E,K){
 let {tree,extra,roots}=graphRoots(n,E),adj=Array.from({length:n},()=>[]),post=[],seen=new Uint8Array(n);
 for(let e of tree){let [u,v]=E[e];adj[u].push([v,e]);adj[v].push([u,e])}
 for(let r of roots){seen[r]=1;let todo=[r];for(let i=0;i<todo.length;i++)for(let [v,e] of adj[todo[i]])if(!seen[v]){seen[v]=1;todo.push(v);post.push([todo[i],v,e])}}
 let ans=0,flow=new Uint16Array(E.length),debt=new Uint16Array(n);
 function rec(i){if(i<extra.length){let e=extra[i],[u,v,a,t]=E[e];for(let x=1;x<K.q;x++)if(K.tr[x]===t){flow[e]=x;debt[u]^=x;debt[v]^=x;rec(i+1);debt[u]^=x;debt[v]^=x}return}
  let d=debt.slice();for(let j=post.length-1;j>=0;j--){let [u,v,e]=post[j];flow[e]=d[v];d[u]^=d[v];d[v]=0}
  if(d.some(x=>x))throw Error("flow debt");
  let w=1;for(let j=0;j<E.length;j++)w=K.table[w][K.funcs[E[j][3]][E[j][2]][flow[j]]];ans^=w;
 }
 rec(0);return ans;
}
function bitAllocation(n,E,s){
 let mask=(1<<s)-1,{roots}=graphRoots(n,E),incident=Array.from({length:n},()=>[]),last=Array.from({length:n},()=>[]),debt=new Int16Array(E.length);
 const ok=(e)=>{let a=E[e][2],b=E[e][3],k=(a-debt[e]%mask+mask)%mask;return power(k)||k===0&&b===0};
 for(let i=0;i<E.length;i++){let [u,v]=E[i];if(u===v){if(!ok(i))return 0;continue}incident[u].push(i);incident[v].push(i);last[Math.max(u,v)].push(i)}
 let parity=0;
 function dfs(v){if(v===n){parity^=1;return}
  function done(){if(last[v].every(ok))dfs(v+1)}
  done();if(roots.has(v))return;
  function allocate(j){if(j===s){done();return}for(let e of incident[v]){debt[e]+=1<<j;allocate(j+1);debt[e]-=1<<j}}
  allocate(0);
 }
 dfs(0);return parity;
}
function graphCheck(){
 let seed=26719,rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n},count=0,nonzero=0;
 for(let [s,mod] of [[3,11],[4,19],[5,37]]){
  let K=field(s,mod);
  for(let n=1;n<=4;n++)for(let k=0;k<100;k++){
   let E=[],left=K.q-2;
   for(let j=0;j<Math.min(6,left);j++){if(rand(3)===0)continue;let u=rand(n),v=rand(n),a=1+rand(Math.min(3,left));left-=a;E.push([u,v,a,rand(2)]);if(left<=0)break}
   if(graphRoots(n,E).extra.length>3)continue;
   let a=literalGraph(n,E,K),b=bitAllocation(n,E,s);if(a!==b)throw Error("bit allocation mismatch "+JSON.stringify({n,E,s,a,b}));count++;nonzero+=a!==0;
  }
 }
 return {count,nonzero};
}
function counterSearch(limit=36){
 let best={any:null,odd:null,even:null,noPower:null,oddNoPower:null},checks=0;
 for(let a=2;a<=limit;a++)for(let b=a+1;b<=limit;b++)for(let c=b+1;c<=limit;c++)for(let d=c+1;d<=limit;d++){
  let L=[a,b,c,d];if(L.some((x,i)=>L.slice(i+1).some(y=>power(x+y))))continue;checks++;let A=a+b+c+d,s=2;while((1<<s)-1<=A)s++;let P=new Set([0]);for(let x of L)P=momentProduct(P,momentAtom(x,1,s));if(!momentCoeff(P,s))continue;
  let o={L,A,s,weight:L.reduce((r,x)=>r+pop(x)-1,0)},types=["any"];if(L.every(x=>x&1))types.push("odd");if(L.every(x=>!(x&1)))types.push("even");if(L.every(x=>!power(x)))types.push("noPower");if(L.every(x=>(x&1)&&!power(x)))types.push("oddNoPower");for(let key of types)if(!best[key]||A<best[key].A)best[key]=o
 }
 return {limit,checks,best}
}
function counterLiteral(C){let out=[];for(let [kind,{L,s}] of Object.entries(C.best)){let mod=[0,0,7,11,19,37,67,131,283][s],K=field(s,mod);let E=L.map(a=>[0,1,a,1]);let a=literalGraph(2,E,K),b=bitAllocation(2,E,s);if(a!==1||b!==1)throw Error("counterexample check");out.push({kind,L,coefficient:a})}return out}
function exactCounterCap(cap=66){
 let checked=0,dyadicFree=0,nonzero=0,best={any:null,even:null,odd:null,noPower:null};
 for(let a=2;4*a+6<=cap;a++)for(let b=a+1;a+3*b+3<=cap;b++)for(let c=b+1;a+b+2*c+1<=cap;c++)for(let d=c+1;a+b+c+d<=cap;d++){
  checked++;let L=[a,b,c,d],A=a+b+c+d;if(L.some((x,i)=>L.slice(i+1).some(y=>power(x+y))))continue;dyadicFree++;
  let s=2;while((1<<s)-1<=A)s++;let F=new Set([0]);for(let a of L)F=momentProduct(F,momentAtom(a,1,s));if(!momentCoeff(F,s))continue;nonzero++;
  let o={L,A,s,weight:L.reduce((r,x)=>r+pop(x)-1,0)},kinds=["any"];if(L.every(x=>!(x&1)))kinds.push("even");if(L.every(x=>x&1))kinds.push("odd");if(L.every(x=>!power(x)))kinds.push("noPower");
  for(let k of kinds)if(!best[k]||A<best[k].A)best[k]=o;
 }
 return {cap,checked,dyadicFree,nonzero,best}
}
function saturationRankTwo(){
 const K=field(6,67),q=K.q,examples=[
 [[3,5,7],[3,5,6],[3,5,6]],
 [[3,5,7],[3,5,7],[3,5]],
 [[3,5,7],[3,5,7],[3,5,7]],
 [[3,6,7],[3,9,10],[3,5,6]],[[15],[15],[7,25]]
 ],out=[];
 for(let groups of examples){let A=groups.flat().reduce((a,b)=>a+b,0),L=groups.flat().reduce((a,b)=>a+pop(b)-1,0);
 if(A>=q-1||L<2*(K.s-1))throw Error("bad saturation case");
 let F=new Uint16Array(q*q);F[0]=1;
 for(let j=0;j<3;j++)for(let a of groups[j]){let G=new Uint16Array(q*q);for(let x=0;x<q*q;x++)if(F[x])for(let y=1;y<q;y++)if(K.tr[y]===1){let shift=(j===0?y:j===1?y*q:y^(y*q));G[x^shift]^=K.table[F[x]][K.funcs[1][a][y]]}F=G}
 let local=groups.map(g=>{let P=new Set([0]);for(let a of g)P=momentProduct(P,momentAtom(a,1,K.s));return P.size!==0});
 if(F.some(x=>x!==0))throw Error("rank-two saturation");
 out.push({groups,A,L,localProductsNonzero:local})
 }
 return out
}

function main(){let C=exactCounterCap(66);return {fieldAndNetworkChecks:check(),bitAllocation:graphCheck(),rankTwoSaturation:saturationRankTwo(),fourPathSearch:C,counterLiteral:counterLiteral(C)}}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(main(),null,2));
