// Pass 423 controls: exact integer interpolation and two-link topology.
// No repository code or theorem prover used.
function run(){
 let seed=423;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
 const gcd=(a,b)=>b?gcd(b,a%b):a;
 let menuCases=0,checks=0,graphCases=0,linkCases=0,pathCases=0;
 for(let z=0;z<1200;z++){
   const b=2+rand(7),U=b+2+rand(10),j=2*b*U+b+rand(25);
   let menus=[],steps=[];
   for(let i=0;i<j;i++){
      const w=1+rand(b),v=new Set([0,w]);
      for(let k=0;k<2+rand(4);k++)v.add(rand(U+1));
      let arr=[...v];if(arr.reduce(gcd,0)!==1)arr.push(1);
      arr=[...new Set(arr)];menus.push(arr);steps.push(w);
   }
   let groups=Array.from({length:b+1},()=>[]);
   for(let i=0;i<j;i++)groups[steps[i]].push(i);
   const w=groups.findIndex(g=>g.length>=2*U);
   if(w<1)throw Error('pigeonhole');
   let reserve=new Set(groups[w].slice(0,2*U));
   let residues=new Set([0]), bits=1n, usados=0;
   for(let i=0;i<j&&usados<w-1;i++)if(!reserve.has(i)){
     reserve.add(i);usados++;
     let next=new Set();for(const x of residues)for(const v of menus[i])next.add((x+v)%w);
     residues=next;
     let nxt=0n;for(const v of menus[i])nxt|=bits<<BigInt(v);bits=nxt;
   }
   if(residues.size!==w)throw Error('residue growth');
   // Verify exact complete ordinary sum, including all unused menus.
   bits=1n;
   for(const A of menus){let next=0n;for(const a of A)next|=bits<<BigInt(a);bits=next;}
   for(let x=b*U;x<=j;x++){if(((bits>>BigInt(x))&1n)===0n)throw Error('interpolation');checks++;}
   menuCases++;
 }
 // Self-authored small simple graph checks. Generate 2-connected graphs by
 // adding random chords to an n-cycle, enumerate simple paths and cycles.
 for(let trial=0;trial<250;trial++){
   const n=4+rand(4),adj=Array.from({length:n},()=>new Set());
   function add(a,b){if(a!==b){adj[a].add(b);adj[b].add(a);}}
   for(let i=0;i<n;i++)add(i,(i+1)%n);
   for(let i=0;i<n;i++)for(let k=i+2;k<n;k++)if(rand(3)===0)add(i,k);
   // Random induced 2-connected subgraph of the cycle-plus-chord graph:
   // check full graph only; exact circumference from enumeration.
   let cycles=[];
   function walk(start,at,path,set){
     for(const v of adj[at]){
       if(v===start&&path.length>=3&&path[1]<path[path.length-1])cycles.push(path.slice());
       else if(v>start&&!set.has(v)){set.add(v);path.push(v);walk(start,v,path,set);path.pop();set.delete(v);}
     }
   }
   for(let i=0;i<n;i++)walk(i,i,[i],new Set([i]));
   const b=Math.max(...cycles.map(c=>c.length));
   function links(start,C){
     let result=[];
     function dfs(at,p,S){if(C.has(at)){result.push(p.slice());return;}
       for(const v of adj[at])if(!S.has(v)){S.add(v);p.push(v);dfs(v,p,S);p.pop();S.delete(v);}}
     dfs(start,[start],new Set([start]));return result;
   }
   for(let z=0;z<12;z++){
      const C=cycles[rand(cycles.length)],S=new Set(C);
      let a=rand(n),c=rand(n-1);if(c>=a)c++;
      let best=Infinity;
      for(const P of links(a,S))for(const Q of links(c,S)){
         if(P.some(x=>Q.includes(x)))continue;
         best=Math.min(best,P.length+Q.length-2);
      }
      if(best>2*b)throw Error('two short links');
      linkCases++;
   }
   let longest=0;
   function dfs(at,p,S){longest=Math.max(longest,p.length-1);
     for(const v of adj[at])if(!S.has(v)){S.add(v);p.push(v);dfs(v,p,S);p.pop();S.delete(v);}}
   for(let i=0;i<n;i++)dfs(i,[i],new Set([i]));
   if(longest>Math.floor(b/2)*(b-1))throw Error('path bound');
   pathCases++;graphCases++;
 }
 return {menuCases,intervalChecks:checks,graphCases,linkCases,pathCases,scope:'finite arithmetic and small-graph topology controls only; no global conjecture census or Lean proof'};
}
const receipt=run(); if(typeof console!=="undefined")console.log(JSON.stringify(receipt,null,2));
