// Pass 462 finite controls: node Pass-462-controls.js
let seed=4622026;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n)}
function ok(v,s){if(!v)throw Error(s)}
const R={menuCases:0,integerIntervalValues:0,qualifyingPackCases:0,bandTests:0,sameBandTests:0,distinctBandTests:0,graphCases:0,edgePathChecks:0};
function sum(A,B){let t=new Set();for(const a of A)for(const b of B)t.add(a+b);return [...t].sort((a,b)=>a-b)}
for(let t=0;t<3500;t++){
 const n=2+rnd(11),M=[];let min=0,max=0,G=1;
 for(let i=0;i<n;i++){let l=1+rnd(12),a=[l,l+1];for(let j=0;j<rnd(6);j++)a.push(a[a.length-1]+1+rnd(n));M.push(a);min+=a[0];max+=a[a.length-1];for(let j=1;j<a.length;j++)G=Math.max(G,a[j]-a[j-1])}
 const r=Math.max(0,G-1);if(r>n)continue;
 const order=[...M.keys()].sort((i,j)=>(M[i].at(-1)-M[i][0])-(M[j].at(-1)-M[j][0])),seedSet=new Set(order.slice(0,r));
 let U=[0],lo=0,hi=0,loss=0;
 for(let i=0;i<n;i++){const a=M[i];lo+=a[0];if(seedSet.has(i)){hi+=a[1];loss+=a.at(-1)-a[1]}else hi+=a.at(-1);U=sum(U,a)}
 const S=new Set(U);for(let v=lo;v<=hi;v++){ok(S.has(v),"absorbed interval");R.integerIntervalValues++}
 ok(max-hi===loss&&lo===min&&loss<=r*(max-min)/n+1e-8,"seed loss bound");R.menuCases++;
}
for(let t=0;t<10000;t++){
 const n=1+rnd(30),g=1+rnd(40),W=Array.from({length:n},()=>1+rnd(50));const packs=[];let cur=[],s=0;
 for(let i=0;i<n;i++){cur.push(i);s+=W[i];if(s>=g){packs.push(cur);cur=[];s=0}}
 if(packs.length<2) {
   // General existence of two disjoint seeds if total minus greatest >=2g.
   let sorted=W.slice().sort((a,b)=>a-b),a=0,i=0;while(i<n&&a<g)a+=sorted[i++];
   if(a>=g)ok(sorted.slice(i).reduce((x,y)=>x+y,0)<g||packs.length===1,"partition test");
   if(W.reduce((x,y)=>x+y,0)-Math.max(...W)>=2*g)ok(packs.length>=2,"two seeds necessary");
 }
 const cost=packs.map(P=>P.reduce((a,i)=>a+W[i],0));if(cost.length)ok(Math.min(...cost)<=W.reduce((a,b)=>a+b,0)/packs.length,"cheapest pack");R.qualifyingPackCases++;
}
for(let l=1;l<=300;l++){
 const bands=new Map(),V=[];
 for(let q=1;q<=1000;q++){
   let d=2;while(d*2<l+q)d*=2; // handle equality by direct scan
   let forbidden=false;for(let x=4;x<=2*l+1+q;x*=2)if(l+q<=x)forbidden=true;
   let valid=false,prev=0;for(let x=2;x<=l+q;x*=2){let s=x-l;if(s+1<=q&&q<=2*s-2){valid=true;prev=x}}
   if(l+q<3)continue;ok(valid===!forbidden,"dyadic band formula");R.bandTests++;
   if(valid){V.push([q,prev]);if(!bands.has(prev))bands.set(prev,[]);bands.get(prev).push(q)}
 }
 for(const B of bands.values()){ok(B.at(-1)<=2*B[0]-4,"single band bound");R.sameBandTests++}
 for(let i=1;i<V.length;i++)if(V[i][1]!==V[i-1][1]){ok(V[i][0]-V[i-1][0]>=l+3,"gap between bands");R.distinctBandTests++}
}
function reach(A,V,s){let seen=new Set(),Q=[s];for(let i=0;i<Q.length;i++){let v=Q[i];if(seen.has(v))continue;seen.add(v);for(const w of A[v])if(V.has(w)&&!seen.has(w))Q.push(w)}return seen}
for(let t=0;t<1500;t++){
 const n=4+rnd(4),A=Array.from({length:n},()=>new Set()),V=new Set(Array.from({length:n},(_,i)=>i));
 function edge(i,j){A[i].add(j);A[j].add(i)}
 for(let i=0;i<n;i++)edge(i,(i+1)%n);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd(4)===0)edge(i,j);
 if([...V].some(v=>reach(A,new Set([...V].filter(w=>w!==v)),v===0?1:0).size!==n-1))continue;
 let circ=0;for(let s=0;s<n;s++){function walk(v,seen,len){for(const w of A[v])if(w===s&&len>=3)circ=Math.max(circ,len);else if(w>s&&!seen.has(w)){seen.add(w);walk(w,seen,len+1);seen.delete(w)}}walk(s,new Set([s]),1)}
 for(let a=0;a<n;a++)for(const b of A[a])if(a<b){let best=0;function dfs(v,seen,len){if(v===b){best=Math.max(best,len);return}for(const w of A[v])if(!(v===a&&w===b)&&!seen.has(w)){seen.add(w);dfs(w,seen,len+1);seen.delete(w)}}dfs(a,new Set([a]),0);ok(2*best>=circ,"outside path versus circumference");R.edgePathChecks++}
 R.graphCases++;
}
R.note="Synthetic integer arithmetic and finite graph wiring controls, not a verification of Mabel's vanishing-gaps proof or the signed comparison.";
console.log(JSON.stringify(R,null,2));
