// Pass 290 independent finite connector/turn tests, no minimum or dyadic assumption.
let seed=0x290ca11;
function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n;}
function G(n,edges){const g=Array.from({length:n},()=>new Map());for(const [u,v,cu,cv] of edges){if(u!==v){g[u].set(v,cu);g[v].set(u,cv);}}return g;}
function weak(g,a,x,b,Y){if(g[x].get(a)+g[x].get(b)>=3)return 0;for(const y of g[x].keys())if(Y.has(y)&&y!==a&&y!==b)return 0;return 1;}
function find(g,B,Y,removed,r){for(const a of B){const stack=[{p:[a],w:0}];while(stack.length){const {p,w}=stack.pop(),x=p.at(-1);if(p.length>1&&(B.has(x)||Y.has(x)))return p;if(p.length>r)continue;for(const y of g[x].keys())if(!removed.has(y)&&!p.includes(y)){const z=w+(p.length>=2?weak(g,p.at(-2),x,y,Y):0);if(z<=1)stack.push({p:[...p,y],w:z});}}}return null;}
function reach(g,a,Y,removed,t,forward){const seen=new Set([a]);let step=[a];for(let k=1;k<t;k++){let next=[];for(const u of step)for(const v of g[u].keys())if(!Y.has(v)&&!removed.has(v)&&!seen.has(v)&&(forward?g[v].get(u):g[u].get(v))>=2){seen.add(v);next.push(v);}step=next;}return seen;}
function test(g,B0,Y,r,t){const B=new Set(B0),removed=new Set();let selected=0,one=0,two=0;for(;;){const p=find(g,B,Y,removed,r);if(!p)break;selected++;if(Y.has(p.at(-1)))one++;else two++;for(const x of p)if(!Y.has(x)){B.delete(x);removed.add(x);}}
if(find(g,B,Y,removed,r))throw Error("packing not maximal");
const seen=new Set(),outClosed=new Set();let unionSites=0;
for(const b of B){const out=reach(g,b,Y,removed,t,true),inc=reach(g,b,Y,removed,t,false),both=new Set([...out,...inc]);for(const x of both){if(seen.has(x))throw Error("overlapping directed reach");seen.add(x);unionSites++;for(const y of g[x].keys())if(Y.has(y))throw Error("near Y");}
const closed=new Set(out);for(const x of out)for(const v of g[x].keys())if(!Y.has(v)&&!removed.has(v))closed.add(v);for(const x of closed){if(outClosed.has(x))throw Error("overlapping out neighborhoods");outClosed.add(x);}}
return {selected,one,two,surviving:B.size,unionSites};}
let cases=0,selected=0,one=0,two=0,surviving=0,unionSites=0;
for(let i=0;i<3000;i++){let n=14+rnd(12),es=[];for(let j=0;j<n-1;j++)if(rnd(5)!==0)es.push([j,j+1,1+(rnd(8)===0?1:0),1+(rnd(8)===0?1:0)]);
let q=rnd(n);for(let j=0;j<q;j++){let a=rnd(n),b=rnd(n);if(a!==b)es.push([a,b,1+(rnd(5)===0?1:0),1+(rnd(5)===0?1:0)]);}
const g=G(n,es),Y=new Set(),B=new Set();for(let j=0;j<n;j++){if(rnd(10)===0)Y.add(j);else if(rnd(5)===0)B.add(j);}
const t=2+rnd(3),r=2*t;const a=test(g,B,Y,r,t);cases++;selected+=a.selected;one+=a.one;two+=a.two;surviving+=a.surviving;unionSites+=a.unionSites;}
const rail=G(31,Array.from({length:30},(_,i)=>[i,i+1,1,1]));const control=test(rail,new Set([3,6,9,12,15,18,21,24,27]),new Set([0,30]),8,4);
if(control.surviving!==9||control.selected!==0)throw Error("bare weak rail");
const chain=G(10,Array.from({length:9},(_,i)=>[i,i+1,1,2]));const hit=test(chain,new Set([1,7]),new Set(),8,4);if(hit.two!==1)throw Error("directed chain");
console.log(JSON.stringify({cases,selected,one,two,surviving,unionSites,rail:control,directedChain:hit,seed:"0x290ca11"}));
