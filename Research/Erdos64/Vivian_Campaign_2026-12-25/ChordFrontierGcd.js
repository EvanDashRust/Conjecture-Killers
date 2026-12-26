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
let seed=188;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function match(S,fn,M=[]){if(!S.length){fn(M);return}for(let j=1;j<S.length;j++)match(S.filter((_,i)=>i!==0&&i!==j),fn,[...M,[S[0],S[j],1+rnd(15)]])}
let stats={systems:0,terminalPaths:0,maxStates:0,transitions:0,long:[]};
for(let k=1;k<=6;k++)match(Array.from({length:2*k},(_,i)=>i),M=>{let x=[],c=0;for(let i=0;i<2*k;i++){x.push(c);c+=1+rnd(5)}// avoid direct parallel edge if matching adjacent physical sites
for(let e of M)if(e[1]===e[0]+1&&x[e[1]]-x[e[0]]===1&&e[2]===1)e[2]=2;
let A=exact(x,M),B=literal(x,M);for(let k of ["g","min","max"])if(A[k]!==B[k])throw Error("disagreement "+JSON.stringify({x,M,A,B}));stats.systems++;stats.terminalPaths+=B.count;stats.maxStates=Math.max(stats.maxStates,A.peak);stats.transitions+=A.transitions});
for(let k of [10,100,1000,5000]){let d=3,x=Array.from({length:2*k},(_,i)=>d*i+(i===2*k-2?1:0)),M=[[1,2*k-1,2*d]];for(let i=0;i<k-2;i++)M.push([2*i,2*i+3,d]);M.push([2*k-4,2*k-2,1]);let A=exact(x,M);if(A.g!==2||A.max<x.at(-1)+2)throw Error("long family");stats.long.push({k,...A})}
console.log(JSON.stringify(stats,null,2));