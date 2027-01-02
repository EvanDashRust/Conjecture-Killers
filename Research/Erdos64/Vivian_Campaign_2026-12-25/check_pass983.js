// Pass 983: exact quotient cycle versus physical-path controls.
// Fixtures are NOT asserted to be minimum counterexamples.
const assert=(x,s)=>{if(!x)throw Error(s)};
const adj=(n,es)=>{const a=Array.from({length:n},()=>new Set());for(const [i,j] of es){if(i===j)continue;a[i].add(j);a[j].add(i)}return a};
const power=x=>x>=4&&Number.isInteger(Math.log2(x));
function cycle(a){const n=a.length;for(let s=0;s<n;s++){const rec=(v,seen,l)=>{for(const w of a[v]){if(w===s&&power(l+1))return true;if(w>s&&!(seen&(1<<w))&&l+1<n&&rec(w,seen|(1<<w),l+1))return true}return false};if(rec(s,1<<s,0))return true}return false}
function repaired(n,es,S,bits){let f=new Set(S.filter((w,i)=>!(bits>>i&1)));let e=es.map(([a,b])=>[f.has(a)?0:a,f.has(b)?0:b]);for(const w of S)if(!f.has(w))e.push([0,w]);return adj(n,e)}
function predicted(a,S,bits){const phase=new Map([[0,0],...S.map((w,i)=>[w,bits>>i&1])]);const starts=[0,...S];let hits=0;for(const s of starts){const rec=(v,seen,l)=>{for(const w of a[v]){if(seen&(1<<w))continue;if(phase.has(w)&&w!==s&&power(l+1+phase.get(s)+phase.get(w)))return true;if(w===0||(phase.has(w)&&!phase.get(w)))continue;if(rec(w,seen|(1<<w),l+1))return true}return false};if(rec(s,1<<s,0))return true}return false}
let fixtures=0,assignments=0,doubles=0,yes=0,no=0;
const C=[4,5,6,7], pairs=[];for(let i=0;i<C.length;i++)for(let j=i+1;j<C.length;j++)pairs.push([C[i],C[j]]);
const extra=[];for(const i of [0,...C])for(const j of C)if(i<j)extra.push([i,j]);
for(let i=0;i<pairs.length;i++)for(let j=i+1;j<pairs.length;j++)for(let k=j+1;k<pairs.length;k++){
 const S=[1,2,3],base=[];[i,j,k].forEach((p,v)=>pairs[p].forEach(t=>base.push([v+1,t])));
 for(let m=0;m<(1<<extra.length);m++){
  const es=base.concat(extra.filter((_,z)=>m>>z&1)),a=adj(8,es);if(cycle(a))continue;fixtures++;
  if(C.some(t=>S.filter(w=>a[t].has(w)).length>1))doubles++;
  for(let b=0;b<8;b++){let c=cycle(repaired(8,es,S,b)),p=predicted(a,S,b);assert(c===p,'literal quotient mismatch');assignments++;c?yes++:no++}
 }
}
assert(yes&&no&&doubles,'nonvacuous fixture');
console.log('Dyadic-free residual fixtures: '+fixtures+'; shared-neighbor fixtures: '+doubles);
console.log('Exact path/quotient assignments: '+assignments+'; dyadic '+yes+'; clean '+no);
// Deterministic capacity + independence tests, with computed full degree
// bounds and occasional edges among the marked sites.
let seed=123456789;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
let cases=0,total=0,kept=0,foldChecks=0;
for(let iter=0;iter<3000;iter++){
 const m=3+rnd(40),t=3+rnd(15),W=Array.from({length:m},(_,i)=>i+1),T=Array.from({length:t},(_,i)=>m+1+i),e=[];
 let matched=new Set();for(let i=0;i+1<m;i++){if(!matched.has(W[i])&&!matched.has(W[i+1])&&rnd(3)===0){e.push([W[i],W[i+1]]);matched.add(W[i]);matched.add(W[i+1])}}
 for(const w of W){let z=T[rnd(t)];e.push([w,z]);if(!matched.has(w)){let u;do{u=T[rnd(t)]}while(u===z);e.push([w,u])}}
 const a=adj(m+t+1,e),b=new Map(),eligible=new Set(W);
 for(const v of [...W,...T]){const xEdge=W.includes(v)?0:rnd(2);const d=Math.max(3,a[v].size+xEdge+rnd(3));b.set(v,d-2-xEdge)}
 for(const w of W)if([...a[w]].some(v=>b.get(v)===0))eligible.delete(w);
 const S=new Set(),load=new Map();for(const w of eligible){if([...a[w]].some(v=>S.has(v)||(load.get(v)||0)>=b.get(v)))continue;S.add(w);for(const v of a[w])load.set(v,(load.get(v)||0)+1)}
 assert(7*S.size>=eligible.size,'selection factor');
 for(const w of S){assert([...a[w]].every(v=>!S.has(v)),'independence')}
 for(const [v,l] of load)assert(l<=b.get(v),'capacity');
 // Every subselection satisfies the same capacity; test simultaneous random
 // folds and exact degree loss bound at every surviving neighbour.
 for(let i=0;i<10;i++){let F=new Set([...S].filter(()=>rnd(2)===0));for(const [v,l] of load){let f=[...a[v]].filter(w=>F.has(w)).length;assert(f<=b.get(v),'subset capacity');foldChecks++}}
 cases++;total+=eligible.size;kept+=S.size;
}
console.log('Greedy capacity/independence fixtures: '+cases+'; eligible '+total+'; kept '+kept+'; subset load checks '+foldChecks);
console.log('All finite controls passed. No fixture is asserted to realize a true minimum.');
