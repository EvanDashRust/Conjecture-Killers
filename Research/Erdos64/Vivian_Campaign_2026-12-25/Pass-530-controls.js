// Pass 530 geometry and weighted-ledger controls. Synthetic graphs are not counterexamples.
let seed=530;
function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
const assert=(x,s)=>{if(!x)throw Error(s)};
function graph(n){return Array.from({length:n},()=>new Set())}
function add(g,a,b){if(a!==b){g[a].add(b);g[b].add(a)}}
function comps(g,vs){let left=new Set(vs),ret=[];while(left.size){let s=left.values().next().value;left.delete(s);let arr=[s];for(let i=0;i<arr.length;i++)for(let v of g[arr[i]])if(left.delete(v))arr.push(v);ret.push(arr)}return ret}
function three(g){let n=g.length;if(g.some(s=>s.size<3))return false;for(let a=0;a<n;a++)for(let b=a+1;b<n;b++){if(comps(g,Array.from({length:n},(_,i)=>i).filter(v=>v!==a&&v!==b)).length!==1)return false}return true}
function search(g,vs,s,t,visit){let allowed=new Set(vs),used=new Set([s]),path=[s],best=-1;function dfs(v){if(t===null||v===t){best=Math.max(best,path.length-1);if(visit)visit(path);if(v===t)return}for(let w of g[v])if(allowed.has(w)&&!used.has(w)){used.add(w);path.push(w);dfs(w);path.pop();used.delete(w)}}dfs(s);return best}
function maxPath(g,vs){return Math.max(...vs.map(s=>search(g,vs,s,null)))}
function check(g,H,U,s,t){
 let core=new Set(),m=search(g,U,s,t,P=>P.forEach(v=>core.add(v)));
 assert(m>=1,"connected roots");
 let R=[...core];assert(maxPath(g,R)<=4*m*m,"core max");
 let sides=comps(g,U.filter(v=>!core.has(v)));
 for(let F of sides){
  let set=new Set(F),boundary=new Set();
  for(let v of F)for(let w of g[v])if(!set.has(w))boundary.add(w);
  let bases=[...boundary].filter(v=>!H.includes(v)), Z=[...boundary].filter(v=>H.includes(v));
  assert(bases.length===1&&core.has(bases[0]),"one joint");
  assert(Z.length>=2,"true label count");let r=bases[0];let p=maxPath(g,F),z=g.length;
  let a=graph(g.length+1);
  for(let v of F){for(let w of g[v])if(set.has(w))add(a,v,w);if([...g[v]].some(w=>Z.includes(w)))add(a,v,z)}
  let V=[...F,z],cs=0,cz=0,same=0,allC=0,other=0;
  for(let x of V)search(a,V,x,null,P=>{
   if(P.length<3||!a[P[P.length-1]].has(x)||Math.min(...P)!==x||P[1]>P[P.length-1])return;
   let c=P.length;allC=Math.max(allC,c);
   if(!P.includes(z)){cs=Math.max(cs,c);return}
   let j=P.indexOf(z),lo=P[(j+c-1)%c],hi=P[(j+1)%c],L=[...g[lo]].filter(w=>Z.includes(w)),R=[...g[hi]].filter(w=>Z.includes(w));
   if(L.some(l=>R.some(h=>l!==h)))cz=Math.max(cz,c);else same=Math.max(same,c);
  });
  let longest=-1;
  for(let x of Z)for(let y of Z)if(x!==y)longest=Math.max(longest,search(g,[...F,x,y],x,y));
  // Remove any direct label-label edge from the price test: at least one true two-label
  // route with nonempty interior exists by connectedness of F and distinct contacts.
  assert(longest>=2,"nonempty return");
  if(F.length>=2){assert(allC*allC>=p,"vine circumference lower bound")}
  assert(2*longest>=allC&&4*longest*longest>=p,"route bound");
  totals.sides++;if(F.length>=3)totals.large++;
  if(cs)totals.interiorCycles++;if(cz)totals.distinctLabelCycles++;if(same)totals.sameLabelCycles++;
  totals.maxP=Math.max(totals.maxP,p);
 }
 totals.chambers++;
}
let totals={chambers:0,sides:0,large:0,interiorCycles:0,distinctLabelCycles:0,sameLabelCycles:0,maxP:0};
for(let z=0;z<4500;z++){
 let n=7+Math.floor(rand()*5),g=graph(n);
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand()<0.36)add(g,i,j);
 if(!three(g))continue;
 let h=2+Math.floor(rand()*3),H=Array.from({length:h},(_,i)=>i),rest=Array.from({length:n-h},(_,i)=>h+i);
 for(let U of comps(g,rest))if(U.length>1){let s=U[0],t=U[1+Math.floor(rand()*(U.length-1))];check(g,H,U,s,t)}
}
// Construct a real long hanging side with one joint, and two shared labels.
// The filter rejects all graphs that are not 3-connected.
for(let trial=0;trial<1200;trial++){
 let n=9+Math.floor(rand()*3),g=graph(n),H=[0,1],U=Array.from({length:n-2},(_,i)=>i+2),F=U.slice(3);
 add(g,0,1);add(g,2,3);add(g,3,4);
 for(let v of [2,3,4]){add(g,v,0);add(g,v,1)}
 add(g,3,F[Math.floor(rand()*F.length)]);
 for(let i=1;i<F.length;i++)add(g,F[i-1],F[i]);
 for(let i=0;i<F.length;i++)for(let j=i+2;j<F.length;j++)if(rand()<0.22)add(g,F[i],F[j]);
 for(let v of F){if(rand()<0.62)add(g,v,0);if(rand()<0.62)add(g,v,1)}
 if(three(g))check(g,H,U,2,4)
}
assert(totals.sameLabelCycles>0&&totals.large>0,"geometry coverage");
console.log(JSON.stringify(totals));
let ledgers=0;
for(let r=0;r<1000;r++){
 let h=BigInt(Math.floor(rand()*200)+1),K=1+Math.floor(rand()*9),sum=0n,Q=0n;
 for(let k=0;k<=K;k++){
  if(rand()<0.2)continue;
  let q=BigInt(Math.floor(rand()*300)),coeff=BigInt(1+Math.floor(rand()*1000));
  let max=(h+q)*(1n<<BigInt(260*(k+1)));
  let m=max*coeff/1000n;
  assert(m<=max,"class inequality");Q+=q;
  sum+=m*(1n<<BigInt(261*(K-k)));
 }
 let rhs=(1n<<260n)*(2n*h+Q)*(1n<<BigInt(261*K));
 assert(sum<=rhs,"shared geometric ledger");ledgers++;
}
console.log(JSON.stringify({ledgers,statement:"Class-scale weighted sum bounded by 2^260 (2h+sum Q), before absolute constant."}));
