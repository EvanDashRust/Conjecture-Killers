// Pass 819: actual whole-block reassembly and explicit bounded-price arithmetic.
// Synthetic rings may contain dyadics; arithmetic triples abstract.
let seed=819;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(x,m){if(!x)throw Error(m)}
function spectrum(n,es){let A=Array.from({length:n},()=>[]);for(let [u,v] of es){A[u].push(v);A[v].push(u)}let S=new Set,cycles=0;
 for(let s=0;s<n;s++){let seen=new Set([s]);function dfs(v,l){for(let u of A[v])if(u===s&&l>=2){S.add(l+1);cycles++}else if(u>s&&!seen.has(u)){seen.add(u);dfs(u,l+1);seen.delete(u)}}dfs(s,0)}return {S:[...S].sort((a,b)=>a-b).join(","),cycles}}
let T={rings:0,blocks:0,reassemblies:0,cycleVisits:0,singletonDefects:0,arithmeticCases:0,largeOrderCases:0};
for(let trial=0;trial<120;trial++){
 let m=3+rng(4),singleton=trial%2===0,blocks=[],n=0;
 for(let i=0;i<m;i++){let size=3+rng(3),vs=Array.from({length:size},()=>n++),es=[];for(let j=0;j<size;j++)es.push([vs[j],vs[(j+1)%size]]);if(size>=4&&rng(2))es.push([vs[0],vs[2]]);blocks.push({a:vs[0],b:vs[size-1],es})}
 let q=singleton?n++:-1,all=blocks.flatMap(x=>x.es),f=rng(m-(singleton?1:0)-1);
 function build(order,rev,IDs,qi){
  let parent=Array.from({length:n},(_,i)=>i);function root(x){while(parent[x]!==x)x=parent[x];return x}
  let joins=[];for(let i=0;i<m;i++){let l=blocks[order[i]],r=blocks[order[(i+1)%m]],u=rev[i]?l.a:l.b,v=rev[(i+1)%m]?r.b:r.a;
   if(i===qi){joins.push([u,q],[q,v]);}
   else if(IDs.has(i)){parent[root(u)]=root(v);}
   else joins.push([u,v]);
  }
  let labels=[...new Set(parent.map((_,i)=>root(i)))],mp=new Map(labels.map((v,i)=>[v,i])),E=[...all,...joins].map(([u,v])=>[mp.get(root(u)),mp.get(root(v))]);
  ok(E.every(([u,v])=>u!==v),"loop");ok(new Set(E.map(([u,v])=>[Math.min(u,v),Math.max(u,v)].join(":"))).size===E.length,"parallel");
  return {v:labels.length,e:E.length,spectrum:spectrum(labels.length,E)};
 }
 let order=Array.from({length:m},(_,i)=>i),rev=Array(m).fill(false),IDs=new Set(Array.from({length:f},(_,i)=>i)),a=build(order,rev,IDs,singleton?m-1:-1);
 for(let i=m-1;i>0;i--){let j=rng(i+1);[order[i],order[j]]=[order[j],order[i]];}rev=order.map(()=>!!rng(2));
 let qpos=singleton?rng(m):-1,candidates=Array.from({length:m},(_,i)=>i).filter(i=>i!==qpos);
 for(let i=candidates.length-1;i>0;i--){let j=rng(i+1);[candidates[i],candidates[j]]=[candidates[j],candidates[i]]}
 let b=build(order,rev,new Set(candidates.slice(0,f)),qpos);ok(a.v===b.v&&a.e===b.e&&a.spectrum.S===b.spectrum.S,"reassembly invariant");T.rings++;T.blocks+=m;T.reassemblies++;T.cycleVisits+=a.spectrum.cycles+b.spectrum.cycles;T.singletonDefects+=+singleton;
}
for(let i=0;i<15000;i++){
 let K=5+rng(100),F=4*(K+2)*(K*K+3*(K+1))+4,h=F+10+rng(10000),f=F+1+rng(h-F-1);
 // Take identical symbolic extrema, but allow very large component orders.
 let d0=1+rng(Math.floor((K-3)/2)),p0=2*d0+3+rng(K-(2*d0+3)+1),w0=p0+1+(i%2===0?rng(1000000):rng(K+1));
 let d=BigInt(h*(d0+1)-f-1),p=BigInt(h*(p0+1)-f-1),w=BigInt(h*w0-f),F0=BigInt(f),den=BigInt(4*(K+2)),en=F0;
 // Both slacks before division, exact integer arithmetic.
 let pn=den*F0*(p-d)-en*(p+F0+1n),wn=den*F0*(w-d-1n)-en*(w+F0);
 ok(pn>=BigInt(K*K)*den*(d+F0+1n),"price slack");ok(wn>0n,"strict order slack");ok(en>=den*BigInt(K*K+3*(K+1)),"ceil/rounding endpoint budget");
 T.arithmeticCases++;if(w0>100*K)T.largeOrderCases++;
}
console.log(JSON.stringify(T));