// Pass 795: actual five-jump prefix and star-bank verification.
function ok(x,m){if(!x)throw Error(m)}
const cap=3;
function add(g,a,b){g[a].add(b);g[b].add(a);}
function pop(g){let v=g.length-1;for(let w of g[v])g[w].delete(v);g.pop();}
function insert(g,ps){let v=g.length;g.push(new Set);for(let p of ps)add(g,p,v);return v}
function clone(g){return g.map(x=>new Set(x))}
function oldpath(g,a,b,L){let seen=new Uint8Array(g.length);seen[a]=1;function go(v,k){if(!k)return v===b;if(v===b)return false;for(let w of g[v])if(!seen[w]){seen[w]=1;let z=go(w,k-1);seen[w]=0;if(z)return true;}return false;}return go(a,L);}
function starOK(g,ps){if(ps.some(p=>g[p].size>=3))return false;for(let i=0;i<ps.length;i++)for(let j=i+1;j<ps.length;j++)for(let l of [2,6,14])if(oldpath(g,ps[i],ps[j],l))return false;return true;}
function partitions(g,choices,parents,cb){function r(start){cb(g);for(let i=start;i<choices.length;i++){let ps=choices[i];if(starOK(g,ps)){insert(g,ps);r(i+1);pop(g)}}}r(0)}
function complete(g,parents){let h=clone(g);for(let p of parents)while(h[p].size<3)insert(h,[p]);return h}
function intervalType(g,d){let dom=[];dom[0]=new Set([0]);for(let v=1;v<g.length;v++){let ps=[...g[v]].filter(x=>d[x]===d[v]-1);ok(ps.length,"inward");dom[v]=new Set([...dom[ps[0]]].filter(x=>ps.every(y=>dom[y].has(x))));dom[v].add(v);}return dom}
let prefixes=[];
for(let ycase of [[],[[3,5]],[[3,5],[3,6]]]){
 let g=Array.from({length:7},()=>new Set);add(g,0,1);add(g,0,2);add(g,1,3);add(g,1,4);add(g,2,5);add(g,2,6);
 for(let ps of ycase){ok(starOK(g,ps),"Y case");insert(g,ps);}
 g=complete(g,[3,4,5,6]);let Y=Array.from({length:g.length-7},(_,i)=>i+7);
 let ypar=Y.map(v=>[...g[v]].filter(x=>x<=6));let opts=[];
 for(let i=0;i<Y.length;i++)for(let j=i+1;j<Y.length;j++){let a=ypar[i],b=ypar[j];if(a.length===1&&b.length===1&&a[0]!==b[0]&&(a[0]<5)===(b[0]<5))opts.push([Y[i],Y[j]]);}
 partitions(g,opts,Y,h=>{let F=complete(h,Y),W=Array.from({length:F.length-(7+Y.length)},(_,i)=>i+7+Y.length);
 let d=F.map((_,v)=>v===0?0:v<=2?1:v<=6?2:v<7+Y.length?3:4),dom=intervalType(F,d);
 let flex=new Set(),xchoice=new Map();
 for(let w of W){let ys=[...F[w]].filter(y=>d[y]===3),xs=[...new Set(ys.flatMap(y=>[...F[y]].filter(x=>d[x]===2)))].sort((a,b)=>a-b);
  if(xs.some(x=>x<5)&&xs.some(x=>x>=5))flex.add(w);else xchoice.set(w,xs[0]);}
 let candidates=[];for(let i=0;i<W.length;i++)for(let j=i+1;j<W.length;j++){let ps=[W[i],W[j]];if([...dom[ps[0]]].some(a=>a!==0&&dom[ps[1]].has(a))||!starOK(F,ps)){}else candidates.push(ps);
 for(let k=j+1;k<W.length;k++){let ps=[W[i],W[j],W[k]];if(![...dom[ps[0]]].some(a=>a!==0&&ps.every(w=>dom[w].has(a)))&&starOK(F,ps))candidates.push(ps);}}
 prefixes.push({F,d,W,flex:[...flex],xchoice:[...xchoice],candidates,ycase:ycase.length,mp:W.filter(w=>F[w].size===2).length});});
}

let globalBest=0, summaries=[],calls=0,reject=0,attempts=0,capPrunes=0,hitLimit=false;
// exact completion search for each root-X resource choice
function optimize(p,X,limit=Infinity){
 let {F,W,flex,candidates}=p,xc=new Map(p.xchoice),fs=new Set(flex);
 let res=W.filter(v=>fs.has(v)||xc.get(v)===X),rs=new Set(res),cap=F.map(x=>3-x.size),G=clone(F),best=0,witness=[],cur=[],localCalls=0,localReject=0,localAttempts=0;
 let valid=candidates.filter(ps=>ps.some(w=>rs.has(w))),by=new Map(res.map(v=>[v,valid.map((ps,i)=>i).filter(i=>valid[i].includes(v))]));
 // Strictly local resource capacities; pick first nonzero.
 function dfs(weight,tr,min,low){
  if(++localCalls>limit){hitLimit=true;return;}
  if(weight>best){best=weight;witness=cur.map(i=>valid[i]);}
  let rc=res.reduce((s,v)=>s+cap[v],0),tc=W.reduce((s,v)=>s+cap[v],0);
  if(weight+Math.min(rc+2-tr,Math.floor((tc+2-tr)/2))<=best)return;
  let v=res.find(a=>cap[a]>0);if(v===undefined)return;
  for(let i of by.get(v)){let ps=valid[i];if(v===min&&i<low)continue;if(ps.length===3&&tr>=2)continue;if(!ps.every(w=>cap[w]>0))continue;localAttempts++;
   if(!starOK(G,ps)){localReject++;continue;}
   for(let w of ps)cap[w]--;insert(G,ps);cur.push(i);
   dfs(weight+ps.length-1,tr+(ps.length===3),v,i+1);
   cur.pop();pop(G);for(let w of ps)cap[w]++;
   if(hitLimit)return;
  }
  let saved=cap[v];cap[v]=0;dfs(weight,tr,-1,0);cap[v]=saved;
 }
 dfs(0,0,-1,0);
 return {X,best,witness,calls:localCalls,reject:localReject,attempts:localAttempts,aborted:hitLimit};
}

