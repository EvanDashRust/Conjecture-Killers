// Pass 571: authored synthetic finite-domain controls, not physical body census.
// Run with node check_pass_571.js. 
const paths=[[0,2],[1,3],[0,4,3],[1,4,2]],cycles=[[0,4,1],[2,4,3],[0,2,3,1]];
const uniq=a=>[...new Set(a)].sort((x,y)=>x-y),sum=(A,B)=>uniq(A.flatMap(a=>B.map(b=>a+b))),sub=(A,B)=>A.every(x=>B.includes(x)),max=A=>A.at(-1);
const lex=(a,b)=>a[0]-b[0]||a[1]-b[1],key=a=>a.join(","),g0=A=>Math.max(A[0],...A.slice(1).map((x,i)=>x-A[i]));
const val=(r,u)=>r.reduce((s,e)=>s+u[e],0),peak=u=>Math.max(...paths.map(r=>val(r,u)));
function allChoices(lists,cb){function go(i,a){if(i===lists.length){cb(a);return;}for(let v of lists[i])go(i+1,[...a,v]);}go(0,[]);}
function dom(a,b){return max(a.L)===max(b.L)&&sub(a.L,b.L)&&lex(a.c,b.c)<=0;}
function pareto(ls){return ls.filter((x,i)=>!ls.some((y,j)=>j!==i&&dom(y,x)&&(!dom(x,y)||j<i)));}
function root(a){let L=uniq(paths.flatMap(r=>r.reduce((w,i)=>sum(w,a[i].L),[0])));let C=uniq(cycles.flatMap(r=>r.reduce((w,i)=>sum(w,a[i].L),[0])));return {L,C,c:a.reduce((c,x)=>[c[0]+x.c[0],c[1]+x.c[1]],[4,0])};}
function safe(C){return !C.some(x=>x>=4&&((x&(x-1))===0));}
let nested=0;
for(let p=1;p<=11;p++){
 let all=[];for(let mask=0;mask<(1<<(p-1));mask++){let A=[];for(let x=1;x<p;x++)if(mask>>(x-1)&1)A.push(x);A.push(p);all.push({A,g:g0(A),mask});}
 for(let x of all)for(let y of all)if((x.mask&y.mask)===x.mask){nested++;if(x.g<y.g)throw Error("origin gap monotonicity");}
}
let seed=571;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
let assignments=0,valid=0,prunedAssignments=0,validPruned=0,strictMapped=0,frontierEntries=0,frontierEntriesPruned=0,slotLabelsRemoved=0,catalogues=0;
for(let j=0;j<36;j++){let D=[];for(let e=0;e<5;e++){
 let p=3+rnd(7),q=1+rnd(p-1),base=uniq([q,p]),large=uniq([...base,1+rnd(p-1),1+rnd(p-1),1+rnd(p-1)]),n=1+rnd(7);
 let ds=[{L:[1],c:[0,1]},{L:base,c:[n,2*n+1]},{L:large,c:[n+1,2*n+4]},{L:uniq([1+rnd(p),p+1]),c:[2+rnd(6),9+rnd(6)]},{L:uniq([1+rnd(8),1+rnd(8)]),c:[2+rnd(6),9+rnd(6)]}];
 D.push(ds);
 }
 let F=D.map(pareto);slotLabelsRemoved+=D.reduce((s,a,i)=>s+a.length-F[i].length,0);
 const mapping=D.map((ds,i)=>new Map(ds.map(x=>[x,F[i].find(y=>dom(y,x))])));let full=[],pruned=[];
 allChoices(D,a=>{assignments++;let p=root(a);if(!safe(p.C))return;valid++;full.push(p);let q=root(a.map((x,i)=>mapping[i].get(x)));if(!safe(q.C)||!dom(q,p))throw Error("mapped invalid");if(!sub(p.L,q.L)||lex(q.c,p.c)<0)strictMapped++;});
 allChoices(F,a=>{prunedAssignments++;let p=root(a);if(safe(p.C)){validPruned++;pruned.push(p);}});
 function collapse(x){return [...new Map(x.map(a=>[key(a.L)+"#"+key(a.c),a])).values()];}
 let T=pareto(collapse(full)),U=pareto(collapse(pruned));frontierEntries+=T.length;frontierEntriesPruned+=U.length;
 if(T.length!==U.length||T.some(x=>!U.some(y=>dom(x,y)&&dom(y,x))))throw Error("frontier mismatch");catalogues++;
}
const paretoReceipt={originNestedPairs:nested,catalogues,assignments,valid,prunedAssignments,validPruned,strictMapped,frontierEntries,frontierEntriesPruned,slotLabelsRemoved};
// Check lower and upper monotone max boxes against all possible assignments.
let domain=[1,2,3,5,8],P=15,all=[];allChoices(Array(5).fill(domain),a=>all.push(a));
function volume(v){return v.reduce((p,x)=>p*domain.filter(y=>y<=x).length,1);}
function grow(v,order,domain,P){let b=[...v];for(let e of order){for(let x of domain){if(x<=b[e])continue;let c=[...b];c[e]=x;if(peak(c)<P)b=c;else break;}}return b;}
function shrink(r,v,order,domain,P){let b=v.slice();for(let e of order){for(let x of [...domain].reverse()){if(x>=b[e])continue;let c=b.slice();c[e]=x;if(val(r,c)>P)b=c;else break;}}return b;}
const orders=[[0,1,2,3,4],[4,3,2,1,0],[4,0,3,1,2],[2,1,4,0,3],[3,2,1,0,4]];
let below=0,strict=0,sum0=0,sum1=0,largest=0,checks=0;for(let v of all){if(peak(v)>=P)continue;below++;let b=orders.map(o=>grow(v,o,domain,P)).sort((a,b)=>volume(b)-volume(a))[0];if(peak(b)>=P||b.some((x,i)=>x<v[i]))throw Error("invalid");let actual=0;for(let w of all){if(w.every((x,i)=>x<=b[i])){checks++;if(peak(w)>=P)throw Error("unsound cut");actual++;}}if(actual!==volume(b))throw Error("volume");let v0=volume(v);if(actual>v0)strict++;sum0+=v0;sum1+=actual;largest=Math.max(largest,actual/v0);}
const low={vectors:all.length,belowTarget:below,strictlyStronger:strict,naiveTotalBoxVolume:sum0,expandedTotalBoxVolume:sum1,largestFactor:largest,dominatedAssignmentChecks:checks};
const vol=(r,b)=>r.reduce((p,e)=>p*domain.filter(y=>y>=b[e]).length,domain.length**(5-r.length));let over=0,bestFactor=1;strict=0;sum0=0;sum1=0;checks=0;
for(let v of all){if(peak(v)<=P)continue;over++;let candidates=paths.filter(r=>val(r,v)>P);let naive=Math.max(...candidates.map(r=>vol(r,v))),best=null;for(let r of candidates){for(let o of [r,[...r].reverse()]){let b=shrink(r,v,o,domain,P),area=vol(r,b);if(!best||area>best.area)best={r,b,area};}}let actual=0;for(let w of all){if(best.r.every(e=>w[e]>=best.b[e])){checks++;if(peak(w)<=P)throw Error("unsound");actual++;}}if(actual!==best.area)throw Error("volume");if(actual>naive)strict++;sum0+=naive;sum1+=actual;bestFactor=Math.max(bestFactor,actual/naive);}
const high={vectors:all.length,aboveTarget:over,strictlyStronger:strict,naiveTotalBoxVolume:sum0,expandedTotalBoxVolume:sum1,largestFactor:bestFactor,dominatedAssignmentChecks:checks};
// Shared witness generator for the separate interval search and for recursive Pareto closure.
const arr=[];allChoices(Array(5).fill([0,1,2,3,4]),a=>arr.push(a));
function witnessed(r,a,menus){let out=new Map();function rec(k,n,ps){if(k===r.length){if(!out.has(n))out.set(n,ps);return;}let e=r[k];for(let x of menus[a[e]])rec(k+1,n+x,[...ps,[e,x]]);}rec(0,0,[]);return out;}
function cycle(a,menus){for(let r of cycles){let w=witnessed(r,a,menus);for(let d=4;d<=64;d*=2)if(w.has(d))return w.get(d);}return null;}
function routeLedger(a,menus,shift=0){let w=new Map();for(let r of paths)for(let [x,ps]of witnessed(r,a,menus))if(!w.has(x+shift))w.set(x+shift,ps);return w;}
const union=conditions=>[...new Map(conditions.map(([e,x])=>[e+","+x,[e,x]])).values()];
const avail=(ps,menus)=>a=>ps.every(([e,x])=>menus[a[e]].includes(x));
function interval(a,menus,P){let w=routeLedger(a,menus,2),v=[...w.keys()].sort((a,b)=>a-b);for(let i=0;i<v.length;i++){let j=i;while(j+1<v.length&&v[j+1]===v[j]+1)j++;for(let t=i;t<=j;t++)if(5*(v[t]-2*v[i])>=P+2&&v[t]-v[i]>=2){let conditions=[];for(let p=v[i];p<=v[t];p++)conditions.push(...w.get(p));return union(conditions);}i=j;}return null;}
function gate(menus,P,mode){let D=menus.map(max),mp=a=>a.map(i=>D[i]),same=a=>b=>a.every((x,i)=>x===b[i]);let valid=arr.filter(a=>peak(mp(a))===P&&!cycle(a,menus)),expected=valid.filter(a=>!interval(a,menus,P)).map(key);let result=[];
 for(let enhanced of [false,true]){let cuts=[],tests=0,kinds={},fail=[];for(let a of arr){if(cuts.some(c=>c(a)))continue;tests++;let u=mp(a),cy=cycle(a,menus),rootMax=peak(u),kind,cut;
 if(cy){kind="cycle";cut=avail(cy,menus);}
 else if(rootMax<P){kind="low";let b=enhanced?grow(u,[0,1,2,3,4],D,P):u;cut=w=>mp(w).every((x,i)=>x<=b[i]);}
 else if(rootMax>P){kind="high";let r=paths.find(r=>val(r,u)>P),b=u;if(enhanced){b=shrink(r,u,r,D,P);cut=w=>r.every(e=>mp(w)[e]>=b[e]);}else cut=avail(r.map(e=>[e,u[e]]),menus);}
 else {let w=interval(a,menus,P);if(w){kind="interval";cut=b=>peak(mp(b))===P&&avail(w,menus)(b);}else {kind="failure";fail.push(key(a));cut=same(a);}}
 kinds[kind]=(kinds[kind]??0)+1;if(kind!=="failure")for(let k of expected)if(cut(k.split(",").map(Number)))throw Error("cut killed failure");cuts.push(cut);}
 if(JSON.stringify(fail)!==JSON.stringify(expected))throw Error("mismatch");result.push({enhanced,tests,kinds,failed:fail.length});}
 return {all:arr.length,validFailures:expected,result};}
