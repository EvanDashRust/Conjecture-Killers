// Horizontal layer obstruction: actual edge/path formulas and maximal
// arm-triple clearing. Synthetic cross edges may produce dyadic cycles.
let seed=593277;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}function ck(x,m){if(!x)throw Error(m);}
let tests=1000,patterns=0,squares=0,closed=0,links=0,cleared=0,finalChecks=0;
for(let t=0;t<tests;t++){
 let h=1+rnd(7),f=5+rnd(24),d=2**(2+rnd(3)),owners=Array.from({length:f},()=>rnd(h)),n=h+f*d,A=Array.from({length:n},()=>new Set());
 function v(a,i){return i===0?owners[a]:h+a*d+i-1;}
 function add(a,b){if(a!==b){A[a].add(b);A[b].add(a);}}
 for(let a=0;a<f;a++)for(let i=1;i<=d;i++)add(v(a,i-1),v(a,i));
 for(let i=1;i<d;i++)for(let z=0;z<2*f;z++)if(rnd(4)===0){let a=rnd(f),b=rnd(f);add(v(a,i),v(b,i));}
 function checkPath(p,cycle=false){ck(new Set(p).size===p.length,"repeat");for(let i=1;i<p.length;i++)ck(A[p[i-1]].has(p[i]),"nonedge");if(cycle)ck(A[p.at(-1)].has(p[0]),"not cycle");}
 let active=new Set(Array.from({length:f},(_,i)=>i));
 for(let j=3;j<d;j=2*j+1){
  const i=j-1,triples=[];
  for(let B of active)for(let a of active)if(a!==B&&A[v(B,i)].has(v(a,i)))for(let c of active)if(c!==B&&A[v(B,j)].has(v(c,j))){
   patterns++;
   if(a===c){checkPath([v(a,i),v(B,i),v(B,j),v(a,j)],true);squares++;continue;}
   let p=[owners[a],...Array.from({length:i},(_,z)=>v(a,z+1)),v(B,i),v(B,j),...Array.from({length:j},(_,z)=>v(c,j-z)),owners[c]];
   ck(p.length-1===2*j+2,"price");if(owners[a]===owners[c]){checkPath(p.slice(0,-1),true);closed++;}else{checkPath(p);}
   triples.push([a,B,c,p]);links++;
  }
  // In a dyadic-free host squares/same-hub cases never occur. For topology
  // control nevertheless clear all witness triples and 2-arm square pairs.
  let used=new Set();
  for(let [a,b,c] of triples)if(![a,b,c].some(x=>used.has(x)))[a,b,c].forEach(x=>used.add(x));
  for(let B of active)for(let a of active)if(a!==B&&A[v(B,i)].has(v(a,i))&&A[v(B,j)].has(v(a,j))&&!used.has(B)&&!used.has(a)){used.add(B);used.add(a);}
  for(let a of used)active.delete(a);cleared+=used.size;
 }
 for(let j=3;j<d;j=2*j+1)for(let B of active){
  let left=[...active].some(a=>a!==B&&A[v(B,j-1)].has(v(a,j-1))),right=[...active].some(a=>a!==B&&A[v(B,j)].has(v(a,j)));
  ck(!(left&&right),"uncleared pattern");finalChecks++;
 }
}
console.log(JSON.stringify({tests,patterns,squares,closed,links,cleared,finalChecks}));
