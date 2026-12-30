// Actual graph recurrence for nested exteriors. The temporary edge is only
// a zero-price bookkeeping label in extracting two separate real approaches.
let s=571229;function rnd(n){s=(Math.imul(s,1664525)+1013904223)>>>0;return s%n;}function ck(x,m){if(!x)throw Error(m);}
let trials=250,steps=0,actualPaths=0,recurrencePrices=0,cycles=0,plain=0;
for(let tr=0;tr<trials;tr++){
 let nv=2,edges=[],chain=[],depth=2+rnd(5);
 function edge(a,b){let i=edges.length;edges.push([a,b]);return i;}
 function atom(a,b){let x=nv++,y=nv++;return [edge(a,x),edge(a,y),edge(b,x),edge(b,y),edge(x,y)];}
 function build(a,b,d){
  let P={ports:[a,b],es:new Set(),plain:false};chain.push(P);
  if(d===0){for(let e of atom(a,b))P.es.add(e);return P;}
  if(rnd(2)===0){
   P.plain=true;plain++;
   let x=nv++,y=nv++,lead=[edge(a,x),edge(y,b)];P.child=build(x,y,d-1);
   for(let e of lead)P.es.add(e);for(let e of P.child.es)P.es.add(e);
   if(rnd(2)===0){P.cap=[edge(a,b)];P.es.add(P.cap[0]);}
   else {let u=nv++,v=nv++,aa=edge(a,u),bb=edge(v,b),alt=atom(u,v);for(let e of [aa,bb,...alt])P.es.add(e);
    P.cap=[aa,alt[0],alt[2],bb];}
  }else{
   let x=nv++,y=nv++,pairs=[[a,x],[a,y],[b,x],[b,y],[x,y]],g=rnd(5);
   for(let i=0;i<5;i++){let [u,v]=pairs[i];if(i===g){P.child=build(u,v,d-1);for(let e of P.child.es)P.es.add(e);}
    else if(rnd(4)===0){for(let e of atom(u,v))P.es.add(e);}else P.es.add(edge(u,v));}
  }return P;
 }
 const R=build(0,1,depth),q=nv++;edge(0,q);edge(q,1);
 if(rnd(3)===0)for(let e of atom(0,1)){} // real independent root exterior alternatives
 const all=edges.map((_,i)=>i);
 function enumerate(a,b,E,marker){
  let adj=Array.from({length:nv},()=>[]);
  for(let i of E){let [u,v]=edges[i];adj[u].push([v,i]);adj[v].push([u,i]);}
  if(marker){let [u,v]=marker;adj[u].push([v,-1]);adj[v].push([u,-1]);}
  let out=new Map(),seen=new Set([a]);
  function walk(u,path,usedMarker){if(u===b){let k=path.length-(usedMarker?1:0),tag=(usedMarker?"M":"B")+k;if(!out.has(tag))out.set(tag,path.slice());return;}
   for(let [v,e] of adj[u])if(!seen.has(v)){seen.add(v);path.push(e);walk(v,path,usedMarker||e===-1);path.pop();seen.delete(v);}
  }
  walk(a,[],false);return out;
 }
 function sort(A){return [...A].sort((a,b)=>a-b).join(",");}
 function vals(out,tag){return [...out.keys()].filter(k=>k[0]===tag).map(k=>Number(k.slice(1)));}
 function verifyCycle(es){let deg=new Map(),adj=new Map();ck(new Set(es).size===es.length,"repeated edge");
  for(let e of es){let [u,v]=edges[e];for(let a of [u,v])deg.set(a,(deg.get(a)||0)+1);if(!adj.has(u))adj.set(u,[]);if(!adj.has(v))adj.set(v,[]);adj.get(u).push(v);adj.get(v).push(u);}
  ck([...deg.values()].every(d=>d===2),"noncycle degrees");
  let q=[...adj.keys()].slice(0,1),seen=new Set(q);for(let i=0;i<q.length;i++)for(let v of adj.get(q[i]))if(!seen.has(v)){seen.add(v);q.push(v);}ck(seen.size===deg.size,"disconnected cycle");
 }
 let T=vals(enumerate(...R.ports,all.filter(e=>!R.es.has(e)),null),"B"),mov=[];
 for(let i=0;i<chain.length-1;i++){
  let P=chain[i],Q=P.child,local=[...P.es].filter(e=>!Q.es.has(e));
  let costs=enumerate(...Q.ports,local,P.ports),U=vals(costs,"M"),B=vals(costs,"B"),exact=vals(enumerate(...Q.ports,all.filter(e=>!Q.es.has(e)),null),"B");
  ck(U.length,"no advance");let rem=new Set([...B,...T.flatMap(t=>U.map(u=>t+u))]);
  ck(sort(rem)===sort(exact),"exterior recurrence");if(P.plain){ck(U.length===1&&U[0]===2,"plain advance");ck(B.includes(2+P.cap.length),"plain cap");}
  let d=Math.max(...U);mov.push({d,es:costs.get("M"+d).filter(e=>e!==-1)});
  T=exact;steps++;actualPaths+=exact.length;recurrencePrices+=rem.size;
 }
 for(let i=0;i<chain.length-1;i++)if(chain[i].plain)for(let j=i+1;j<chain.length-1;j++)if(chain[j].plain){
  let actual=[...chain[i].cap,...chain[j].cap,...mov.slice(i,j).flatMap(x=>x.es)];
  verifyCycle(actual);ck(actual.length===chain[i].cap.length+chain[j].cap.length+mov.slice(i,j).reduce((a,b)=>a+b.d,0),"cap price");
  cycles++;
 }
}
console.log(JSON.stringify({trials,steps,plain,actualPaths,recurrencePrices,cycles}));
