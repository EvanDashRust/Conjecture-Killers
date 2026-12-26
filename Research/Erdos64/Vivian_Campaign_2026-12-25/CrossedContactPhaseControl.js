// Pass 188: weighted private rail topology, exact path price and overlap checks.
let seed=188112;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function shuffle(a){for(let i=a.length-1;i;i--){let j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]]}return a}
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){let x=a%b;a=b;b=x}return a}
function W(X){X=X.slice().sort((a,b)=>a-b);if(X.length%2)throw Error("odd set");let w=0;for(let i=0;i<X.length;i+=2)w+=X[i+1]-X[i];return w}
function at(e,r){if(e.t===r)return e.x;if(e.h===r)return e.y;throw Error("not incident")}
function group(E){let a=new Map();for(let e of E){let k=e.t+":"+e.h;if(!a.has(k))a.set(k,[]);a.get(k).push(e)}return [...a.values()]}
function priceIdentity(R,E,S,cost,stats){let G=group(S),O=[],F=[];for(let z of G){if(z.length%2){O.push(z[0]);z=z.slice(1)}if(z.length)F.push(z)}
let physicalGain=cost-R[0],formal=S.reduce((a,e)=>a+e.p,0);for(let i=0;i<R.length;i++)formal+=(i===0?-1:1)*W(S.filter(e=>e.t===i||e.h===i).map(e=>at(e,i)));if(formal!==physicalGain)throw Error("formal price");
let base=O.reduce((a,e)=>a+e.p,0);for(let i=0;i<R.length;i++)base+=(i===0?-1:1)*W(O.filter(e=>e.t===i||e.h===i).map(e=>at(e,i)));let residual=0,overlap=0;
for(let z of F){let a=z[0];residual+=z.reduce((w,e)=>w+e.p,0)+W(z.map(e=>e.x))-W(z.map(e=>e.y))}
for(let i=0;i<R.length;i++){let coords=[0,R[i],...S.filter(e=>e.t===i||e.h===i).map(e=>at(e,i))].sort((a,b)=>a-b);
for(let j=0;j+1<coords.length;j++){let x=coords[j],l=coords[j+1]-x,b=O.filter(e=>(e.t===i||e.h===i)&&at(e,i)<=x).length%2,I=0,U=0;
for(let z of F){if(z[0].h===i)I+=z.filter(e=>e.y<=x).length%2;if(z[0].t===i)U+=z.filter(e=>e.x<=x).length%2}let d=(i===0?-1:1)*(((b+I+U)%2)-b)+I-U;if(d%2)throw Error("odd overlap");overlap+=l*d}}
if(base+residual+overlap!==physicalGain)throw Error("overlap identity");
stats.paths++;if(O.length)stats.nonemptyBackbone++;if(overlap)stats.nonzeroOverlap++;return{base,residual,overlap,odd:O.length}}
function graph(R,E){let next=0,C=R.map((l,r)=>[0,l,...E.filter(e=>e.t===r||e.h===r).map(e=>at(e,r))].sort((a,b)=>a-b)),ids=C.map((c,r)=>{let z=new Map();for(let x of c){if(z.has(x))throw Error("duplicate contact");z.set(x,next++)}return z}),a=Array.from({length:next},()=>[]);
function add(u,v,w,ear=-1){a[u].push({to:v,w,ear});a[v].push({to:u,w,ear})}
for(let i=0;i<R.length;i++)for(let j=1;j<C[i].length;j++)add(ids[i].get(C[i][j-1]),ids[i].get(C[i][j]),C[i][j]-C[i][j-1]);
for(let i=0;i<E.length;i++){let e=E[i];add(ids[e.t].get(e.x),ids[e.h].get(e.y),e.p,i)}
return{a,s:ids[0].get(0),t:ids[0].get(R[0])}}
function enumerate(R,E,fn){let{a,s,t}=graph(R,E),used=new Uint8Array(a.length),stack=[];used[s]=1;
function visit(v,w){if(v===t){fn(w,stack.map(j=>E[j]));return}for(let e of a[v])if(!used[e.to]){used[e.to]=1;if(e.ear>=0)stack.push(e.ear);visit(e.to,w+e.w);if(e.ear>=0)stack.pop();used[e.to]=0}}
visit(s,0)}
function pairGcd(E){let g=0;for(let z of group(E))for(let i=0;i<z.length;i++)for(let j=i+1;j<z.length;j++){let a=z[i],b=z[j];g=gcd(g,a.p+b.p+Math.abs(a.x-b.x)-Math.abs(a.y-b.y))}return g}
let stats={systems:0,paths:0,poor:0,middlePairs:0,poorMiddleChecks:0};
for(let t=0;t<600;t++){let r=2+rnd(4),R=Array(r).fill(100),E=[],n=0;let counts=Array.from({length:r-1},()=>2+rnd(3)),Y=shuffle(Array.from({length:counts.reduce((a,b)=>a+b,0)},(_,i)=>2+3*i)),h=3+rnd(7);
for(let v=1;v<r;v++){let ys=Y.slice(n,n+counts[v-1]).sort((a,b)=>a-b);n+=ys.length;for(let i=0;i<ys.length;i++){let x=2+i*20+(t%2===0?((ys[i]-2-i*20)%h+h)%h:rnd(9)),p=t%2===0?h*(1+rnd(2)):1+rnd(9);E.push({t:v,h:0,x,y:ys[i],p})}}
let g=0,P=new Set;enumerate(R,E,(w,S)=>{g=gcd(g,w-R[0]);P.add(w);stats.paths++});if(g>2||g===0)stats.poor++;
let G=group(E);for(let i=0;i<G.length;i++)for(let j=i+1;j<G.length;j++){let A=G[i].slice().sort((a,b)=>a.y-b.y),B=G[j].slice().sort((a,b)=>a.y-b.y);for(let a of A)for(let b of B){if(!(B[0].y<a.y&&a.y<B.at(-1).y&&A[0].y<b.y&&b.y<A.at(-1).y))continue;let L=a.y<b.y?B[0]:A[0],l=a.y<b.y?a:b,r=a.y<b.y?b:a,U=a.y<b.y?A.at(-1):B.at(-1);let D1=L.p+r.p+Math.abs(L.x-r.x)-(r.y-L.y),D2=l.p+U.p+Math.abs(l.x-U.x)-(U.y-l.y),gain=D1+D2+2*(r.y-l.y);if(!P.has(R[0]+gain))throw Error("missing actual mixed path");stats.middlePairs++;if(g>2||g===0){if(g?2*(r.y-l.y)%g:r.y!==l.y)throw Error("phase");stats.poorMiddleChecks++}}}
stats.systems++}
console.log(JSON.stringify(stats,null,2));