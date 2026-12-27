// Independent logical controls for Pass 289. These do not assert dyadic-freeness.
let seed=0x289b007;
function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function graph(n,edges){const g=Array.from({length:n},()=>new Set());for(const [a,b] of edges){if(a===b)throw Error("loop");g[a].add(b);g[b].add(a);}return g;}
function bfs(g,starts,skip,allow=null){const seen=new Set([...starts].filter(v=>!skip.has(v)&&(!allow||allow.has(v))));for(const u of seen)for(const v of g[u])if(!skip.has(v)&&(!allow||allow.has(v)))seen.add(v);return seen;}
function conn3(g){if(g.length<4||g.some(x=>x.size<3))return false;for(let i=0;i<g.length;i++)for(let j=i+1;j<g.length;j++){const S=new Set([i,j]),v=g.findIndex((_,x)=>!S.has(x));if(bfs(g,[v],S).size!==g.length-2)return false;}return true;}
function exterior(g,D,Y){const E=new Set();for(const u of D)for(const v of g[u])if(!D.has(v)&&!Y.has(v))E.add(v);return E;}
function cutRankOne(g,C,D,Y){const E=exterior(g,D,Y);if(E.size<2)return null;const allowed=new Set([...D,...E]);
for(const v of D){const reached=bfs(g,C,new Set([...Y,v]),allowed);if([...E].every(x=>!reached.has(x)))return {v,E};}
return null;}
function inspect(g,C,D,Y){const cut=cutRankOne(g,C,D,Y);if(!cut)return null;const {v,E}=cut, roots=C.filter(x=>x!==v);
const U=bfs(g,[roots[0]],new Set([...Y,v]));
if(!roots.every(x=>U.has(x))||[...U].some(x=>!D.has(x)))throw Error("rank cut");
const yy=[],vv=[];for(const u of U)for(const w of g[u])if(!U.has(w)){if(Y.has(w))yy.push([u,w]);else if(w===v)vv.push(u);else throw Error("unlisted boundary");}
if(new Set(yy.map(e=>e[1])).size+1<3||vv.length<1)throw Error("outside labels");
if(yy.length!==2||vv.length>2)return {outcome:"forced"};
if(yy[0][0]===yy[1][0])throw Error("same logical outlet");
const trim=vv.length===1,b=trim?vv[0]:v;
if(yy.some(e=>e[0]===b))throw Error("entry coincides with outlet");
const sites=[...U,...(trim?[]:[v])],w=g.length,idx=new Map([...sites,w].map((x,i)=>[x,i])),es=[];
for(const x of sites)for(const z of g[x])if(idx.has(z)&&x<z)es.push([idx.get(x),idx.get(z)]);
for(const [x] of yy)es.push([idx.get(x),idx.get(w)]);
es.push([idx.get(b),idx.get(w)]);
const full=graph(sites.length+1,es);
if(!conn3(full))throw Error("completion not 3-connected");
if(!C.every(x=>sites.includes(x)))throw Error("cycle carrier lost");
const reachable=bfs(g,[v],new Set([...Y,...U]),new Set([...D,...E]));
if([...E].filter(x=>reachable.has(x)).length<2)throw Error("private tree missing");
return {outcome:trim?"trim":"two",entry:b,originalCut:v,sites:sites.length};}
function cycles(g,Y,max){let bank=[];for(let i=0;i<g.length;i++)if(!Y.has(i)){const stack=[[i]];while(stack.length){const p=stack.pop(),u=p.at(-1);
for(const w of g[u]){if(w===i&&p.length>=3&&p[1]<p.at(-1))bank.push(p);else if(w>i&&!Y.has(w)&&p.length<max&&!p.includes(w))stack.push([...p,w]);}}
}return bank;}
let hosts=0,records=0,rankOne=0,counts={forced:0,trim:0,two:0};
for(let t=0;t<2400;t++){
const n=10+2*rnd(7),es=[];for(let i=0;i<n;i++)es.push([i,(i+1)%n]);
const p=Array.from({length:n},(_,i)=>i);for(let i=n-1;i>0;i--){const j=rnd(i+1);[p[i],p[j]]=[p[j],p[i]];}
for(let i=0;i<n;i+=2)es.push([p[i],p[i+1]]);
for(let i=0;i<rnd(1+n/2);i++){const a=rnd(n),b=rnd(n);if(a!==b)es.push([a,b]);}
const g=graph(n,es);if(!conn3(g))continue;hosts++;
g[0].delete(1);g[1].delete(0);const Y=new Set([0,1]);for(let i=2;i<n;i++)if(rnd(10)<4)Y.add(i);
const bank=cycles(g,Y,5).filter(c=>n>=c.length+6);
for(let k=0;k<Math.min(bank.length,10);k++){const C=bank[rnd(bank.length)],D=new Set(C),extra=rnd(4);for(let i=0;i<extra;i++){const e=[...exterior(g,D,Y)];if(!e.length)break;D.add(e[rnd(e.length)]);}
if(n<D.size+3)continue;records++;const d=inspect(g,C,D,Y);if(!d)continue;rankOne++;counts[d.outcome]++;}
}
function target(onCycle){
 // Two separate cubic pockets giving the two logical completion cases.
 const es=[[0,1],[1,2],[2,0],[3,4],[3,5],[4,8],[4,9],[5,8],[5,9],[4,5]];
 if(onCycle){es.push([0,3],[0,4],[1,6],[2,7],[3,8],[3,9]);}
 else {es.push([0,6],[1,7],[2,3]);}
 for(let i=6;i<10;i++)for(let j=i+1;j<10;j++)es.push([i,j]);
 const g=graph(10,es);if(!conn3(g))throw Error("target R");g[8].delete(9);g[9].delete(8);
 const C=[0,1,2],D=new Set(onCycle?C:[3,...C]),Y=new Set([6,7,8,9]);
 const result=inspect(g,C,D,Y);if(!result||result.outcome!==(onCycle?"two":"trim"))throw Error("target classification");return result;
}
console.log(JSON.stringify({hosts,records,rankOne,counts,targets:[target(false),target(true)],seed:"0x289b007"}));
