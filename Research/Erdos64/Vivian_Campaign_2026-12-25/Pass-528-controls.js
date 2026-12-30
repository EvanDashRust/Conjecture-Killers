
const assert=(x,m="assertion")=>{if(!x)throw Error(m)};
let seed=528;const rand=n=>(seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n;
function graph(E){let g=new Map;for(let [a,b] of E){if(!g.has(a))g.set(a,[]);if(!g.has(b))g.set(b,[]);g.get(a).push(b);g.get(b).push(a)}return g}
function comps(g){let all=[],seen=new Set;for(let a of g.keys())if(!seen.has(a)){let Q=[a],S=new Set([a]);seen.add(a);while(Q.length){for(let b of g.get(Q.pop())??[])if(!seen.has(b)){seen.add(b);S.add(b);Q.push(b)}}all.push(S)}return all}
function penalty(E,H){let g=graph(E);assert([...g.values()].every(a=>a.length%2===0),"even");return comps(g).filter(S=>![...S].some(v=>H.has(v))).length+[...g].reduce((s,[v,nb])=>s+(H.has(v)?0:Math.max(0,nb.length/2-1)),0)}
function repair(n,edges,odd){
 const g=Array.from({length:n},()=>[]);edges.forEach(([a,b],i)=>{if(a!==b){g[a].push([b,i]);g[b].push([a,i])}});
 let seen=new Set,chosen=new Set;
 function dfs(v){seen.add(v);for(const [u,i]of g[v])if(!seen.has(u)){dfs(u);if(odd[u]){chosen.add(i);odd[u]^=1;odd[v]^=1}}}
 for(let i=0;i<n;i++)if(!seen.has(i)){dfs(i);assert(!odd[i],"component parity")}return chosen;
}
let cases=0,off=0,loops=0,repeats=0,strict=0;
for(let it=0;it<5000;it++){
 let E=[],oldN=0,nc=1+rand(4);
 for(let j=0;j<nc;j++){
  let len=3+rand(5),v=Array.from({length:len},()=>oldN++);
  for(let k=0;k<len;k++)E.push([v[k],v[(k+1)%len]]);
  if(rand(2)){let a=v[rand(len)],b=oldN++,c=oldN++;E.push([a,b],[b,c],[c,a])}
 }
 let gc=graph(E),cs=comps(gc),compId=new Map;cs.forEach((S,i)=>S.forEach(v=>compId.set(v,i)));
 let offN=rand(5),pins=oldN+offN,next=pins;
 const proj=v=>v<oldN?compId.get(v):nc+v-oldN;
 const bank=Array.from({length:2+rand(25)},()=>[rand(pins),rand(pins)]);
 let pe=bank.map(([a,b])=>[proj(a),proj(b)]),po=Array(nc+offN).fill(0);
 for(let[a,b]of pe){po[a]^=1;po[b]^=1}
 let omit=repair(po.length,pe,po),J=bank.filter((_,i)=>!omit.has(i)),add=[],t=Array(pins).fill(0);
 for(let[a,b]of J){t[a]++;t[b]++;let x=next++,y=next++;add.push([a,x],[x,y],[y,b]);if(a===b)loops++}
 let odd=Array(oldN).fill(0);for(let v=0;v<oldN;v++)odd[v]=t[v]%2;
 let chosen=repair(oldN,E,odd);
 let E1=E.filter((_,i)=>chosen.has(i)).concat(add),E2=E.filter((_,i)=>!chosen.has(i)).concat(add);
 let H=new Set(Array.from({length:pins},(_,i)=>i).filter(()=>rand(3)===0));
 let gAdd=graph(add),kc=comps(gAdd),u=0,vnew=0;
 for(let S of kc)if(![...S].some(x=>H.has(x))){u++;if(![...S].some(x=>x<oldN))vnew++}
 let Xi=0;
 for(let i=0;i<pins;i++)if(!H.has(i)&&t[i]){
  if(i<oldN)Xi+=t[i]-1;else{assert(t[i]%2===0);Xi+=t[i]-2;off++}
  if(t[i]>1)repeats++;
 }
 let delta=penalty(E1,H)+penalty(E2,H)-penalty(E,H);
 assert(delta<=Xi+u+vnew,"component penalty");assert(Xi+u+vnew<=2*J.length,"universal cap");
 if(delta<Xi+u+vnew)strict++;
 cases++;
}
console.log("Complementary penalty fixtures "+cases+"; off-old endpoint occurrences "+off+"; repeated unfree occurrences "+repeats+"; physical loops "+loops+"; strict inequalities "+strict);
// Independent direct promotion-cost enumeration for occupied endpoint clusters.
let fees=0;
for(let k=0;k<1000;k++){
 const n=1+rand(8),lambda=1+rand(20),beta=1+rand(30);
 const counts=Array.from({length:n},()=>1+rand(10));
 // Doubled price units. One connected cluster avoids all original free sites.
 let best=Infinity;for(let Q=0;Q<1<<n;Q++){
  let v=Q===0?lambda:0;
  for(let i=0;i<n;i++)v+=(Q>>i&1)?2*beta:lambda*(counts[i]-1);
  best=Math.min(best,v);
 }
 let base=counts.reduce((s,t)=>s+Math.min(2*beta,lambda*(t-1)),0);
 let premium=Math.min(...counts.map(t=>2*beta-lambda*(t-1)));
 if(premium>0)base+=Math.min(lambda,premium);
 assert(base===best);fees++;
}
console.log("Connected cluster fee minimization "+fees+" exact enumerations.");
console.log("All checks pass; synthetic graphs test parity/penalty algebra, not dyadic-free minima.");
