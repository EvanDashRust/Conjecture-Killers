// Independent finite arithmetic and combinatorial controls for Pass 483.
const assert=(p,m)=>{if(!p)throw Error(m)};
let seed=4831229;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
let phase=0,credits=0,predecessors=0,hall=0,common=0,matched=0,critical=0,bands=0;
for(let g=3;g<=256;g++){
 const ws=[];for(let w=0;w<g;w++)if(2*w%g===0)ws.push(w);
 assert(ws.length===(g%2===0?2:1),"order two subgroup");
 assert((2*1)%g!==0,"no bare interior unit");
 assert((2*2)%g===0?g===4:g!==4,"short strand modulus");
 for(let i=0;i<300;i++){
  const arr=Array.from({length:3+rnd(20)},()=>ws[rnd(ws.length)]);
  const split=1+rnd(arr.length-1),a=arr.slice(0,split).reduce((s,x)=>s+x,0),b=arr.slice(split).reduce((s,x)=>s+x,0);
  if((a-b)%g===0)assert((a+b)%g===0,"equal arc implies zero cycle");
  phase++;
 }
}
for(let k1=1;k1<=20;k1++)for(let k2=0;k2<=20;k2++)
for(let u1=0;u1<=k1+1;u1++)for(let u2=0;u2<=k2+1;u2++){
 const a=u1-k1,b=u2-k2;
 if(a<=-2&&b<=1){assert(a+b+2<=1&&a+b+1<=1,"enlarged clean class");credits++}
 if(a<=0){assert(u1+1<=k1+1,"prefix power credit");critical++}
}
for(let l=1;l<=100000;l++){
 const P=2**(1+Math.floor(Math.log2(l)));
 assert(P-1>=l&&P-1<=2*l-1,"interval predecessor");predecessors++;
}
// Build bipartite 2-degenerate graphs without squares by insertion of <=2 edges at a new vertex,
// biased toward a small set of hubs. Run exact cloned matching on the retained high subset.
for(let iter=0;iter<400;iter++){
 const n=60+rnd(60),adj=Array.from({length:n},()=>new Set()),color=Array.from({length:n},(_,i)=>i%2);
 for(let i=2;i<n;i++){
   const cand=[];for(let j=0;j<i;j++)if(color[j]!==color[i])cand.push(j);
   if(!cand.length)continue;
   const a=cand[rnd(Math.min(cand.length,8))];adj[i].add(a);adj[a].add(i);
   const options=cand.filter(b=>b!==a&&![...adj[a]].some(w=>w!==i&&adj[b].has(w)));
   if(options.length&&rnd(100)<85){const b=options[rnd(options.length)];adj[i].add(b);adj[b].add(i)}
 }
 const U=8+rnd(8),Z=new Set(adj.map((a,i)=>a.size>=U?i:-1).filter(i=>i>=0));
 const high=[...Z].filter(z=>[...adj[z]].filter(w=>Z.has(w)).length<=U/2);
 assert(high.length+1e-9>=(1-8/U)*Z.size,"high pruning");
 const q=Math.floor(U/4-1),clones=high.flatMap(z=>Array(q).fill(z)),owner=new Map();
 function augment(id,vis){for(const y of adj[clones[id]]){if(Z.has(y)||vis.has(y))continue;vis.add(y);if(!owner.has(y)||augment(owner.get(y),vis)){owner.set(y,id);return true}}return false}
 for(let id=0;id<clones.length;id++)assert(augment(id,new Set()),"Hall allocation");
 assert(owner.size===clones.length,"distinct low sites");matched+=owner.size;
 const Y=new Map();for(const z of Z)for(const y of adj[z])if(!Z.has(y))Y.set(y,(Y.get(y)||0)+1);
 const E=[...Y.values()].reduce((s,x)=>s+x,0),p=[...Y.values()].reduce((s,x)=>s+x*(x-1)/2,0);
 assert(p<=Z.size*(Z.size-1)/2,"common neighbor bound");
 if(E)assert(Y.size*(E+Z.size*(Z.size-1))>=E*E,"distinct neighbor inequality");
 hall++;common++;
}
for(let i=0;i<20000;i++){
 const B=1+rnd(200),v=Array.from({length:B},()=>rnd(2)),tau=v.reduce((a,b)=>a+b,0);
 let pairs=0,run=0;for(const x of [...v,1]){if(!x)run++;else{pairs+=Math.floor(run/2);run=0}}
 assert(2*pairs>=B-2*tau-1&&tau+2*pairs>=Math.floor(B/2),"paired trivial bands");bands++;
}
console.log(JSON.stringify({phase,credits,predecessors,hall,common,matched,critical,bands,seed}));