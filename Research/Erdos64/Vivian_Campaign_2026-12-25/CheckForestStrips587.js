// Independent finite controls: XOR of a graph cycle basis, disjoint rail replacements,
// and exact marginal bills. Pricing/sumset theorem is not tested by these controls.
let state=9024501;function rnd(n){state=(Math.imul(state,1664525)+1013904223)>>>0;return state%n;}
function assert(x,m){if(!x)throw Error(m);}
let cases=0,sets=0,active=0,chains=0,adjacent=0,none=0;
for(let trial=0;trial<200;trial++){
 const k=1+rnd(4), labels=Array.from({length:2*k},(_,i)=>i);
 for(let i=labels.length-1;i>0;i--){let j=rnd(i+1);[labels[i],labels[j]]=[labels[j],labels[i]];}
 const sizes=Array.from({length:k},()=>2+rnd(5));
 let n=0, rails=Array.from({length:k},()=>[[],[]]),free=[];
 for(let label of labels){const s=label>>1,t=label%2;free.push(n++);
 for(let j=0;j<sizes[s];j++)rails[s][t].push(n++);
 if(rnd(3)===0)free.push(n++);
 }
 // All strips get either a shared star witness at off-rail C sites or no external witness.
 // The second rail is in reversed cyclic order by its definition.
 for(let s=0;s<k;s++)rails[s][1].reverse();
 const edges=[], index=new Map();
 function add(u,v){let key=[Math.min(u,v),Math.max(u,v)].join(",");assert(!index.has(key),"duplicate");
 let i=edges.length;index.set(key,i);edges.push([u,v,1+rnd(50)]);return i;}
 function id(u,v){return index.get([Math.min(u,v),Math.max(u,v)].join(","));}
 for(let i=0;i<n;i++)add(i,(i+1)%n);
 const rim=n, hub=n++;let ext=[];
 // Select a bounded star with all selected terminals on the rim outside closed rails.
 for(let i=0;i<free.length;i++)if(rnd(5)!==0)ext.push(free[i]);
 if(ext.length<2)ext=free.slice(0,Math.min(2,free.length));
 for(let v of ext)add(v,hub);
 const oldE=edges.length;
 // Basis: C and each star triangle-shaped return through a fixed first spoke and C arc.
 const basis=[Array.from({length:rim},(_,i)=>i)];
 for(let j=1;j<ext.length;j++){
 let a=ext[0],b=ext[j];if(a>b)[a,b]=[b,a];
 basis.push([id(a,hub),id(b,hub),...Array.from({length:b-a},(_,i)=>a+i)]);
 }
 const info=rails.map(([a,b])=>{
 const ar=a.slice(1).map((v,i)=>id(v,a[i])),br=b.slice(1).map((v,i)=>id(v,b[i]));
 assert(ar.every(x=>x!==undefined)&&br.every(x=>x!==undefined),"rails");
 const rungs=a.map((v,i)=>{let mid=n++;return [add(v,mid),add(mid,b[i])];});
 return {ar,br,rungs};
 });
 const counts=info.map(()=>[0,0,0,0]), marg=Array(oldE).fill(0);let sumBill=0;
 let samples=2**basis.length;
 for(let mask=0;mask<samples;mask++){
 const used=new Set();for(let i=0;i<basis.length;i++)if((mask>>i)&1)for(let e of basis[i])used.has(e)?used.delete(e):used.add(e);
 const activeStrips=[];
 for(let s=0;s<k;s++){
 const {ar,br,rungs}=info[s],a=used.has(ar[0])?1:0,b=used.has(br[0])?1:0;
 assert(ar.every(e=>used.has(e)===!!a)&&br.every(e=>used.has(e)===!!b),"partial rail");
 counts[s][2*a+b]++;
 if(a===b)continue;
 active++;for(let e of a?ar:br)used.delete(e);let side=a?0:1, inserted=[];
 for(let j=0;j<rungs.length;j++){
 if(j<2*Math.floor(rungs.length/2)){for(let e of rungs[j]){used.add(e);inserted.push(e);}side^=1;}
 if(j+1<rungs.length){const e=(side===0?ar:br)[j];used.add(e);inserted.push(e);}
 }
 activeStrips.push(inserted);
 }
 const deg=Array(n).fill(0);for(let e of used){const [u,v]=edges[e];deg[u]++;deg[v]++;if(e<oldE){marg[e]++;sumBill+=edges[e][2];}}
 assert(deg.every(d=>d%2===0),"evenness");
 // For each zigzag all intermediate vertices have degree two, so it is indivisible
 // under every simple-cycle decomposition.
 for(let list of activeStrips){
 const local=new Map();for(let e of list)for(let v of edges[e].slice(0,2))local.set(v,(local.get(v)||0)+1);
 assert([...local.values()].filter(x=>x===1).length===2,"two ends");
 assert([...local].every(([v,d])=>d===1||d===2&&deg[v]===2),"forced interiors");chains++;
 }
 sets++;
 }
 // C generator toggles both rails. If any generator toggles their XOR,
 // the pair is uniform; otherwise no strip is active.
 for(let s=0;s<k;s++){
 const [c0,c1,c2,c3]=counts[s];assert(c0===c3&&c1===c2,"paired symmetry");
 if(c1){assert(c0===c1&&4*c0===samples,"uniform pair");}else none++;
 }
 for(let e=0;e<oldE;e++)assert(marg[e]===0||2*marg[e]===samples,"marginal failure");
 assert(2*sumBill<=samples*edges.slice(0,oldE).reduce((t,e)=>t+e[2],0),"expected minimum bill");
 cases++;
}
console.log(JSON.stringify({cases,sets,active,chains,neverActiveStrips:none}));
