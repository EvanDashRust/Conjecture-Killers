// Pass 475 controls: bridge contraction, label boundary, private arcs, and charge algebra.
const ck=(x,m)=>{if(!x)throw Error(m)},rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return(seed>>>8)%n};
let seed=475,graphs=0,totalBridges=0,eligibleCount=0,trapCount=0,forestChecks=0,charge=0,scale=0;
const range=n=>Array.from({length:n},(_,i)=>i),key=(a,b)=>a<b?a+":"+b:b+":"+a;
function adj(n,E){let a=Array.from({length:n},()=>[]);for(let [u,v]of E){a[u].push(v);a[v].push(u)}return a}
function comps(a,bans=[],skip=new Set(),allow=null){let seen=new Set(bans),out=[];for(let s=0;s<a.length;s++)if(!seen.has(s)&&(!allow||allow.has(s))){let l=[s];seen.add(s);for(let i=0;i<l.length;i++)for(let v of a[l[i]])if(!seen.has(v)&&!skip.has(key(l[i],v))&&(!allow||allow.has(v))){seen.add(v);l.push(v)}out.push(l)}return out}
function core(a,C,Z){let allow=new Set();for(let s of C)if(!Z.has(s)){allow.add(s);function rec(u,path){if(u!==s&&C.includes(u)){for(let x of path)allow.add(x);return}for(let v of a[u])if(!Z.has(v)&&!path.includes(v))rec(v,[...path,v]);}rec(s,[s]);}return allow}
function segs(C,Z){let i=C.findIndex(v=>Z.has(v));if(i<0)return [C];let o=[],run=[];for(let j=1;j<=C.length;j++){let v=C[(i+j)%C.length];if(Z.has(v)){if(run.length)o.push(run);run=[]}else run.push(v)}return o}
for(let tr=0;tr<5000;tr++){
 const n=7+rnd(7),hub=n-1,E=range(n-1).map(i=>[i,(i+1)%(n-1)]);for(let i=0;i<n-1;i++)E.push([i,hub]);
 let C=rnd(2)?range(n-1):range(n-1).concat(hub);
 const onC=new Set(C.map((v,i)=>key(v,C[(i+1)%C.length]))),marks=E.filter(([u,v])=>!onC.has(key(u,v))),e=marks[rnd(marks.length)];
 const Z=new Set([...e,...range(n).filter(()=>rnd(6)===0)]);if(rnd(2))Z.add(hub);
 const G=E.filter(([u,v])=>key(u,v)!==key(...e)),a=adj(n,G),B=core(a,C,Z),CS=segs(C,Z),q=CS.length;
 const heavy=new Set();for(let [u,v]of G)if(B.has(u)&&B.has(v)&&onC.has(key(u,v))&&comps(a,[],new Set([key(u,v)]),B).length>comps(a,[],new Set(),B).length&&rnd(3)!==0)heavy.add(key(u,v));
 const all=comps(a,[...Z]),base=all.length;
 for(let h of heavy){ck(comps(a,[...Z],new Set([h])).length>base,"core bridge survives hanging pieces");}
 const U=comps(a,[...Z],heavy),map=new Map();U.forEach((C,i)=>C.forEach(v=>map.set(v,i)));
 let forest=Array.from({length:U.length},()=>[]);for(let h of heavy){let [u,v]=h.split(":").map(Number),x=map.get(u),y=map.get(v);ck(x!==y,"bridge contraction loop");forest[x].push(y);forest[y].push(x)}
 ck(heavy.size===U.length-comps(forest).length,"bridge forest");
 let visits=Array.from({length:U.length},()=>[]),proj=[];
 for(let c of CS){let P=[];for(let v of c){let j=map.get(v);if(P.at(-1)!==j)P.push(j)}ck(new Set(P).size===P.length,"no repeated forest node on C segment");let s=proj.length;proj.push(P);for(let i=0;i<P.length;i++)visits[P[i]].push({s,internal:i>0&&i<P.length-1})}
 let good=0,badDegree=0;
 for(let j=0;j<U.length;j++){
   if(forest[j].length!==2||visits[j].length!==1||!visits[j][0].internal){badDegree+=forest[j].length;continue}
   good++;
   let labels=new Set(U[j].flatMap(v=>a[v].filter(x=>Z.has(x))));ck(labels.size,"two-bridge component has label");
   let arc=CS[visits[j][0].s],inside=arc.filter(v=>map.get(v)===j);ck(inside.length,"eligible rail arc");
   ck(U[j].filter(v=>C.includes(v)).every(v=>inside.includes(v)),"no other rim segment");
   if([...labels].every(v=>C.includes(v)))trapCount++;
 }
 ck(heavy.size<=good+10*q+2,"eligible node count");ck(badDegree<=20*q+4,"ineligible degree bill");
 graphs++;totalBridges+=heavy.size;eligibleCount+=good;forestChecks++;
}
// Algebra: a P bridge + capped-H pooled interval minus small prices and cheap arms.
for(let x=0;x<30000;x++){
 let J=1000+rnd(2000),beta=.1,C_a=5,small=4,E=Math.floor(beta*J/4),r=rnd(Math.floor(beta*J/(4*small))+1),T=rnd(Math.floor(beta*J/(8*C_a))+1);
 let s=beta*J-E-small*r-2*C_a*T;ck(s>=0.25*beta*J-1e-8,"positive paired interval");charge++;
}
// Check the scale exponents b >= (d+6)/3+1 yield sublinear polylog cost.
for(let d=1;d<50;d++){let b=(d+6)/3+1;ck(6-3*b<=-d,"bridge cut logarithmic charge");scale++}
console.log(JSON.stringify({graphs,totalBridges,eligibleCount,trapCount,forestChecks,charge,scale,seed}));
