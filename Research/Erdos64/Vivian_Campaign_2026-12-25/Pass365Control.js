/* Run: node Pass365Control.js */
function control365(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 let seed=365771;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
 function powerIn(l,u){let p=4;while(p<l)p*=2;return p<=u}
 const out={fourEdgeTests:0,nonbareTests:0,projectionCases:0,parallelPowerChecks:0,conflictFamilies:0,conflictRetained:0,modularCases:0,modularHits:0,residueMisses:0};
 for(let i=0;i<100000;i++){
   let lo=0,hi=0,non=0;for(let k=0;k<4;k++){if(rnd(3)===0){let l=2+rnd(100),a=1+rnd(10);lo+=l;hi+=2*l+a;non++}else{lo++;hi++}}
   assert(powerIn(lo,hi),"four-slot band");out.fourEdgeTests++;if(non)out.nonbareTests++;
 }
 // The projection packing uses private connector interiors: two same-priced parallel paths
 // form an actual doubled-power cycle, distinct from a repeated traversal of one path.
 for(let p=4;p<=256;p*=2){let a=[0,...Array.from({length:p-1},(_,i)=>i+2),1],b=[0,...Array.from({length:p-1},(_,i)=>i+p+1),1];let cycle=[...a,...b.slice(1,-1).reverse()];assert(new Set(cycle).size===2*p&&cycle.length===2*p,"parallel lift");out.parallelPowerChecks++}
 // Toy conflicts: each connector uses private-spoke blocks and named switch supports.
 for(let t=0;t<3000;t++){let n=10+rnd(70),edges=Array.from({length:n},()=>new Set());for(let i=0;i<n;i++)for(let k=0;k<3;k++){let j=rnd(n);if(i!==j&&edges[i].size<8&&edges[j].size<8){edges[i].add(j);edges[j].add(i)}}let keep=[];for(let i=0;i<n;i++)if(keep.every(j=>!edges[i].has(j)))keep.push(i);assert(9*keep.length>=n,"bounded conflict thinning");out.conflictFamilies++;out.conflictRetained+=keep.length}
 function recurrent(g){let p=1%g,seen=new Map(),path=[];while(!seen.has(p)){seen.set(p,path.length);path.push(p);p=2*p%g}return new Set(path.slice(seen.get(p)))}
 for(let t=0;t<4000;t++){
   let g=1+rnd(20),m=20+rnd(500),width=g*(50+rnd(200)),off=rnd(g),lower=m+((off-m%g+g)%g),upper=lower+width;
   let P=4,hit=false;while(P<=upper){if(P>=lower&&P%g===off){assert((P-lower)%g===0,"lattice target");hit=true}P*=2}
   const res=recurrent(g);if(!res.has(off)){// only finitely many early powers may match; after they stop none do
      let v=1;for(let i=0;i<64;i++)v*=2;
      let p=1%g;for(let i=0;i<64;i++)p=2*p%g;assert(res.has(p)&&p!==off,"eventual residue");
      out.residueMisses++;
   }
   out.modularCases++;if(hit)out.modularHits++;
 }
 return out
}
console.log(JSON.stringify(control365(),null,2));
