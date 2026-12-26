// Exterior algebra over GF2: squarefree monomial masks, XOR coefficients.
let seed=194;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function xor(S,x){if(S.has(x))S.delete(x);else S.add(x)}
function mul(A,B){let C=new Set;for(let a of A)for(let b of B)if(!(a&b))xor(C,a|b);return C}
function poly(V,q){let S=new Set;function visit(i,k,m){if(k===q){S.add(m);return}for(let j=i;j<=V.length-q+k;j++)visit(j+1,k+1,m|(1<<V[j]))}visit(0,0,0);return S}
function lin(m){let a=new Set;for(let i=0;m;i++)if(m&(1<<i)){a.add(1<<i);m^=1<<i}return a}
function prod(F){let A=new Set([0]);for(let p of F)A=mul(A,p);return A}
function rank(rows){let basis=Array(32).fill(0),r=0;for(let x of rows){while(x){let i=31-Math.clz32(x);if(basis[i])x^=basis[i];else{basis[i]=x;r++;break}}}return r}
function vector(V){return V.reduce((a,i)=>a|(1<<i),0)}
function sample(r,k){let A=Array.from({length:r},(_,i)=>i);for(let i=0;i<k;i++){let j=i+rnd(r-i);[A[i],A[j]]=[A[j],A[i]]}return A.slice(0,k)}
let stats={decompositions:0,systems:0,rankChecks:0,assignmentParity:0,triangleCases:0,triangleRankChecks:0,twoDimensionalChecks:0,oneSidedArithmetic:0};
for(let e=4;e<=12;e++)for(let touch of [1,2]){let V=Array.from({length:e-touch},(_,i)=>i),q=e-2,F=poly(V,q),G;if(touch===2)G=prod(V.map(i=>lin(1<<i)));else G=prod(V.slice(0,-1).map(i=>lin((1<<i)|(1<<V.at(-1)))));if(F.size!==G.size||[...F].some(m=>!G.has(m)))throw Error("decomposition");stats.decompositions++}
for(let z=0;z<2500;z++){let groups=Array.from({length:rnd(3)},()=>({e:4+rnd(3),touch:rnd(3)})),linCount=rnd(4),r=2+linCount+groups.reduce((a,g)=>a+g.e-2,0);if(r>12||groups.some(g=>g.e-g.touch>r))continue;
let fixed=[],untreated=[],factors=[],quota=[];for(let j=0;j<linCount;j++){let V=sample(r,1+rnd(Math.min(3,r)));fixed.push(vector(V));factors.push(poly(V,1));quota.push({V,q:1})}
for(let g of groups){let V=sample(r,g.e-g.touch),q=g.e-2,P=poly(V,q);factors.push(P);quota.push({V,q});if(g.touch===2)fixed.push(...V.map(i=>1<<i));else if(g.touch===1)fixed.push(...V.slice(0,-1).map(i=>(1<<i)|(1<<V.at(-1))));else untreated.push(q)}
let A=prod(factors),D=2+untreated.reduce((a,b)=>a+b,0),d=3+rnd(7),W=Array.from({length:d},()=>vector(sample(r,rnd(Math.min(2,r))+1))),all=(1<<r)-1,M=Array(d).fill(0),parity=(a,b)=>mul(mul(A,lin(a)),lin(b)).has(all)?1:0;
for(let i=0;i<d;i++)for(let j=i+1;j<d;j++)if(parity(W[i],W[j])){M[i]|=1<<j;M[j]|=1<<i}
if(rank(M)>D)throw Error("rank upper");if(A.size&&rank(fixed)!==fixed.length)throw Error("fixed dependence");stats.rankChecks++;stats.systems++;
if(r<=10){let S=[...quota,{V:Array.from({length:r},(_,i)=>i).filter(i=>(W[0]&(1<<i))),q:1},{V:Array.from({length:r},(_,i)=>i).filter(i=>(W[1]&(1<<i))),q:1}];let literal=0;function visit(j,m){if(j===S.length){if(m===all)literal^=1;return}for(let q of poly(S[j].V,S[j].q))if(!(q&m))visit(j+1,m|q)}visit(0,0);if(literal!==((M[0]>>1)&1))throw Error("assignment parity");stats.assignmentParity++}
let tri=true;for(let i=0;i<d;i++)for(let j=i+1;j<d;j++)for(let k=j+1;k<d;k++)if(((M[i]>>j)^(M[i]>>k)^(M[j]>>k))%2!==1)tri=false;if(tri){stats.triangleCases++;if(rank(M)<d-2||d>D+2)throw Error("triangle bound")}}
for(let d=3;d<=15;d++)for(let x=0;x<(1<<d);x++){let M=Array(d).fill(0);for(let i=0;i<d;i++)for(let j=i+1;j<d;j++)if(1^((x>>i)&1)^((x>>j)&1)){M[i]|=1<<j;M[j]|=1<<i}if(rank(M)<d-2)throw Error("triangle lower");stats.triangleRankChecks++}
for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(let c=0;c<4;c++)for(let d=0;d<4;d++){let W=[a,b,c,d],det=(u,v)=>((u&1)*(v>>1))^((v&1)*(u>>1)),ok=true;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)for(let k=j+1;k<4;k++)if((det(W[i],W[j])^det(W[i],W[k])^det(W[j],W[k]))!==1)ok=false;if(ok!== (new Set(W).size===4))throw Error("four vectors");stats.twoDimensionalChecks++}
// One-sided high rows all degree four, b=3 equality, numeric constraints.
for(let u=5;u<=100;u++)for(let h=0;h<=2;h++){let v=u+h,dU=4-2*h,M=u+v;let packing=1+dU+v+0.75*h<=16,clean=u-4*h-dU>=0&&3*(u-4*h-dU)>=v-h;if(M>=24&&packing&&clean)throw Error("one-sided numeric");stats.oneSidedArithmetic++}
console.log(JSON.stringify(stats,null,2));