function hubTools(t){
 const E=[],idx=Array.from({length:t},()=>Array(t).fill(-1));for(let i=0;i<t;i++)for(let j=i+1;j<t;j++){idx[i][j]=idx[j][i]=E.length;E.push([i,j])}
 const pop=n=>{let k=0;for(;n;n&=n-1)k++;return k};
 const cycles=[];for(let s=0;s<t;s++){function rec(p,seen){let v=p.at(-1);if(p.length>=3&&p[1]<v){let e=[];for(let i=1;i<p.length;i++)e.push(idx[p[i-1]][p[i]]);e.push(idx[v][s]);cycles.push(e)}for(let u=s+1;u<t;u++)if(!(seen>>u&1))rec([...p,u],seen|1<<u)}rec([s],1<<s)}
 function pow(x){return x>0&&!(x&(x-1))}
 function good(G2,G4,opts=[]){
   const sources=Array.from({length:E.length},(_,e)=>{let A=[];if(G2>>e&1)A.push([2,-1]);if(G4>>e&1)A.push([4,-1]);for(let k=0;k<opts.length;k++)for(let [w,mask] of opts[k])if(mask>>e&1)A.push([w,k]);return A});
   for(let A of sources)for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++)if((A[i][1]<0||A[j][1]<0||A[i][1]!==A[j][1])&&pow(A[i][0]+A[j][0]))return false;
   for(let c of cycles){function rec(i,total,used){if(i===c.length)return pow(total);for(let [w,k] of sources[c[i]])if(k<0||!(used>>k&1))if(rec(i+1,total+w,k<0?used:used|1<<k))return true;return false}if(rec(0,0,0))return false}
   return true
 }
 function avail(G2,G4,opts){let H=0;for(let e=0;e<E.length;e++)if(!(G4>>e&1)&&good(G2,G4|1<<e,opts))H|=1<<e;return H}
 const mem=new Map();
 function cap(H,B){
   let key=H+":"+B;if(mem.has(key))return mem.get(key);
   let cliques=[];for(let S=0;S<1<<t;S++){let k=pop(S);if(k<2)continue;let mask=0;for(let e=0;e<E.length;e++){let [a,b]=E[e];if((S>>a&1)&&(S>>b&1))mask|=1<<e}if(!(mask&~H))cliques.push([mask,k-1])}
   let best=0;function rec(j,n,once,twice,gain){best=Math.max(best,gain);if(!n)return;for(let i=j;i<cliques.length;i++){let [m,g]=cliques[i];if(m&twice)continue;rec(i,n-1,once|m,twice|(once&m),gain+g-pop(m&once))}}rec(0,B,0,0,0);mem.set(key,B+best);return B+best
 }
 return {E,idx,pop,cycles,good,avail,cap,limit:1<<E.length}
}
function noPure238(t=4){
 let K=hubTools(t),max=0,examples=[],count=0,byM={};
 for(let G2=0;G2<K.limit;G2++){if(!K.good(G2,0))continue;let m=K.pop(G2);
  for(let G4=0;G4<K.limit;G4++){if(!K.good(G2,G4))continue;
   let q=K.pop(G4),H=K.avail(G2,G4,[]);
   for(let e=0;e<=2;e++)for(let b=0;b<=2-e;b++)for(let I=0;I<=m;I++){let L=m+e-I;for(let ct=0;ct<=L/2;ct++)for(let B=0;B<=L-2*ct;B++){
      let delta=Math.max(0,2*B+L-2*ct-K.cap(H,B));
      let D=3*q+2*(L+B-ct)+3*b-e-delta;if(D<0)continue;
      let n=t+I+L+B+D;count++;byM[m]=Math.max(byM[m]||0,n);
      if(n>max){max=n;examples=[]}if(n===max&&examples.length<20)examples.push({G2,G4,H,m,q,e,b,I,ct,B,D,delta})
   }}
  }
 }
 return {t,max,examples,count,byM}
}
function pureCatalog238(t=4,maxTerm=2){
 const E=[],idx=Array.from({length:t},()=>Array(t).fill(-1));for(let i=0;i<t;i++)for(let j=i+1;j<t;j++){idx[i][j]=idx[j][i]=E.length;E.push([i,j])}
 let permutations=[];function perm(a){if(a.length===t){permutations.push(a);return}for(let j=0;j<t;j++)if(!a.includes(j))perm([...a,j])}perm([]);
 const edgePerm=permutations.map(P=>E.map(([a,b])=>idx[P[a]][P[b]]));
 function bad(w,cyc){let n=w.length,N=n+t,adj=new Int32Array(N);function edge(a,b){adj[a]|=1<<b;adj[b]|=1<<a}for(let i=0;i<n;i++){if(i)edge(i-1,i);if(w[i]>=0)edge(i,n+w[i])}if(cyc)edge(n-1,0);
  for(let D of [4,8,16])if(D<=N)for(let s=0;s<N;s++){
   let valid=((1<<N)-1)&~((1<<(s+1))-1);
   function dfs(v,k,visited){if(k===D-1)return (adj[v]>>s&1)!==0;let nb=adj[v]&valid&~visited;while(nb){let b=nb&-nb;nb^=b;let u=31-Math.clz32(b);if(dfs(u,k+1,visited|b))return true}return false}
   if(dfs(s,0,1<<s))return true
  }return false
 }
 let words=[],all=[],W=[[]],counts=[];
 for(let n=0;n<=12;n++){counts.push(W.length);if(!W.length)break;let next=[];for(let w of W){if(w.length){words.push(w);let S=new Set();for(let P of permutations){let z=w.map(x=>P[x]);let k=z.join("");if(!S.has(k)){S.add(k);all.push(z)}}}let used=w.length?Math.max(...w)+1:0;for(let j=0;j<Math.min(t,used+1);j++){let z=[...w,j];if(!bad(z,false))next.push(z)}}W=next}
 let profiles=new Map(),tests=[0,0,0],surv=[0,0,0],max=[0,0,0];
 function check(w,b){if(w.length<3)return;tests[b]++;if(bad(w,true))return;surv[b]++;max[b]=Math.max(max[b],w.length);let n=w.length,op=new Int32Array(n+2);
  for(let i=0;i<n;i++)if(w[i]>=0)for(let j=i+1;j<n;j++)if(w[j]>=0&&w[i]!==w[j]){let bit=1<<idx[w[i]][w[j]];op[j-i+2]|=bit;op[n-j+i+2]|=bit}
  let opts=[];for(let i=3;i<op.length;i++)if(op[i])opts.push([i,op[i]]);
  let q=0;if(!b)q=Math.floor(n/3);else{let pos=w.map((x,i)=>x<0?i:-1).filter(i=>i>=0);for(let k=0;k<pos.length;k++){let len=(pos[(k+1)%pos.length]+n-pos[k])%n;if(!len)len=n;q+=Math.floor((len-1)/3)}}
  let a4=op[4];
  // All actual placements of the hub colors, including unused colors.
  for(let P of edgePerm){let O=opts.map(([d,m])=>{let z=0;for(let e=0;e<E.length;e++)if(m>>e&1)z|=1<<P[e];return [d,z]});let M=O.find(x=>x[0]===4)?.[1]||0;let key=JSON.stringify([b,n,q,O]);if(!profiles.has(key))profiles.set(key,{b,n,q,M,opts:O})}
 }
 for(let w of words){check(w,0);if(maxTerm>=1)check([-1,...w],1);if(maxTerm>=2)for(let v of all)check([-1,...w,-1,...v],2)}
 return {t,counts,words:words.length,allWords:all.length,tests,surv,max,profiles:[...profiles.values()]}
}
function markedRunProfiles(t=4){
 const K=hubTools(t),E=K.E,perms=[];function perm(p){if(p.length===t){perms.push(p);return}for(let j=0;j<t;j++)if(!p.includes(j))perm([...p,j])}perm([]);
 function bad(w){let n=w.length,N=n+t,adj=new Int32Array(N);function edge(a,b){adj[a]|=1<<b;adj[b]|=1<<a}for(let i=0;i<n;i++){if(i)edge(i-1,i);edge(i,n+w[i])}for(let D of [4,8,16])if(D<=N)for(let s=0;s<N;s++){let valid=((1<<N)-1)&~((1<<(s+1))-1);function dfs(v,k,seen){if(k===D-1)return !!(adj[v]>>s&1);let nb=adj[v]&valid&~seen;while(nb){let b=nb&-nb;nb^=b;if(dfs(31-Math.clz32(b),k+1,seen|b))return true}return false}if(dfs(s,0,1<<s))return true}return false}
 let W=[[]],profiles=new Map();for(let n=0;n<=12&&W.length;n++){let newW=[];for(let w of W){if(n>=3){let O=new Int32Array(n+2);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(w[i]!==w[j])O[j-i+2]|=1<<K.idx[w[i]][w[j]];
 let masks=new Set(),q=Math.floor(n/3);function pack(pos,k,M){if(k===q){masks.add(M);return}for(let j=pos;j+3*(q-k)<=n;j++){let a=w[j],b=w[j+2];if(a!==b)pack(j+3,k+1,M|1<<K.idx[a][b])}}pack(0,0,0);
 for(let P of perms){function map(m){let z=0;for(let i=0;i<E.length;i++)if(m>>i&1){let [a,b]=E[i];z|=1<<K.idx[P[a]][P[b]]}return z}
 let opts=[];for(let d=3;d<O.length;d++)if(O[d])opts.push([d,map(O[d])]);
 let ms=[...masks].map(map).sort((a,b)=>a-b),key=JSON.stringify([n,opts,ms]);if(!profiles.has(key))profiles.set(key,{n,q,opts,masks:ms})}
 }let used=n?Math.max(...w)+1:0;for(let j=0;j<Math.min(t,used+1);j++){let z=[...w,j];if(!bad(z))newW.push(z)}}W=newW}
 return [...profiles.values()]
}
function branchCap238(K,G2,G4,opts,H,B){
 const E=K.E,t=4,pop=K.pop;
 let cliques=[];for(let S=0;S<1<<t;S++){let k=pop(S);if(k<2)continue;let mask=0;for(let e=0;e<E.length;e++){let [a,b]=E[e];if((S>>a&1)&&(S>>b&1))mask|=1<<e}if(!(mask&~H))cliques.push({S,mask,k})}
 const cycles=K.cycles,base=Array.from({length:E.length},(_,e)=>{let A=[];if(G2>>e&1)A.push({w:2,k:-1,e});if(G4>>e&1)A.push({w:4,k:-1,e});for(let k=0;k<opts.length;k++)for(let [w,m] of opts[k])if(m>>e&1)A.push({w,k,e});return A});
 let best=0,checked=0,shareChecks=0;
 function optimize(C,gain,duplicates){
  if(gain-duplicates<=best)return;checked++;
  let n=C.length,sets=base.map(a=>[...a]),branchStart=opts.length;
  for(let j=0;j<n;j++)for(let e=0;e<E.length;e++)if(C[j].mask>>e&1)sets[e].push({w:4,k:branchStart+j,e});
  let share=Array.from({length:n},()=>new Int8Array(n).fill(-1)),busy=new Uint8Array(n),seen=new Set();
  function isBranch(x){return x.k>=branchStart}
  function overlaps(x,y){if(!isBranch(x)||!isBranch(y))return false;let a=x.k-branchStart,b=y.k-branchStart,l=share[a][b];if(l<0)return false;return E[x.e].includes(l)&&E[y.e].includes(l)}
  function okPair(x,y){return (x.k<0||y.k<0||x.k!==y.k)&&!overlaps(x,y)}
  function pow(x){return x>0&&!(x&(x-1))}
  function conflict(){
   for(let A of sets)for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++)if(okPair(A[i],A[j])&&pow(A[i].w+A[j].w))return [A[i],A[j]];
   for(let c of cycles){let P=[];function dfs(i,sum){if(i===c.length)return pow(sum)?[...P]:null;for(let x of sets[c[i]])if(P.every(y=>okPair(x,y))){P.push(x);let ans=dfs(i+1,sum+x.w);if(ans)return ans;P.pop()}return null}let ans=dfs(0,0);if(ans)return ans}
   return null
  }
  function shapeOK(){let adj=Array.from({length:n},()=>[]);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(share[i][j]>=0){adj[i].push(j);adj[j].push(i)}
   for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(adj[i].filter(v=>adj[j].includes(v)).length>=2)return false;
   let seen=new Set();for(let i=0;i<n;i++)if(!seen.has(i)){let P=[i];seen.add(i);let deg=0;for(let v of P){deg+=adj[v].length;for(let w of adj[v])if(!seen.has(w)){seen.add(w);P.push(w)}}if(deg>2*P.length)return false}return true
  }
  function search(s){
   if(gain-s<=best)return;let key=share.map(a=>Array.from(a).join(",")).join(";");if(seen.has(key))return;seen.add(key);shareChecks++;
   let P=conflict();if(!P){best=Math.max(best,gain-s);return}
   let choices=[];for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){let x=P[i],y=P[j];if(!isBranch(x)||!isBranch(y))continue;let a=x.k-branchStart,b=y.k-branchStart;if(share[a][b]>=0)continue;for(let l of E[x.e])if(E[y.e].includes(l)&&!(busy[a]>>l&1)&&!(busy[b]>>l&1))choices.push([a,b,l])}
   for(let [a,b,l] of choices){share[a][b]=share[b][a]=l;busy[a]|=1<<l;busy[b]|=1<<l;if(shapeOK())search(s+1);share[a][b]=share[b][a]=-1;busy[a]^=1<<l;busy[b]^=1<<l}
  }search(0)
 }
 function rec(i,left,C,once,twice,gain,duplicates){optimize(C,gain,duplicates);if(!left)return;for(let j=i;j<cliques.length;j++){let x=cliques[j];if(x.mask&twice||C.some(y=>pop(x.S&y.S)>2))continue;rec(j,left-1,[...C,x],once|x.mask,twice|(once&x.mask),gain+x.k-1,duplicates+pop(once&x.mask))}}
 rec(0,B,[],0,0,0,0);return {cap:B+best,checked,shareChecks}
}
function allPure238(pure,t=4){
 const K=hubTools(t),E=K.E,perms=[],W=markedRunProfiles(t),byMask=Array.from({length:K.limit},()=>[]);for(let w of W)for(let m of w.masks)if(K.pop(m)===w.q)byMask[m].push(w);for(let A of byMask)A.sort((a,b)=>b.n-a.n);let runTests=0,runRejected=0,runBounds=0,branchChecks=0,shareChecks=0,capImproved=0;function perm(p){if(p.length===t){perms.push(p);return}for(let j=0;j<t;j++)if(!p.includes(j))perm([...p,j])}perm([]);
 const maps=perms.map(p=>E.map(([a,b])=>K.idx[p[a]][p[b]]));
 function mapMask(m,P){let r=0;for(let i=0;i<E.length;i++)if(m>>i&1)r|=1<<P[i];return r}
 function canonical(a,b){let key=a*K.limit+b;return maps.every(P=>mapMask(a,P)*K.limit+mapMask(b,P)>=key)}
 let record={},max=0,byM={},byPure={},m0=[],scaffolds=0,catalogTests=0,comboCount=0,arithCount=0;
 for(let G2=0;G2<K.limit;G2++){if(!K.good(G2,0))continue;let m=K.pop(G2);
  for(let G4=0;G4<K.limit;G4++){if(!K.good(G2,G4)||!canonical(G2,G4))continue;scaffolds++;let q=K.pop(G4);
   const pool=pure.profiles.filter(C=>{catalogTests++;return !(C.M&G4)&&K.good(G2,G4,[C.opts])});
   function evaluate(opts,Cn,bC,M){let H=K.avail(G2,G4,opts);comboCount++;let maxima={},memo={0:0};for(let mask=G4;mask;mask=(mask-1)&G4){maxima[mask]=-Infinity;for(let w of byMask[mask]){runTests++;if(K.good(G2,G4^mask,[...opts,w.opts])){maxima[mask]=w.n-2;break}}}function dp(mask){if(mask in memo)return memo[mask];let best=-Infinity,bit=mask&-mask;for(let s=mask;s;s=(s-1)&mask)if(s&bit)best=Math.max(best,maxima[s]+dp(mask^s));return memo[mask]=best}let extra=dp(G4);if(extra===-Infinity){runRejected++;return}let capCache={};function exactCap(B){if(!(B in capCache)){let r=branchCap238(K,G2,G4,opts,H,B);capCache[B]=r.cap;branchChecks+=r.checked;shareChecks+=r.shareChecks;if(r.cap<K.cap(H,B))capImproved++}return capCache[B]}
let runDelta=3*q-extra;if(runDelta>0)runBounds++;
     let p=K.pop(M);
     for(let e=0;e<=2;e++)for(let b=bC;b<=2-e;b++)for(let I=0;I<=m;I++){let L=m+e-I,bN=b-bC;for(let ct=0;ct<=L/2;ct++)for(let B=0;B<=L-2*ct;B++){
       let delta=Math.max(runDelta,0,2*B+L-2*ct-exactCap(B));
       let D=3*q+2*(L+B-ct)+3*bN-e-delta;if(D<0)continue;
       let n=t+Cn+I+L+B+D;arithCount++;let k=m+":"+opts.length;byPure[k]=Math.max(byPure[k]||0,n);byM[m]=Math.max(byM[m]||0,n);if(m===0&&n>=24&&m0.length<30)m0.push({G2,G4,H,m,q,e,b,I,ct,B,D,delta,Cn,bC,M,opts});
       if(n>max){max=n;record={G2,G4,H,m,q,e,b,I,ct,B,D,delta,Cn,bC,M,opts}}
     }}
   }
   function rec(i,opts,Cn,bC,M){evaluate(opts,Cn,bC,M);for(let j=i;j<pool.length;j++){let C=pool[j];if((C.M&M)||bC+C.b>2)continue;let O=[...opts,C.opts];if(!K.good(G2,G4,O))continue;rec(j+1,O,Cn+C.n,bC+C.b,M|C.M)}}
   rec(0,[],0,0,0)
  }
 }
 return {t,max,record,byM,byPure,m0,scaffolds,catalogTests,comboCount,arithCount,runTests,runRejected,runBounds,branchChecks,shareChecks,capImproved}
}
function m0Equality238(){
 const K=hubTools(4),G4=7,O=[[[3,56],[4,56],[5,56],[6,56]]],Nmax=4+2+13,by=Array.from({length:12},()=>[]);
 function pathBad(adj,n,s,t,len){if(len<1||len>=n)return false;function dfs(v,d,seen){if(v===t)return d===len;if(d===len)return false;let nb=adj[v]&~seen;while(nb){let bit=nb&-nb;nb^=bit;if(dfs(31-Math.clz32(bit),d+1,seen|bit))return true}return false}return dfs(s,0,1<<s)}
 function graphBad(adj,n){for(let D of [4,8,16])if(D<=n)for(let s=0;s<n;s++){let valid=((1<<n)-1)&~((1<<(s+1))-1);function dfs(v,d,seen){if(d===D-1)return !!(adj[v]>>s&1);let nb=adj[v]&valid&~seen;while(nb){let bit=nb&-nb;nb^=bit;if(dfs(31-Math.clz32(bit),d+1,seen|bit))return true}return false}if(dfs(s,0,1<<s))return true}
  for(let u=1;u<=3;u++)for(let v=u+1;v<=3;v++)for(let D of [4,8,16,32])for(let w=3;w<=6;w++)if(pathBad(adj,n,u,v,D-w))return true;return false}
 function wordAdj(w){let n=4+w.length,adj=new Int32Array(n);function add(a,b){adj[a]|=1<<b;adj[b]|=1<<a}for(let j=0;j<w.length;j++){add(w[j],4+j);if(j)add(3+j,4+j)}return adj}
 let W=[[]],wordCounts=[];by[0].push({w:[],mask:0});
 for(let k=1;k<=11;k++){let next=[];for(let w of W)for(let j=0;j<4;j++){let z=[...w,j];if(!graphBad(wordAdj(z),4+k))next.push(z)}W=next;wordCounts[k]=W.length;for(let w of W){let q=Math.floor(k/3),masks=new Set();function rec(pos,i,M){if(i===q){masks.add(M);return}for(let j=pos;j+3*(q-i)<=k;j++){let a=w[j],b=w[j+2];if(a===b)continue;let bit=1<<K.idx[a][b];if(!(G4&bit)||(M&bit))continue;rec(j+3,i+1,M|bit)}}rec(0,0,0);for(let mask of masks)by[k].push({w,mask})}if(!W.length)break}
 let skeletons=[{name:"two loops",E:[[4,4],[5,5],[4,-1],[5,-1]]},{name:"parallel",E:[[4,5],[4,5],[4,-1],[5,-1]]},{name:"loop and branch",E:[[4,4],[4,5],[5,-1],[5,-1]]}],testedShapes=0,partial=0,completed=0,survivors=[];
 for(let S of skeletons)for(let a=0;a<=3;a++)for(let b=0;b<=3-a;b++)for(let c=0;c<=3-a-b;c++){
  let d=3-a-b-c,L=[3*a,3*b,3*c+2,3*d+2];if(S.name==="two loops"&&(L[0]<2||L[1]<2)||S.name==="loop and branch"&&L[0]<2)continue;
  if(L.some((x,i)=>!by[x]?.length))continue;testedShapes++;
  function add(adj,u,v){if(u===v||(adj[u]>>v&1))return false;adj[u]|=1<<v;adj[v]|=1<<u;return true}
  function rec(i,adj,n,mask,P){if(i===4){completed++;survivors.push({shape:S.name,L,P});return}
   for(let z of by[L[i]])if(!(mask&z.mask)){
    let A=adj.slice(),nn=n,u=S.E[i][0],v=S.E[i][1],good=true;
    for(let l of z.w){let x=nn++;if(!add(A,u,x)||!add(A,l,x)){good=false;break}u=x}
    if(v>=0&&good)good=add(A,u,v);
    if(!good)continue;partial++;if(graphBad(A,nn))continue;rec(i+1,A,nn,mask|z.mask,[...P,z.w])
   }
  }
  rec(0,new Int32Array(Nmax),6,0,[])
 }
 return {wordCounts,packedCounts:by.map(x=>x.length),testedShapes,partial,completed,survivors}
}

function main(){let P=pureCatalog238(4),R=allPure238(P);return {pureCatalog:{t:P.t,counts:P.counts,words:P.words,allWords:P.allWords,tests:P.tests,surv:P.surv,max:P.max,profiles:P.profiles.length,byTerm:[0,1,2].map(b=>P.profiles.filter(x=>x.b===b).length)},fourHubBound:R,m0Equality:m0Equality238()}}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(main(),null,2));
