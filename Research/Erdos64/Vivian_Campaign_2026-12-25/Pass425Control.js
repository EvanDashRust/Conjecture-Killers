// Pass 425 controls: local long-ear caps, closure disjointness, nested snakes.
// Pure finite topology tests, not actual dyadic-free graph constructions.
function run(){
 let seed=425; function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
 let capCases=0,closureCases=0,snakeCases=0,tailCases=0;
 function checkPaths(paths,ends){
   let all=new Set();
   for(let i=0;i<paths.length;i++){
     let P=paths[i], [a,b]=ends[i];
     if(P[0]!==a||P[P.length-1]!==b)throw Error('endpoint');
     for(let v of P){if(all.has(v))throw Error('repeated vertex');all.add(v);}
   }
 }
 for(let z=0;z<5000;z++){
   let n=16+rand(24),a=2+rand(n-4),b=2+rand(n-4),d=2+rand(12);
   let A=Array.from({length:n},(_,i)=>i),B=A.map(i=>n+i);
   let E=[A[a],...Array.from({length:d-1},(_,i)=>2*n+i),B[b]];
   let left=[...A.slice(0,a),...E,...B.slice(0,b).reverse()];
   let right=[...B.slice(b+1).reverse(),...E.slice().reverse(),...A.slice(a+1)];
   checkPaths([left,[A[n-1],B[n-1]]],[[A[0],B[0]],[A[n-1],B[n-1]]]);
   checkPaths([[A[0],B[0]],right],[[A[0],B[0]],[B[n-1],A[n-1]]]);
   // local cycles by left cap rung and right cap rung
   let cycleL=left,cycleR=right;
   if(new Set(cycleL).size!==cycleL.length||new Set(cycleR).size!==cycleR.length)throw Error('closure not simple');
   capCases+=2;closureCases+=2;
 }
 for(let z=0;z<4000;z++){
   let k=2+rand(18),N=32*k,A=Array.from({length:N},(_,i)=>i),B=A.map(i=>N+i),next=2*N;
   let ears=[],rungs=[];
   for(let i=0;i<k;i++){
     let a=32*i+8+rand(8),b=32*i+8+rand(8),d=2+rand(10);
     let P=[A[a],...Array.from({length:d-1},()=>next++),B[b]];
     ears.push({a,b,P});rungs.push(32*i+24);
   }
   // Alternate over each ear, and also one designated rung in every gap.
   let rail=A,pos=0,path=[rail[pos]],used=0,heavy=0;
   function advance(to){if(to<pos)throw Error('nonmonotone');for(let j=pos+1;j<=to;j++)path.push(rail[j]);pos=to;}
   for(let i=0;i<ears.length;i++){
      let {a,b,P}=ears[i];let onA=rail===A;
      advance(onA?a:b);let Q=onA?P:P.slice().reverse();
      path.push(...Q.slice(1));rail=onA?B:A;pos=onA?b:a;used++;
      if(i+1<ears.length){advance(rungs[i]);rail=rail===A?B:A;path.push(rail[pos]);heavy++;}
   }
   checkPaths([path],[[A[0],path[path.length-1]]]);
   if(used!==k||heavy!==k-1)throw Error('snake counts');
   snakeCases++;
 }
 // Tail integration inequality for arbitrary lengths with N(x)<=min(k,C/x^2).
 for(let z=0;z<4000;z++){
    let k=1+rand(100),C=100+rand(100000);
    const d=Array.from({length:k},(_,i)=>Math.floor(Math.sqrt(C/(i+1))));
    const sum=d.reduce((a,b)=>a+b,0);
    if(sum>2*Math.sqrt(C*k)+1e-8)throw Error('tail integral');
    tailCases++;
 }
 return {capCases,closureCases,snakeCases,tailCases,scope:'finite local topology and numerical tail controls; not physical dyadic-free fixtures or Lean verification'};
}
const receipt=run(); if(typeof console!=="undefined")console.log(JSON.stringify(receipt,null,2));
