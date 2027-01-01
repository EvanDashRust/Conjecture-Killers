// Pass 820 physical cycle-price surgery and abstract fringe synchronization.
// Synthetic physical graphs need not be dyadic-free.
let seed=820;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(x,m){if(!x)throw Error(m)}
const keyset=S=>[...S].sort((a,b)=>a-b).join(",");
function enumerate(n,es,links,tags){
 let A=Array.from({length:n},()=>[]);es.forEach(([u,v],i)=>{A[u].push([v,i]);A[v].push([u,i])});
 let out=[],S=new Set;
 for(let s=0;s<n;s++){let P=[s],seen=new Set(P);function dfs(v,l,edgeCount){for(let [u,i] of A[v]){
  if(u===s&&l>=2){let cross=edgeCount+(links.has(i)?1:0)>0;out.push({len:l+1,cross,q:seen.has(tags.q),tri:seen.has(tags.s)&&seen.has(tags.t),standalone:!cross&&l+1===3&&seen.has(tags.q)&&seen.has(tags.s)&&seen.has(tags.t)});S.add(l+1);}
  else if(u>s&&!seen.has(u)){seen.add(u);P.push(u);dfs(u,l+1,edgeCount+(links.has(i)?1:0));P.pop();seen.delete(u)}
 }}dfs(s,0,0)}
 return {out,S};
}
let T={rings:0,surgeryVariants:0,cycleVisits:0,nonTriangle:0,triangle:0,fringeWitnesses:0,mixedFringeExcluded:0,arithmeticSets:0};
for(let trial=0;trial<90;trial++){
 const m=4+rng(3),triangle=trial%2===0,baseSizes=Array.from({length:m},(_,i)=>i===0?4:3+rng(2));
 const f0=rng(m-2),chords=Array.from({length:m},(_,i)=>i>0&&baseSizes[i]===4&&rng(2));
 function build(mode='original',f=f0,extra=false){
  let n=0,bl=[],E=[],q=-1,s=-1,t=-1;
  for(let i=0;i<m;i++){
   let vs=Array.from({length:baseSizes[i]},()=>n++),es=[];
   for(let j=0;j<vs.length;j++)if(!(i===0&&j===1))es.push([vs[j],vs[(j+1)%vs.length]]);
   if(chords[i])es.push([vs[0],vs[2]]);
   if(i===0){let a=vs[1],b=vs[2];
    if(mode==='original'){
     if(triangle){s=n++;t=n++;q=n++;es.push([a,s],[s,t],[s,q],[q,t],[t,b]);}
     else{q=n++;es.push([a,q],[q,b]);}
    }else if(mode==='edge')es.push([a,b]);
    else if(mode==='twoedge'){q=n++;es.push([a,q],[q,b]);}
   }
   bl.push({a:vs[0],b:vs.at(-1)});E.push(...es);
  }
  let qnew=extra?n++:-1;
  let parent=Array.from({length:n},(_,i)=>i);function root(x){while(parent[x]!==x)x=parent[x];return x}
  let joins=[];for(let i=0;i<m;i++){let a=bl[i].b,b=bl[(i+1)%m].a;if(i<f)parent[root(a)]=root(b);else if(extra&&i===m-1)joins.push([a,qnew],[qnew,b]);else joins.push([a,b]);}
  let labels=[...new Set(parent.map((_,i)=>root(i)))],mp=new Map(labels.map((v,i)=>[v,i])),es=[...E,...joins].map(([a,b])=>[mp.get(root(a)),mp.get(root(b))]);
  ok(es.every(([a,b])=>a!==b),"loop");ok(new Set(es.map(([a,b])=>[Math.min(a,b),Math.max(a,b)].join(":"))).size===es.length,"duplicate");
  let c=enumerate(labels.length,es,new Set(joins.map((_,i)=>E.length+i)),{q:q<0?-1:mp.get(root(q)),s:s<0?-1:mp.get(root(s)),t:t<0?-1:mp.get(root(t))});
  return {v:labels.length,e:es.length,c};
 }
 let old=build(),modes=triangle?['edge','twoedge']:['edge'];
 for(let mode of modes)for(let f=0;f<=m-2;f++)for(let extra of [false,true]){
  if(mode==='twoedge'&&extra)continue;
  let B=build(mode,f,extra),offset=f0-f+(extra?1:0),pred=new Set;
  for(let c of old.c.out){let l=c.len;
   if(triangle){
    if(c.standalone||c.tri&&c.q)continue; // keep old shorter triangle route, discard old longer duplicate
    if(c.tri)l-=mode==='edge'?2:1;
   }else if(c.q)l--;
   if(c.cross)l+=offset;pred.add(l);
  }
  ok(keyset(pred)===keyset(B.c.S),"exact surgery spectrum");
  let loss=triangle?(mode==='edge'?3:2):1;ok(B.v===old.v-loss+offset,"vertex formula");
  T.surgeryVariants++;T.cycleVisits+=B.c.out.length;
 }
 T.rings++;T.cycleVisits+=old.c.out.length;T[triangle?'triangle':'nonTriangle']++;
}
function range(a,b){return Array.from({length:b-a+1},(_,i)=>a+i)}
for(let test=0;test<400;test++){
 let e1=1+rng(6),e2=1+rng(6),l1=10+rng(5),l2=10+rng(5),u1=l1+e2+4+rng(8),u2=l2+e1+4+rng(8);
 let A=[...new Set([l1-e1,...range(l1,u1),u1+e1])],B=[...new Set([l2-e2,...range(l2,u2),u2+e2])],S=new Set;for(let a of A)for(let b of B)S.add(a+b);
 for(let a of A)for(let b of B)for(let d=-4;d<=4;d++)if(d!==0){
  let lowA=a-d<l1,highA=a-d>u1,lowB=b-d<l2,highB=b-d>u2,mixed=lowA&&highB||highA&&lowB;
  if(mixed){ok(S.has(a+b-d),"mixed fringe must fill target");T.mixedFringeExcluded++;}
  if(!S.has(a+b-d)){ok(lowA&&lowB||highA&&highB,"witness fringes synchronize");T.fringeWitnesses++}
 }
 T.arithmeticSets++;
}
console.log(JSON.stringify(T));