// Pass 459 deterministic physical controls: node Pass-459-controls.js
let seed=4592026;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n)}
function ok(v,s){if(!v)throw Error(s)}
const R={hosts:0,groups:0,safeSubsets:0,safeSites:0,separatorChecks:0,isolatedComponents:0,richComponents:0,poorComponents:0,foldChecks:0,alternatePowerOpenings:0,duplicateOpenings:0};
function reach(A,V,s,ban){let S=new Set(),Q=[s];if(!V.has(s))return S;for(let i=0;i<Q.length;i++){const v=Q[i];if(S.has(v))continue;S.add(v);for(const w of A[v])if(V.has(w)&&!S.has(w)&&!ban(v,w))Q.push(w)}return S}
function comps(A,V,ban){let seen=new Set(),out=[];for(const v of V)if(!seen.has(v)){let C=reach(A,V,v,ban);out.push(C);for(const w of C)seen.add(w)}return out}
for(let t=0;t<3500;t++){
 const k=2+rnd(7),m=k+2,y=m,n=m+1+3*k+3,A=Array.from({length:n},()=>new Set()),C=[],P=[],V=[];
 function add(u,v){if(u!==v){A[u].add(v);A[v].add(u)}}
 for(let i=0;i<m;i++)add(i,i+1);
 for(let i=0;i<k;i++){const p=m+1+3*i,c=p+1,v=c+1;P.push(p);C.push(c);V.push(v);add(i+1,p);add(p,c);add(c,y);add(c,v)}
 // Additional arbitrary edges not incident to designated cubic ends.
 const ambient=Array.from({length:n},(_,i)=>i).filter(v=>!C.includes(v));
 for(let i=0;i<2*n;i++)add(ambient[rnd(ambient.length)],ambient[rnd(ambient.length)]);
 const original=new Set(Array.from({length:n},(_,i)=>i).filter(v=>v!==y));
 const ban=(v,w)=>C.some((c,i)=>(v===c&&w===P[i])||(w===c&&v===P[i]));
 const G=comps(A,original,ban),owner=new Map();G.forEach((W,i)=>{for(const v of W)owner.set(v,i)});
 const Pparts=new Set(Array.from({length:m},(_,i)=>owner.get(i)));
 const groups=G.map((W,i)=>({W,i,ids:C.map((c,j)=>W.has(c)?j:-1).filter(j=>j>=0)})).filter(g=>g.ids.length);
 const choose=[];
 for(const g of groups){R.groups++;for(const j of g.ids)ok(Pparts.has(owner.get(P[j])),"predecessor remains P-connected");
  if(Pparts.has(g.i))choose.push(...g.ids);
  else if(g.ids.length>=2)choose.push(...g.ids.slice(1));
 }
 const dels=new Set(choose.filter(()=>rnd(2)===0));
 const ban2=(v,w)=>C.some((c,i)=>dels.has(i)&&((v===c&&w===P[i])||(w===c&&v===P[i])));
 for(const j of dels){const W=reach(A,original,C[j],ban2);ok([...W].some(v=>v<m),"spare connected after deletions");ok(A[C[j]].size===3&&W.has(V[j]),"actual spare edge");R.safeSites++}
 if(dels.size)R.safeSubsets++;
 // For arbitrary X isolating C sites from P and each other, account for the exact boundary.
 for(let trial=0;trial<12;trial++){
  const X=new Set([...original].filter(()=>rnd(3)!==0)),remain=new Set([...original].filter(v=>!X.has(v))),components=comps(A,remain,ban);
  if(components.some(W=>C.filter(c=>W.has(c)).length>1||C.some(c=>W.has(c))&&[...W].some(v=>v<m)))continue;
  R.separatorChecks++;
  for(const W of components){
   const j=C.findIndex(c=>W.has(c));if(j<0||P.some(p=>W.has(p)))continue;
   ok(![...W].some(v=>v<m),"no P sites");
   // All crossing incidences are either marked labels or prescribed deleted predecessor.
   let exits=[];for(const v of W)for(const w of A[v])if(!W.has(w)){
    if(ban(v,w)){ok(v===C[j]&&w===P[j],"sole omitted predecessor");continue}
    ok(w===y||X.has(w),"label-only exterior");exits.push([v,w])
   }
   ok(exits.some(([v,w])=>v===C[j]&&w===y),"fixed hub incidence");
   R.isolatedComponents++;
   if(exits.length>=3)R.richComponents++;
   if(exits.length===2){
    R.poorComponents++;
    const edge=exits.find(([v,w])=>v!==C[j]||w!==y);
    // A true c-to-other-label route uses only component vertices until its final edge.
    const q=[C[j]],parent=new Map([[C[j],null]]);
    for(let i=0;i<q.length;i++)for(const w of A[q[i]])if(W.has(w)&&!parent.has(w)){parent.set(w,q[i]);q.push(w)}
    ok(parent.has(edge[0]),"poor body connected");let path=[edge[0]];while(parent.get(path[path.length-1])!==null)path.push(parent.get(path[path.length-1]));path.reverse();path.push(edge[1]);ok(new Set(path).size===path.length,"physical spare lift");
   }
  }
 }
 R.hosts++;
}
// Two bivalent joined terminals in a synthetic fold; check every new dyadic
// cycle through the second merger lifts back to an alternate physical path.
for(let t=0;t<5000;t++){
 const n=4+rnd(5),A=Array.from({length:n},()=>new Set());function add(u,v){if(u!==v){A[u].add(v);A[v].add(u)}}
 add(0,1);const u=2+rnd(n-2),v=2+rnd(n-2);add(0,u);add(1,v);
 for(let i=2;i<n;i++)for(let j=i+1;j<n;j++)if(rnd(3)===0)add(i,j);
 if(u===v){R.duplicateOpenings++;ok(A[0].has(u)&&A[u].has(1),"length two alt");continue}
 const B=Array.from({length:n},()=>new Set());
 for(let i=2;i<n;i++)for(const j of A[i])if(j>=2)B[i].add(j);for(const w of [u,v]){B[0].add(w);B[w].add(0)}
 function dfs(path,seen){let w=path[path.length-1];for(const x of B[w]){if(x===0&&path.length>=3&&[4,8,16].includes(path.length)){let open=path.slice(1);ok((open[0]===u&&open[open.length-1]===v)||(open[0]===v&&open[open.length-1]===u),"distinct merge incidences");if(open[0]===v)open.reverse();let lift=[0,...open,1];ok(lift.length-1===path.length,"power length");for(let i=1;i<lift.length;i++)ok(A[lift[i-1]].has(lift[i]),"actual lift");R.alternatePowerOpenings++}else if(x!==0&&!seen.has(x)){seen.add(x);path.push(x);dfs(path,seen);path.pop();seen.delete(x)}}}
 dfs([0],new Set([0]));R.foldChecks++;
}
R.note="Synthetic graph/wiring tests only. No assertion that these fixtures are dyadic free or that any extremal comparison has been tested.";
console.log(JSON.stringify(R,null,2));
