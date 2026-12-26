// Exact terminal-price GCD of a single rail with disjoint extra chord paths.
// Positive integer weights represent physically disjoint subdivisions.
// Dynamic programming tracks partial components and a price-set (representative,gcd).
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){let x=a%b;a=b;b=x}return a}
function residueWitness(x,M,h){const n=x.length,edges=[],ins=Array.from({length:n},()=>[]),outs=Array.from({length:n},()=>[]);function add(i,j,w){let id=edges.length;edges.push({i,j,w});outs[i].push(id);ins[j].push(id)}
for(let i=1;i<n;i++)add(i-1,i,x[i]-x[i-1]);for(let [i,j,p] of M)add(i,j,p);
let states=new Map([['|0',{pairs:[],res:0,count:0,chain:null}]]),peak=1,transitions=0,visits=0;
const sentinel=-1;function key(P){return P.map(([a,b])=>[Math.min(a,b),Math.max(a,b)]).sort((x,y)=>x[0]-y[0]||x[1]-y[1]).map(p=>p.join(":")).join(";")}
for(let v=0;v<n;v++){let next=new Map();for(let o of states.values()){visits++;let A=o.pairs.flat(),I=ins[v].filter(e=>A.includes(e));for(let mask=0;mask<(1<<outs[v].length);mask++){let O=outs[v].filter((_,i)=>mask&(1<<i)),degree=I.length+O.length;if(v===0||v===n-1){if(degree!==1)continue}else if(degree!==0&&degree!==2)continue;
let P=o.pairs.map(p=>p.slice()),valid=true;function partner(e){let j=P.findIndex(p=>p.includes(e));if(j<0)throw Error("missing incoming");let p=P.splice(j,1)[0];return p[0]===e?p[1]:p[0]}
if(v===0){if(I.length||O.length!==1)throw Error("source");P.push([sentinel,O[0]])}
else if(v===n-1){if(O.length||I.length!==1)throw Error("sink");let u=partner(I[0]);if(u!==sentinel||P.length)valid=false}
else if(I.length===0&&O.length===2)P.push(O);
else if(I.length===1&&O.length===1)P.push([partner(I[0]),O[0]]);
else if(I.length===2){let u=partner(I[0]);if(u===I[1])valid=false;else P.push([u,partner(I[1])]);}
if(!valid)continue;let cost=O.reduce((s,i)=>s+edges[i].w,0),res=(o.res+cost)%h,k=key(P)+'|'+res,count=o.count+O.filter(i=>i>=n-1).length,old=next.get(k);transitions++;if(!old||count<old.count)next.set(k,{pairs:P,res,count,chain:{old:o.chain,out:O}});
}}states=next;peak=Math.max(peak,states.size)}
let base=(x.at(-1)-x[0])%h,win=null;for(let q of states.values())if(q.res!==base&&(!win||q.count<win.count))win=q;if(!win)return{min:null,peak,transitions,visits};let chosen=[];for(let z=win.chain;z;z=z.old)chosen.push(...z.out);let cost=chosen.reduce((s,i)=>s+edges[i].w,0),c=chosen.filter(i=>i>=n-1);if(c.length!==win.count||cost%h!==win.res||new Set(chosen).size!==chosen.length)throw Error('reconstruction');let adj=Array.from({length:n},()=>[]);for(let i of chosen){let e=edges[i];adj[e.i].push(e.j);adj[e.j].push(e.i)}if(adj[0].length!==1||adj[n-1].length!==1||adj.slice(1,-1).some(a=>a.length!==0&&a.length!==2))throw Error('physical degree');let v=0,u=-1,steps=0,seen=new Set([0]);while(v!==n-1){let y=adj[v].find(j=>j!==u);if(y===undefined||seen.has(y))throw Error('physical path');seen.add(y);u=v;v=y;steps++}if(steps!==chosen.length)throw Error('detached component');return{min:win.count,price:cost,gain:cost-(x.at(-1)-x[0]),selected:c.map(i=>i-(n-1)).sort((a,b)=>a-b),peak,transitions,visits}}

// Independently enumerate literal simple paths with selected excursion count.
function literal(x,M,h){let n=x.length,a=Array.from({length:n},()=>[]);function add(u,v,w,e){a[u].push([v,w,e]);a[v].push([u,w,e])}for(let i=1;i<n;i++)add(i-1,i,x[i]-x[i-1],0);for(let [i,j,p] of M)add(i,j,p,1);let used=new Uint8Array(n),base=x.at(-1)-x[0],min=Infinity,count=0;used[0]=1;function visit(v,w,k){if(v===n-1){count++;if((w-base)%h)min=Math.min(min,k);return}for(let [u,d,e] of a[v])if(!used[u]){used[u]=1;visit(u,w+d,k+e);used[u]=0}}visit(0,0,0);return{min:isFinite(min)?min:null,count}}
let seed=1885;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function match(S,fn,M=[]){if(!S.length){fn(M);return}for(let j=1;j<S.length;j++)match(S.filter((_,i)=>i!==0&&i!==j),fn,[...M,[S[0],S[j],1+rnd(15)]])}
let stats={systems:0,paths:0,noViolation:0,maxStates:0,long:[]};
for(let k=1;k<=6;k++)match(Array.from({length:2*k},(_,i)=>i),M=>{let x=[],c=0;for(let i=0;i<2*k;i++){x.push(c);c+=1+rnd(5)}for(let e of M)if(e[1]===e[0]+1&&x[e[1]]-x[e[0]]===1&&e[2]===1)e[2]=2;let h=2+rnd(14),A=residueWitness(x,M,h),B=literal(x,M,h);if(A.min!==B.min)throw Error("mismatch"+JSON.stringify({x,M,h,A,B}));stats.systems++;stats.paths+=B.count;stats.maxStates=Math.max(stats.maxStates,A.peak);if(A.min===null)stats.noViolation++});
for(let k of [10,100,1000,5000]){let d=3,x=Array.from({length:2*k},(_,i)=>d*i+(i===2*k-2?1:0)),M=[[1,2*k-1,2*d]];for(let i=0;i<k-2;i++)M.push([2*i,2*i+3,d]);M.push([2*k-4,2*k-2,1]);let A=residueWitness(x,M,2*d);if(A.min!==k||A.gain!==2)throw Error("chain");stats.long.push({k,...A,selected:A.selected.length})}
console.log(JSON.stringify(stats,null,2));