function canon(p,X){
 let {F,d}=p,Y=d.map((a,v)=>v).filter(v=>d[v]===3),W=p.W,best=null;
 for(let uflip=0;uflip<2;uflip++)for(let side0=0;side0<2;side0++)for(let side1=0;side1<2;side1++){
  let xm=new Map();for(let x=3;x<=6;x++){let u=(x-3)>>1,k=(x-3)&1;xm.set(x,3+2*(u^uflip)+(k^(u?side1:side0)));}
  let rec=Y.map(y=>({y,key:[...F[y]].filter(x=>d[x]===2).map(x=>xm.get(x)).sort((a,b)=>a-b).join("")})).sort((a,b)=>a.key.localeCompare(b.key));
  let groups=[];for(let a of rec){if(!groups.length||groups.at(-1)[0].key!==a.key)groups.push([]);groups.at(-1).push(a);}
  function dfs(i,map,ys){if(i===groups.length){
   let xc=new Map(p.xchoice),ws=W.map(w=>({w,key:[...F[w]].filter(y=>d[y]===3).map(y=>map.get(y)).sort((a,b)=>a-b).join(".")+":"+(xc.has(w)?xm.get(xc.get(w)):"F")})).sort((a,b)=>a.key.localeCompare(b.key)||a.w-b.w);
   let key=xm.get(X)+"|"+ys.join(",")+"|"+ws.map(x=>x.key).join(",");
   if(best===null||key<best.key){let label=Array(F.length);label[0]=0;label[1]=1+uflip;label[2]=1+(1^uflip);for(let [x,k] of xm)label[x]=k;for(let [y,k] of map)label[y]=7+k;for(let j=0;j<ws.length;j++)label[ws[j].w]=7+Y.length+j;best={key,label};}return;}
   let g=groups[i];ok(g.length<=2,"Y twin multiplicity");let orders=g.length===2?[g,g.slice().reverse()]:[g];for(let order of orders){let M=new Map(map),s=ys.slice();for(let a of order){M.set(a.y,s.length);s.push(a.key);}dfs(i+1,M,s);}
  }dfs(0,new Map,[]);
 }
 return best;
}
let classes=new Map(),bijections=0,candidateChecks=0;
for(let i=0;i<prefixes.length;i++)for(let X=3;X<=6;X++){
 let p=prefixes[i],{key,label}=canon(p,X);
 if(!classes.has(key))classes.set(key,{i,X,count:0,label});
 let rep=classes.get(key),q=prefixes[rep.i],inv=Array(q.F.length);for(let v=0;v<q.F.length;v++)inv[rep.label[v]]=v;
 let perm=label.map(j=>inv[j]);ok(perm.length===q.F.length&&new Set(perm).size===perm.length&&perm.every(v=>v!==undefined),"bijection");ok(perm[X]===rep.X,"resource choice");
 let pxc=new Map(p.xchoice),qxc=new Map(q.xchoice);
 for(let a=0;a<p.F.length;a++){for(let b=0;b<p.F.length;b++)ok(p.F[a].has(b)===q.F[perm[a]].has(perm[b]),"physical adjacency");if(p.d[a]===4)ok(pxc.has(a)?qxc.get(perm[a])===perm[pxc.get(a)]:!qxc.has(perm[a]),"resource label");}
 let sig=ps=>ps.slice().sort((a,b)=>a-b).join(","),cand=new Set(q.candidates.map(sig));
 ok(p.candidates.length===q.candidates.length,"star count invariant");for(let ps of p.candidates){ok(cand.has(sig(ps.map(x=>perm[x]))),"star map");candidateChecks++;}
 rep.count++;bijections++;
}
console.log(JSON.stringify({prefixes:prefixes.length,classes:classes.size,bijections,candidateChecks,coverage:[...classes.values()].reduce((s,x)=>s+x.count,0)}));
let rows=[...classes.values()].sort((x,y)=>prefixes[x.i].candidates.length-prefixes[y.i].candidates.length),results=[];
for(let x of rows){let p=prefixes[x.i],r=optimize(p,x.X,Infinity),row={prefix:x.i,weight:x.count,y:p.ycase,mp:p.mp,candidate:p.candidates.length,...r};results.push(row);ok(!r.aborted,"no abort");}
let by=results.reduce((a,x)=>{let k=x.y+","+x.mp,t=a[k]??={cases:0,covered:0,best:0};t.cases++;t.covered+=x.weight;t.best=Math.max(t.best,x.best);return a},{});
let total=results.reduce((a,x)=>(a.calls+=x.calls,a.reject+=x.reject,a.attempts+=x.attempts,a.coverage+=x.weight,a),{calls:0,reject:0,attempts:0,coverage:0});ok(results.length===49&&total.coverage===392&&Math.max(...results.map(r=>r.best))===8,"exact replay");
console.log(JSON.stringify({by,total,best:Math.max(...results.map(x=>x.best)),witness:results.find(x=>x.best===8)},null,2));

