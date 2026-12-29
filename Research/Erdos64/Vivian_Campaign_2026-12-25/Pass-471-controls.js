// Pass 471 — synthetic weighted two-linkage and arithmetic controls.
// Slot weights are fixtures, not physical ordinary-body certificates.
const check=(v,m)=>{if(!v)throw Error(m)};
let seed=471;
const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
const range=n=>Array.from({length:n},(_,i)=>i);
const key=(a,b)=>a<b?a+":"+b:b+":"+a;
function adj(n,E){let a=Array.from({length:n},()=>[]);for(let e of E){a[e.a].push([e.b,e]);a[e.b].push([e.a,e])}return a}
function connected(a,bans){let seen=new Set(bans),s=range(a.length).find(x=>!seen.has(x));if(s===undefined)return true;let stack=[s];seen.add(s);while(stack.length)for(let [v]of a[stack.pop()])if(!seen.has(v)){seen.add(v);stack.push(v)}return seen.size===a.length}
function paths(a,s,t,bans=[]){let out=[];function rec(u,P,d,p,F){if(u===t){out.push({P,d,p,F});return}for(let [v,e]of a[u])if(!P.includes(v)&&!bans.includes(v))rec(v,[...P,v],d+e.d,p+e.p,[...F,e])}if(!bans.includes(s)&&!bans.includes(t))rec(s,[s],0,0,[]);return out}
function linkage(a){let L=[];for(let [u,v]of [[2,3],[3,2]])for(let P of paths(a,0,u,[1,v]))for(let Q of paths(a,1,v,P.P))L.push({P,Q,d:P.d+Q.d,p:P.p+Q.p});return L}
function checkBareSquare(a){for(let s=0;s<a.length;s++)for(let [u,e]of a[s])if(e.d===1&&e.p===1)for(let [v,f]of a[u])if(v!==s&&f.d===1&&f.p===1)for(let [x,g]of a[v])if(x!==s&&x!==u&&g.d===1&&g.p===1&&a[x].some(([y,h])=>y===s&&h.d===1&&h.p===1))return false;return true}
function loc(P){let a=new Map([[P.P[0],0]]),x=0;for(let i=0;i<P.F.length;i++){x+=P.F[i].d;a.set(P.P[i+1],x)}return a}
let trials=0,pairs=0,rungPairs=0,chordTests=0,bypasses=0,shared=0,deficit=0;
for(let test=0;test<30000;test++){
 let n=5+rnd(4),E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if((i===0&&j===1)||(i===2&&j===3)||rnd(100)<48){let d=rnd(3)?1:2+rnd(4),p=d===1?1:2*d+rnd(5);E.push({a:i,b:j,d,p})}
 let R=adj(n,E);if(range(n).some(i=>range(n).some(j=>i!==j&&!connected(R,[i,j]))))continue;
 let F=E.filter(e=>!["0:1","2:3"].includes(key(e.a,e.b))),a=adj(n,F);
 if(!checkBareSquare(a))continue;
 let L=linkage(a);if(!L.length)continue;
 let m=Math.min(...L.map(z=>z.d)),t=Math.max(...L.map(z=>z.p)),w=t-m;
 let z=L.find(z=>z.d===m),P=z.P,Q=z.Q,p=loc(P),q=loc(Q),used=new Set([...P.F,...Q.F]);
 const active=e=>e.p>1;
 check([...used].filter(active).length<=w,"used slot count");check(t<=n+4*w,"total slot price");
 let chosenAll=[],ends=new Set();
 for(let map of [p,q]){
  let intervals=F.filter(e=>active(e)&&!used.has(e)&&map.has(e.a)&&map.has(e.b)).map(e=>({l:Math.min(map.get(e.a),map.get(e.b)),r:Math.max(map.get(e.a),map.get(e.b)),e}));
  for(let v of intervals){check(v.e.d>=v.r-v.l,"min route");check(v.e.p-(v.r-v.l)>=v.r-v.l,"chord gain");ends.add(v.e.a);ends.add(v.e.b);chordTests++}
  while(intervals.length){intervals.sort((a,b)=>(b.r-b.l)-(a.r-a.l));let x=intervals.shift();chosenAll.push(x);intervals=intervals.filter(y=>y.r<x.l||y.l>x.r);}
 }
 check(chosenAll.reduce((s,x)=>s+x.r-x.l,0)<=w,"independent chord budget");check(ends.size<=4*w,"chord endpoints");
 let rungs=F.filter(e=>e.d===1&&e.p===1).flatMap(e=>p.has(e.a)&&q.has(e.b)?[[e.a,e.b]]:p.has(e.b)&&q.has(e.a)?[[e.b,e.a]]:[]);
 for(let [x,y]of rungs)for(let [u,v]of rungs){check(!(p.get(x)<p.get(u)&&q.get(y)>q.get(v)),"bare inversion");rungPairs++}
 for(let [x,y]of rungs){
   if(x===P.P[0]||x===P.P.at(-1)||y===Q.P[0]||y===Q.P.at(-1))continue;
   let early=[...P.P.slice(0,P.P.indexOf(x)),...Q.P.slice(0,Q.P.indexOf(y))];
   let late=[...P.P.slice(P.P.indexOf(x)+1),...Q.P.slice(Q.P.indexOf(y)+1)];
   let found=false;
   for(let u of early)for(let v of late)for(let ear of paths(a,u,v,[x,y,...P.P.filter(s=>s!==u&&s!==v),...Q.P.filter(s=>s!==u&&s!==v)])){
     if(p.has(u)&&p.has(v)||q.has(u)&&q.has(v)){let map=p.has(u)?p:q;let S=Math.abs(map.get(u)-map.get(v));check(ear.d>=S&&ear.p<=S+w,"same-track seam");}
     else {let U=p.has(u)?u:v,V=q.has(u)?u:v;let S=Math.abs(p.get(U)-p.get(x))+Math.abs(q.get(V)-q.get(y));check(ear.d+1>=S&&ear.p+1<=S+w,"cross seam");}
     if(ear.P.length>2||ear.F[0].p>1)found=true;
   }
   check(found,"3-connected bypass");bypasses++;
 }
 trials++;pairs+=L.length;
}
// Half-margin and deficit implications as exact arithmetic.
for(let t=1;t<=300;t++)for(let d=1;d<=t;d++){if(t>=2*d){check(t<=2*(t-d),"shared-end ratio");shared++}}
for(let i=0;i<25000;i++){let a=1+rnd(80),d=1+rnd(80),k=rnd(40),p=Math.max(d,2*d+1-Math.floor(3*k/2))+rnd(30);let w=p-d+rnd(20),t=a+d+rnd(w+1);check(t+1<=a+2*w+Math.floor(3*k/2),"fixed track deficit");deficit++}
console.log(JSON.stringify({trials,pairs,rungPairs,chordTests,bypasses,shared,deficit,seed}));
