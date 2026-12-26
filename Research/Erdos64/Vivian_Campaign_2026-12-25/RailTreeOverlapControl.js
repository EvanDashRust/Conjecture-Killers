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
let stats={generalCases:0,nestedCases:0,treeCases:0,paths:0,nonemptyBackbone:0,nonzeroOverlap:0,nestedPaths:0,nestedGcdGt2:0,nestedGcd0:0,treePositiveOverlap:0,treePaths:0,mandatoryWitnesses:0};
for(let q=0;q<700;q++){let r=2+rnd(4),R=Array(r).fill(50),E=[],used=R.map(()=>new Set()),tree=q%2===0;
function pos(v){let x;do{x=1+rnd(49)}while(used[v].has(x));used[v].add(x);return x}
for(let i=1;i<r;i++){let j=rnd(i);let k=1+rnd(3);for(let z=0;z<k;z++)E.push({t:i,h:j,x:pos(i),y:pos(j),p:1+rnd(9)})}
if(!tree&&r>2)for(let i=0;i<1+rnd(4);i++){let a=1+rnd(r-1),b=rnd(a);E.push({t:a,h:b,x:pos(a),y:pos(b),p:1+rnd(9)})}
enumerate(R,E,(w,S)=>{let q=priceIdentity(R,E,S,w,stats);if(tree){stats.treePaths++;if(q.odd||q.overlap<0)throw Error("tree defect");if(q.overlap)stats.treePositiveOverlap++}});
stats.generalCases++;if(tree)stats.treeCases++;
}
// Nested tree generator: each group's parent positions form disjoint small intervals,
// each inside a single gap between the parent's own parent contacts. Child coordinates
// can be arbitrary permutations, or monotone modularly aligned in forced-congruence cases.
for(let q=0;q<1200;q++){let r=2+rnd(4),R=Array(r).fill(10000),E=[],parents=Array(r).fill(null),nextPos=Array(r).fill(0),kids=Array.from({length:r},()=>[]),h=q%3===0?3+rnd(8):1;
for(let i=1;i<r;i++)kids[rnd(i)].push(i);
for(let v=0;v<r;v++){let start=v===0?0:Math.min(...parents[v]),end=v===0?R[v]:parents[v].slice().sort((a,b)=>a-b)[1],step=Math.floor((end-start)/(kids[v].length+1));
for(let j=0;j<kids[v].length;j++){let child=kids[v][j],k=2+rnd(2),z0=start+(j+1)*step,ys=Array.from({length:k},(_,i)=>z0+i*11),p=ys.map(()=>h>1?h*(1+rnd(3)):1+rnd(9)),xs=ys.map((y,i)=>100+500*i+((y-p[i]-100-500*i)%h+h)%h);if(h===1)shuffle(xs);parents[child]=xs.slice();for(let i=0;i<k;i++)E.push({t:child,h:v,x:xs[i],y:ys[i],p:p[i]})}}
let g=pairGcd(E),actual=0,observed=new Set();enumerate(R,E,(w,S)=>{let c=priceIdentity(R,E,S,w,stats);if(c.odd||c.overlap)throw Error("nested nonzero defect");actual=gcd(actual,w-R[0]);observed.add(w);stats.nestedPaths++});if(actual!==g)throw Error("nested gcd mismatch "+JSON.stringify({g,actual,R,E}));
if(g>2)stats.nestedGcdGt2++;if(!g)stats.nestedGcd0++;stats.nestedCases++;
// Each local detour difference must occur as a difference between two complete root paths.
for(let z of group(E))for(let i=0;i<z.length;i++)for(let j=i+1;j<z.length;j++){let a=z[i],b=z[j],d=a.p+b.p+Math.abs(a.x-b.x)-Math.abs(a.y-b.y);if(![...observed].some(x=>observed.has(x+d)))throw Error("missing root lift");stats.mandatoryWitnesses++}
}
// Exact neutral chain, all local pair gains zero, all root prices identical.
for(let depth=1;depth<=8;depth++){let R=Array(depth+1).fill(10000),E=[];for(let v=1;v<=depth;v++){let L=100*v,H=10000-L;E.push({t:v,h:v-1,x:L+1,y:L,p:1},{t:v,h:v-1,x:H-1,y:H,p:1})}if(pairGcd(E))throw Error("non-neutral");enumerate(R,E,(w,S)=>{let a=priceIdentity(R,E,S,w,stats);if(w!==R[0]||a.overlap||a.odd)throw Error("neutral chain");stats.nestedPaths++});stats.nestedCases++;stats.nestedGcd0++}
console.log(JSON.stringify(stats,null,2));