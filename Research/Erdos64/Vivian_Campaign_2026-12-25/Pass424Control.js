// Pass 424: finite abstract four-port switching and laminar tree checks.
// Run with node Pass424Control.js.
function run(){
 let seed=424;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
 let words=0,connectedCandidates=0,noncrossingChecks=0,chainsChecked=0;
 for(let trial=0;trial<1800;trial++){
   const p=2+rand(7),word=Array.from({length:2*p},(_,i)=>i%p);
   for(let i=word.length-1;i>0;i--){let j=rand(i+1);[word[i],word[j]]=[word[j],word[i]];}
   const positions=Array.from({length:p},()=>[]);
   word.forEach((v,i)=>positions[v].push(i));
   const capType=Array.from({length:p},()=>rand(2));
   const N=4*p;
   // Each occurrence has input/output ports; external edge from its output
   // to next input. Type0 or type1 cap matches ports across the two visits.
   const ext=Array(N);
   for(let i=0;i<2*p;i++){let a=2*i+1,b=2*((i+1)%(2*p));ext[a]=b;ext[b]=a;}
   function internal(mask){
     let mat=Array(N);
     function add(a,b){mat[a]=b;mat[b]=a;}
     for(let j=0;j<p;j++){
       const [i,h]=positions[j],a=2*i,b=2*h;
       if((mask>>j)&1){if(capType[j]===0){add(a,b);add(a+1,b+1);}else{add(a,b+1);add(a+1,b);}}
       else{add(a,a+1);add(b,b+1);}
     }
     return mat;
   }
   function traverse(mask){
     let mat=internal(mask),seen=new Set(),seq=[],x=0;
     do{
       if(seen.has(x)||seen.has(mat[x]))throw Error('cycle step');
       seen.add(x);seen.add(mat[x]);
       let lab=word[Math.floor(x/2)];
       if(!((mask>>lab)&1))seq.push(lab);
       x=ext[mat[x]];
     }while(x!==0);
     return {one:seen.size===N,seq};
   }
   let best=0,val=0;
   for(let mask=0;mask<1<<p;mask++){
     if(!traverse(mask).one)continue;connectedCandidates++;
     let bits=0;for(let x=mask;x;x&=x-1)bits++;
     if(bits>val){best=mask;val=bits;}
   }
   const seq=traverse(best).seq;
   let pairs=new Map();seq.forEach((v,i)=>{if(!pairs.has(v))pairs.set(v,[]);pairs.get(v).push(i);});
   const ints=[...pairs.entries()].map(([name,v])=>{if(v.length!==2)throw Error('visit count');return {name,l:v[0],r:v[1]};});
   for(let i=0;i<ints.length;i++)for(let j=i+1;j<ints.length;j++){
     let a=ints[i],b=ints[j];
     let crosses=(a.l<b.l&&b.l<a.r&&a.r<b.r)||(b.l<a.l&&a.l<b.r&&b.r<a.r);
     if(crosses)throw Error('maximal selection leaves interlacement');
     noncrossingChecks++;
   }
   let kids=new Map(ints.map(o=>[o.name,[]]));
   for(const x of ints){
     let parents=ints.filter(y=>y.l<x.l&&x.r<y.r).sort((a,b)=>(a.r-a.l)-(b.r-b.l));
     if(parents.length)kids.get(parents[0].name).push(x.name);
   }
   let leaves=[...kids].filter(x=>x[1].length===0).length;
   let branches=[...kids].filter(x=>x[1].length>=2).length;
   if(branches>leaves)throw Error('laminar forest branch count');
   let unaryOrLeaf=new Set([...kids].filter(x=>x[1].length<=1).map(x=>x[0]));
   let indeg=new Map([...unaryOrLeaf].map(x=>[x,0]));
   for(let x of unaryOrLeaf)for(let y of kids.get(x))if(unaryOrLeaf.has(y))indeg.set(y,1);
   let chains=[...indeg.values()].filter(x=>x===0).length;
   if(chains>2*leaves)throw Error('chain count');
   chainsChecked++;words++;
 }
 return {words,connectedCandidates,noncrossingChecks,chainsChecked,scope:'abstract matching connectivity and forest counts only; no physical graph census, price proof, or Lean verification'};
}
const receipt=run();if(typeof console!=="undefined")console.log(JSON.stringify(receipt,null,2));
