// Boundary low-site and common-contact checks on synthetic physical slots.
// Degree losses are measured in the actual expansion, not inferred from weights.
let seed=951764;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function ck(x,m){if(!x)throw Error(m);}
let trials=500,components=0,pairs=0,losses=0,baseMass=0,markedSets=0,hubChecks=0;
for(let t=0;t<trials;t++){
 let ell=6+rand(24),L=Array.from({length:ell},(_,i)=>i),y=ell,n=ell+1,records=[],logical=[];
 function le(u,v){let q={u,v,es:[],vs:new Set([u,v]),bare:rand(3)===0};logical.push(q);return q;}
 for(let i=1;i<ell;i++)le(i-1,i);
 for(let j=0;j<1+rand(12);j++){
  let w={vs:[],contacts:new Set(),logical:[]};
  for(let i=0,z=1+rand(18);i<z;i++){let v=n++;if(i)w.logical.push(le(w.vs[rand(i)],v));w.vs.push(v);}
  let chosen=new Set([rand(ell),rand(ell)]);while(chosen.size<2)chosen.add(rand(ell));
  for(let r=0;r<rand(10);r++)chosen.add(rand(ell));
  for(let c of chosen){w.contacts.add(c);let xs=new Set([w.vs[rand(w.vs.length)]]);for(let j=0;j<rand(4);j++)xs.add(w.vs[rand(w.vs.length)]);for(let x of xs)w.logical.push(le(c,x));}
  for(let x of w.vs)if(rand(4)===0)w.logical.push(le(y,x));
  records.push(w);components++;
 }
 const edges=[];function add(u,v){let i=edges.length;edges.push([u,v]);return i;}
 for(let a of logical){let {u,v}=a;if(a.bare)a.es.push(add(u,v));else if(rand(2)===0){let z=n++;a.vs.add(z);a.es.push(add(u,z),add(z,v));}
  else{let x=n++,z=n++;a.vs.add(x);a.vs.add(z);a.es.push(add(u,x),add(u,z),add(v,x),add(v,z),add(x,z));}}
 let original=Array(n).fill(0),degR=Array(n).fill(0);for(let [u,v] of edges){original[u]++;original[v]++;}
 for(let {u,v} of logical){degR[u]++;degR[v]++;}
 const D=new Set([...L,y]);let allBases=new Set();
 for(let w of records){
  let W=new Set(w.vs),bases=new Set();
  for(let a of w.logical)if(W.has(a.u)&&D.has(a.v))bases.add(a.u);else if(W.has(a.v)&&D.has(a.u))bases.add(a.v);
  for(let x of bases)allBases.add(x);baseMass+=bases.size;
  let cs=[...w.contacts];
  for(let i=0;i<Math.min(4,cs.length);i++)for(let j=i+1;j<cs.length;j++){
   let x=cs[i],z=cs[j],kept=new Set(),vertices=new Set([...w.vs,x,z]),lostBases=new Set();
   for(let a of w.logical){
    if(W.has(a.u)&&W.has(a.v)||W.has(a.u)&&[x,z].includes(a.v)||W.has(a.v)&&[x,z].includes(a.u)){
     for(let e of a.es)kept.add(e);for(let v of a.vs)vertices.add(v);
    }else{if(W.has(a.u))lostBases.add(a.u);if(W.has(a.v))lostBases.add(a.v);}
   }
   let d=Array(n).fill(0);for(let e of kept){let [u,v]=edges[e];d[u]++;d[v]++;}
   for(let v of vertices)if(original[v]>=3&&d[v]<3){ck(v===x||v===z||lostBases.has(v),"hidden physical low");losses++;}
   ck([...lostBases].every(v=>bases.has(v)),"loss not at exposed base");pairs++;
  }
 }
 ck(allBases.size<=degR[y]+L.reduce((a,x)=>a+degR[x],0),"base degree budget");
 // Greedy disjoint five-contact groups; all records then have <=4 unmarked feet.
 const C=new Set();for(let w of records){let rem=[...w.contacts].filter(v=>!C.has(v));while(rem.length>=5){for(let v of rem.splice(0,5))C.add(v);}}
 for(let w of records)ck([...w.contacts].filter(v=>!C.has(v)).length<=4,"unmarked feet");
 markedSets+=C.size;
 const H=new Set([...C,y]),Hbase=new Set();
 for(let w of records)for(let a of w.logical){if(H.has(a.u)&&!D.has(a.v))Hbase.add(a.v);else if(H.has(a.v)&&!D.has(a.u))Hbase.add(a.u);}
 const Dout=Math.max(0,...L.filter(v=>!C.has(v)).map(v=>degR[v]));
 ck(allBases.size<=Hbase.size+4*records.length*Dout,"hub mass");
 ck(Hbase.size<=degR[y]+[...C].reduce((a,x)=>a+degR[x],0),"hub degree");
 // Distinct raw-body slot picks have distinct open interiors; chosen base
 // ends are outside H, so avoiding H suffices for disjoint cycle supports.
 const picked=new Map();for(let w of records)for(let a of w.logical)
  if(!a.bare){const [u,v]=[a.u,a.v];if(H.has(u)&&!D.has(v)&&!picked.has(v))picked.set(v,{a,hub:u});if(H.has(v)&&!D.has(u)&&!picked.has(u))picked.set(u,{a,hub:v});}
 const supports=new Set();for(let [v,{a,hub}] of picked)for(let p of a.vs)if(p!==hub){ck(!supports.has(p),"shared support outside hub");supports.add(p);}
 hubChecks+=picked.size;
}
console.log(JSON.stringify({trials,components,pairs,losses,baseMass,markedSets,hubChecks}));