const intervalGate=gate([[1],[2,3],[3,5],[4,5,8],[6,7,9]],18);
function dominanceGate(menus,targets){const D=menus.map(max),mp=a=>a.map(i=>D[i]),cost=a=>a.reduce((s,i)=>s+i+1,0);
 function item(a){let w=routeLedger(a,menus),L=[...w.keys()].sort((a,b)=>a-b);return {L,W:union(L.flatMap(x=>w.get(x))),c:cost(a),a};}
 const sig=x=>key(x.L)+"#"+x.c,dominates=(x,y)=>x.c<=y.c&&sub(x.L,y.L),frontier=ls=>{let s=[...new Map(ls.map(x=>[sig(x),x])).values()];return s.filter((x,i)=>!s.some((y,j)=>i!==j&&dominates(y,x)));};
 const stats=[];for(let P of targets){const valid=arr.filter(a=>peak(mp(a))===P&&!cycle(a,menus)).map(item),expected=frontier(valid);let runs=[];
 for(let learnDom of [false,true]){let cuts=[],retained=[],tests=0,cnt={};for(let a of arr){if(cuts.some(c=>c(a)))continue;tests++;let u=mp(a),cy=cycle(a,menus),m=peak(u),kind,cut;
 if(cy){kind="cycle";cut=avail(cy,menus);}
 else if(m<P){kind="low";let b=grow(u,[0,1,2,3,4],D,P);cut=w=>mp(w).every((x,i)=>x<=b[i]);}
 else if(m>P){kind="high";let r=paths.find(r=>val(r,u)>P),b=shrink(r,u,r,D,P);cut=w=>r.every(e=>mp(w)[e]>=b[e]);}
 else {kind="root";let q=item(a);retained=frontier([...retained,q]);cut=learnDom?(w=>peak(mp(w))===P&&cost(w)>=q.c&&avail(q.W,menus)(w)):(w=>w.every((x,i)=>x===a[i]));if(learnDom)for(let x of valid)if(cut(x.a)&&!dominates(q,x))throw Error("invalid dominance");}cnt[kind]=(cnt[kind]??0)+1;cuts.push(cut);}
 if(expected.length!==retained.length||expected.some(x=>!retained.some(y=>sig(x)===sig(y))))throw Error("frontier mismatch");runs.push({learnDom,tests,cnt});}
 stats.push({P,valid:valid.length,frontier:expected.length,runs});}return stats;}
const dominance=dominanceGate([[3],[1,3],[2,3],[3,5],[2,3,5]],[9,11,13,15]);
console.log(JSON.stringify({paretoReceipt,low,high,intervalGate,dominance}));