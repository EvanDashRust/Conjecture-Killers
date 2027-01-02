// Pass 997: genuine mixed-cycle splice and cheap-wave growth arithmetic.
const assert=(x,s)=>{if(!x)throw Error(s)};
function adj(n,E){let A=Array.from({length:n},()=>[]);for(const [a,b] of E){A[a].push(b);A[b].push(a)}return A}
function paths(A,s,t){let out=[];function f(v,P){if(v===t){out.push(P);return}for(let w of A[v])if(!P.includes(w))f(w,[...P,w])}f(s,[s]);return out}
let tests=0,splices=0;
// A witnessed proper s,t path and a real internal cycle meeting it.
// Check every off-path edge of that cycle can be included by one arc splice.
for(let mask=0;mask<64;mask++){
 let P=[0,1,2,3,4,5],E=P.slice(1).map((v,i)=>[P[i],v]),C=[1,...((mask&1)?[6]:[]),2,...((mask&2)?[7]:[]),3,...((mask&4)?[8]:[]),4,...((mask&8)?[9]:[])];
 if(C.length<4)continue;for(let i=0;i<C.length;i++)E.push([C[i],C[(i+1)%C.length]]);
 let A=adj(10,E),hits=C.map((v,i)=>P.includes(v)?i:-1).filter(i=>i>=0);if(hits.length<2)continue;tests++;
 for(let k=0;k<hits.length;k++){let a=hits[k],b=hits[(k+1)%hits.length],R=[C[a]];while(a!==b){a=(a+1)%C.length;R.push(C[a])}
  let x=P.indexOf(R[0]),y=P.indexOf(R.at(-1));if(x>y){R.reverse();[x,y]=[y,x]}let T=P.slice(0,x).concat(R,P.slice(y+1));assert(new Set(T).size===T.length,'simple splice');assert(T.every((v,i)=>!i||A[T[i-1]].includes(v)),'actual witness edges');assert(T.length-1<=P.length+C.length-1,'bounded new path');splices++}
}
let growth=0;for(let C=1;C<=40;C++)for(let n=6*C;n<=10*6*C;n+=3){let z=Math.ceil(n/C)-1,b=z-2;if(b<n/(2*C)-1e-12)throw Error('missing count');assert(b/2>=n/(4*C),'edge gain');for(let e=n-1;e<=2*n;e++)assert((e+n/(4*C))/e>=1+1/(8*C)-1e-12,'growth factor');growth++}
console.log('Witness splice controls '+tests+'; actual simple arc replacements '+splices+'; edge-growth ledgers '+growth);assert(tests&&splices&&growth,'nonvacuity');console.log('All controls passed. Short-rank and bounded private inputs remain conditional.');
