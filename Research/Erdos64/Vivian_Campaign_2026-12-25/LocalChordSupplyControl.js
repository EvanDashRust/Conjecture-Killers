// Exact terminal-price GCD of a single rail with disjoint extra chord paths.
// Positive integer weights represent physically disjoint subdivisions.
// Dynamic programming tracks partial components and a price-set (representative,gcd).
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){let x=a%b;a=b;b=x}return a}
function exact(x,M){const n=x.length,edges=[],ins=Array.from({length:n},()=>[]),outs=Array.from({length:n},()=>[]);function add(i,j,w){let id=edges.length;edges.push({i,j,w});outs[i].push(id);ins[j].push(id)}
for(let i=1;i<n;i++)add(i-1,i,x[i]-x[i-1]);for(let [i,j,p] of M)add(i,j,p);
let states=new Map([["",{pairs:[],b:0,g:0,min:0,max:0}]]),peak=1,transitions=0,visits=0;
const sentinel=-1;function key(P){return P.map(([a,b])=>[Math.min(a,b),Math.max(a,b)]).sort((x,y)=>x[0]-y[0]||x[1]-y[1]).map(p=>p.join(":")).join(";")}
for(let v=0;v<n;v++){let next=new Map();for(let o of states.values()){visits++;let A=o.pairs.flat(),I=ins[v].filter(e=>A.includes(e));for(let mask=0;mask<(1<<outs[v].length);mask++){let O=outs[v].filter((_,i)=>mask&(1<<i)),degree=I.length+O.length;if(v===0||v===n-1){if(degree!==1)continue}else if(degree!==0&&degree!==2)continue;
let P=o.pairs.map(p=>p.slice()),valid=true;function partner(e){let j=P.findIndex(p=>p.includes(e));if(j<0)throw Error("missing incoming");let p=P.splice(j,1)[0];return p[0]===e?p[1]:p[0]}
if(v===0){if(I.length||O.length!==1)throw Error("source");P.push([sentinel,O[0]])}
else if(v===n-1){if(O.length||I.length!==1)throw Error("sink");let u=partner(I[0]);if(u!==sentinel||P.length)valid=false}
else if(I.length===0&&O.length===2)P.push(O);
else if(I.length===1&&O.length===1)P.push([partner(I[0]),O[0]]);
else if(I.length===2){let u=partner(I[0]);if(u===I[1])valid=false;else P.push([u,partner(I[1])]);}
if(!valid)continue;let cost=O.reduce((s,i)=>s+edges[i].w,0),k=key(P),b=o.b+cost,old=next.get(k);transitions++;if(old){old.g=gcd(gcd(old.g,o.g),old.b-b);old.min=Math.min(old.min,o.min+cost);old.max=Math.max(old.max,o.max+cost)}else next.set(k,{pairs:P,b,g:o.g,min:o.min+cost,max:o.max+cost});
}}states=next;peak=Math.max(peak,states.size)}
let t=states.get("");if(!t)throw Error("no terminal path");return{g:t.g,b:t.b,min:t.min,max:t.max,peak,transitions,visits}}
function literal(x,M){let n=x.length,a=Array.from({length:n},()=>[]);function add(u,v,w){a[u].push([v,w]);a[v].push([u,w])}for(let i=1;i<n;i++)add(i-1,i,x[i]-x[i-1]);for(let [i,j,p] of M)add(i,j,p);let seen=new Uint8Array(n),min=Infinity,max=-Infinity,g=0,count=0,base=x.at(-1)-x[0];seen[0]=1;function walk(v,w){if(v===n-1){count++;g=gcd(g,w-base);min=Math.min(min,w);max=Math.max(max,w);return}for(let [u,d] of a[v])if(!seen[u]){seen[u]=1;walk(u,w+d);seen[u]=0}}walk(0,0);return{g,min,max,count}}
let seed=18931;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function shuffle(a){for(let i=a.length-1;i;i--){let j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]]}return a}
function D(x,e){return e[2]-(x[e[1]]-x[e[0]])}
function crossing(x,a,b){if(a[0]>b[0])[a,b]=[b,a];if(!(a[0]<b[0]&&b[0]<a[1]&&a[1]<b[1]))return null;let d=x[a[1]]-x[b[0]],gain=D(x,a)+D(x,b)+2*d;let exactPair=literal(x,[a,b]);if(exactPair.g!==gcd(gcd(D(x,a),D(x,b)),gain))throw Error("cross literal");return {d,gain}}
let stats={cases:0,poor:0,minimalIntervals:0,uncoveredFirst:0,adjacent:0,goodWitnesses:0,weightedGapWitnesses:0,crossControls:0,cleanSeedControls:0,markCharges:0,fullMatchings:0,fullNonadjacent:0,fullUnitGcdGt2:0,fullPrice3GcdGt2:0};
function test(x,M,unit){let n=x.length,by=new Map();for(let e of M){by.set(e[0],e);by.set(e[1],e)}let g=exact(x,M).g;if(g>2||g===0)stats.poor++;let A=M.filter(e=>e[1]===e[0]+1),holes=n-by.size,P=Math.max(...M.map(e=>x[e[1]]-x[e[0]]));if(unit&&(g>2||g===0)){if(M.length>P*(holes+A.length))throw Error("cover bound");for(let e of M){let inside=M.some(f=>f[0]>=e[0]&&f[1]<=e[1]&&f[1]===f[0]+1),hole=false;for(let i=e[0]+1;i<e[1];i++)if(!by.has(i))hole=true;if(!inside&&!hole)throw Error("uncovered charge");stats.markCharges++}if(A.length&&g>2)for(let a of A)if((a[2]-1)%g)throw Error("adj price")}
for(let e of M){let minimal=M.filter(f=>e[0]<=f[0]&&f[1]<=e[1]).sort((a,b)=>(a[1]-a[0])-(b[1]-b[0]))[0];if(minimal!==e)continue;stats.minimalIntervals++;let[a,b,p]=e;
if(b===a+1){stats.adjacent++;continue}
let f=by.get(a+1),j=by.get(a+2);if(!f||(b>a+2&&!j)){stats.uncoveredFirst++;continue}
let C=crossing(x,e,f);if(!C)throw Error("first must cross");let vals=[D(x,e),D(x,f),C.gain],gap;
if(f[0]<a||b===a+2)gap=C.d;
else if(j[0]<a){let z=crossing(x,f,j);if(!z)throw Error("right-left");vals.push(D(x,j),z.gain);gap=z.d}
else{let z=crossing(x,e,j);if(!z)throw Error("two right");vals.push(D(x,j),z.gain);gap=Math.abs(C.d-z.d)}
let h=vals.reduce((a,b)=>gcd(a,b),0);if(!h||2*gap%h||unit&&h>2)throw Error("witness");if(unit)stats.goodWitnesses++;else stats.weightedGapWitnesses++;stats.crossControls+=vals.length}
stats.cases++}
for(let z=0;z<1200;z++){let n=4+rnd(20),k=1+rnd(Math.floor(n/2)),ends=shuffle(Array.from({length:n},(_,i)=>i)).slice(0,2*k),unit=z%2===0,x=[],s=0;for(let i=0;i<n;i++){x.push(s);s+=unit?1:1+rnd(5)}let M=[];for(let i=0;i<2*k;i+=2){let a=Math.min(ends[i],ends[i+1]),b=Math.max(ends[i],ends[i+1]),span=x[b]-x[a],p=z%3===0?span+6*rnd(2):1+rnd(9);if(span===1&&p===1)p=2;M.push([a,b,p])}test(x,M,unit)}
function allMatch(S,fn,M=[]){if(!S.length){fn(M);return}for(let j=1;j<S.length;j++)allMatch(S.filter((_,i)=>i!==0&&i!==j),fn,[...M,[S[0],S[j],1]])}
for(let k=1;k<=6;k++)allMatch(Array.from({length:2*k},(_,i)=>i),M=>{let x=Array.from({length:2*k},(_,i)=>i);stats.fullMatchings++;if(M.every(e=>e[1]>e[0]+1)){stats.fullNonadjacent++;if(exact(x,M).g>2||exact(x,M).g===0)stats.fullUnitGcdGt2++}let P=M.map(e=>[e[0],e[1],e[1]===e[0]+1?2+rnd(2):1+rnd(3)]),g=exact(x,P).g;if(g>2||g===0)stats.fullPrice3GcdGt2++});
if(stats.fullUnitGcdGt2||stats.fullPrice3GcdGt2)throw Error("full coverage theorem");console.log(JSON.stringify(stats,null,2));