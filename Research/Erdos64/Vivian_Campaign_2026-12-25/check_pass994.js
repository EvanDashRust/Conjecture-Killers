// Pass 994: minimum-flank descent and incompatible huge-slot arithmetic.
// Synthetic weighted physical-route menus, not true minimum graphs.
const assert=(x,s)=>{if(!x)throw Error(s)};
const bit=i=>1<<i;
function con(n,E,del=[]){let D=new Set(del),S=[...Array(n).keys()].filter(i=>!D.has(i));if(!S.length)return true;let V=new Set([S[0]]),Q=[S[0]];for(let k=0;k<Q.length;k++)for(const [a,b] of E){let w=a===Q[k]?b:b===Q[k]?a:-1;if(w>=0&&!D.has(w)&&!V.has(w)){V.add(w);Q.push(w)}}return S.every(v=>V.has(v))}
function routes(n,E){let A=Array.from({length:n},()=>[]);E.forEach(([a,b],i)=>{if(a===0&&b===1)return;A[a].push([b,i]);A[b].push([a,i])});let P=[];function f(v,S,M){if(v===1){P.push(M);return}for(const [w,e] of A[v])if(!(S&bit(w)))f(w,S|bit(w),M|bit(e))}f(0,1,0);return P}
let cases=0,pairs=0,triples=0,routeChecks=0;
const n=5,ee=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)ee.push([i,j]);for(let mask=1;mask<(1<<ee.length);mask+=2){let E=ee.filter((_,i)=>mask&bit(i));if(E.filter(e=>e.includes(0)).length!==3||E.filter(e=>e.includes(1)).length!==3)continue;let good=true;for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(!con(n,E,[a,b]))good=false;if(!good)continue;cases++;let P=routes(n,E);
 for(let i=1;i<E.length;i++)for(let j=i+1;j<E.length;j++)if(!P.some(p=>(p&bit(i))&&(p&bit(j)))){pairs++;assert(!con(n,E.filter((_,k)=>k!==0&&k!==i&&k!==j)),'3-edge cut');assert(P.every(p=>Boolean(p&bit(i))!==Boolean(p&bit(j))),'crossing route');for(let k=j+1;k<E.length;k++){triples++;assert(P.some(p=>(p&bit(i))&&(p&bit(k)))||P.some(p=>(p&bit(j))&&(p&bit(k))),'no 3 incompatible slots')}}
 routeChecks+=P.length;
}
console.log('Five-site rigid skeleton fixtures '+cases+'; incompatible pairs '+pairs+'; route checks '+routeChecks+'; third-slot checks '+triples);
// Fixed budget: a route at b <= A-kappa selects only nonrich children
// in a minimum-order rich occurrence; W0 bounded unit choices violate top.
let budgets=0;for(let W=1;W<=10;W++)for(let K=3;K<=30;K++)for(let a=10;a<=100;a+=10)for(let kappa=0;kappa<a;kappa+=5){let q=a+W*K+1;assert(kappa+(a-kappa)+W*K<q,'early interval safe upper');let J=(W-1)*K+W;for(let k=0;k<W;k++)assert(k*K+k+1<=J+1,'bounded chain price');budgets++}
console.log('Fixed-budget arithmetic checks '+budgets);assert(cases&&pairs&&budgets,'nonvacuous');console.log('All controls passed. No skeleton fixture represents a true minimum.');
