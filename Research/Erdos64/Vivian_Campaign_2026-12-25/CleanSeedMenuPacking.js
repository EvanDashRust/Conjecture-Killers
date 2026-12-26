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
let stats={systems:0,seeds:0,menus:0,localGcdChecks:0,maxP:0};for(let z=0;z<1000;z++){let n=6+rnd(40),x=Array.from({length:n},(_,i)=>i),ends=shuffle(x.slice()).slice(0,n-(n%2)-(z%3===0?2:0)),M=[];for(let i=0;i<ends.length;i+=2){let a=Math.min(ends[i],ends[i+1]),b=Math.max(ends[i],ends[i+1]),p=b===a+1?2+rnd(2):1+rnd(3);M.push([a,b,p])}let P=Math.max(...M.map(e=>e[1]-e[0])),by=new Map();for(let e of M){by.set(e[0],e);by.set(e[1],e)}let W=[];for(let seed of M){if(x.slice(seed[0],seed[1]+1).some(i=>!by.has(i)))continue;let e=M.filter(f=>seed[0]<=f[0]&&f[1]<=seed[1]).sort((a,b)=>(a[1]-a[0])-(b[1]-b[0]))[0],I=[e];if(e[1]>e[0]+1){let f=by.get(e[0]+1);I.push(f);if(f[0]>e[0]&&e[1]>e[0]+2)I.push(by.get(e[0]+2))}
I=[...new Set(I)];let g=literal(x,I).g;if(g!==1&&g!==2)throw Error("local gcd");let lo=Math.min(...I.map(e=>e[0])),hi=Math.max(...I.map(e=>e[1]));if(lo<seed[0]-P||hi>seed[1]+P||hi-lo>3*P)throw Error("support");W.push({lo,hi});stats.localGcdChecks++}
let count=0,remaining=W.slice();while(remaining.length){let p=remaining[0];count++;let old=remaining.length;remaining=remaining.filter(q=>q.hi<p.lo||q.lo>p.hi);if(old-remaining.length>6*P+1)throw Error("conflict bound")}
if(count*(6*P+1)<W.length)throw Error("packing");stats.systems++;stats.seeds+=W.length;stats.menus+=count;stats.maxP=Math.max(P,stats.maxP)}console.log(JSON.stringify(stats,null,2));