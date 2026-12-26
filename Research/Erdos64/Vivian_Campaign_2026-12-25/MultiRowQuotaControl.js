// Multi-row triangle products and quotient-injection arithmetic.
let seed=19442;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function xor(S,x){if(S.has(x))S.delete(x);else S.add(x)}
function mul(A,B){let C=new Set;for(let a of A)for(let b of B)if(!(a&b))xor(C,a|b);return C}
function lin(m){let a=new Set;for(let i=0;m;i++)if(m&(1<<i)){a.add(1<<i);m^=1<<i}return a}
function tri(W){let P=[];for(let a=0;a<W.length;a++)for(let b=a+1;b<W.length;b++)for(let c=b+1;c<W.length;c++)P.push([a,b,c]);return P}
function choose(A,k,i=0,S=[],out=[]){if(S.length===k){out.push(S);return out}for(let j=i;j<=A.length-k+S.length;j++)choose(A,k,j+1,[...S,A[j]],out);return out}
function sums(W){let S=[0],total=1;for(let g of W){total*=g.length;let Q=[];for(let a of S)for(let b of g)Q.push(a^b);S=Q}return {unique:new Set(S).size,total}}
function test(D,W,F,stats){let k=W.length,full=(1<<D)-1,checks=0,good=true;function rec(i,P){if(!good)return;if(i===k){checks++;if(!P.has(full))good=false;return}for(let [a,b,c] of tri(W[i])){let V=W[i],Q=mul(lin(V[a]^V[c]),lin(V[b]^V[c]));rec(i+1,mul(P,Q));if(!good)return}}rec(0,F);stats.systems++;stats.combinations+=checks;if(good){stats.satisfying++;let x=sums(W);if(x.unique!==x.total||x.total>2**D)throw Error("injectivity");stats.sums+=x.total;if(D===2*k&&W.every(a=>a.length>=4)&&x.total!==2**D)throw Error("tiling")}}
let stats={systems:0,combinations:0,satisfying:0,sums:0,knownTilings:0,quotaB3Cases:0};
for(let k=1;k<=4;k++)for(let z=0;z<50;z++){let D=2*k,W=Array.from({length:k},(_,j)=>[0,1<<(2*j),1<<(2*j+1),3<<(2*j)]); // invertible coordinate shears and independent translations
for(let j=0;j<30;j++){let a=rnd(D),b=rnd(D);if(a!==b)W=W.map(g=>g.map(x=>x&(1<<a)?x^(1<<b):x))}W=W.map(g=>{let t=rnd(1<<D);return g.map(x=>x^t)});test(D,W,new Set([0]),stats);stats.knownTilings++}
for(let z=0;z<1500;z++){let k=1+rnd(3),D=2*k+rnd(4),W=Array.from({length:k},()=>Array.from({length:4+rnd(3)},()=>rnd(1<<D))),extra=D-2*k;let F=new Set();for(let U of choose(Array.from({length:D},(_,i)=>i),extra))if(rnd(3))F.add(U.reduce((x,j)=>x|(1<<j),0));test(D,W,F,stats)}
// Packing arithmetic with both high counts at most two and all high degrees four.
for(let u=1;u<=130;u++)for(let hU=1;hU<=2;hU++)for(let hV=1;hV<=2;hV++){let delta=hV-hU,v=u+delta,dU=4-2*delta,dV=4+2*delta,M=u+v;let pass=1+dU+3*hU+v+0.75*hV<=16*2**hU&&1+dV+3*hV+u+0.75*hU<=16*2**hV;
if(pass){let cap=hU===1&&hV===1?46:hU===2&&hV===2?102:47;if(M>cap)throw Error("order arithmetic")}stats.quotaB3Cases++}
console.log(JSON.stringify(stats,null,2));