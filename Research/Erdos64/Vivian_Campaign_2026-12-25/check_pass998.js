// Pass 998: compatibility matching and route spread accounting.
const assert=(x,s)=>{if(!x)throw Error(s)};
const bit=i=>1<<i;
function con(n,E,D=[]){let d=new Set(D),V=Array.from({length:n},(_,i)=>i).filter(x=>!d.has(x));if(!V.length)return true;let seen=new Set([V[0]]),Q=[V[0]];for(let i=0;i<Q.length;i++)for(const [a,b] of E){let w=a===Q[i]?b:b===Q[i]?a:-1;if(w>=0&&!d.has(w)&&!seen.has(w)){seen.add(w);Q.push(w)}}return seen.size===V.length}
function routes(n,E){let A=Array.from({length:n},()=>[]);E.forEach(([a,b],i)=>{if(i){A[a].push([b,i]);A[b].push([a,i])}});let P=[];function f(v,S,M){if(v===1){P.push(M);return}for(let [w,e] of A[v])if(!(S&bit(w)))f(w,S|bit(w),M|bit(e))}f(0,1,0);return P}
let cases=0,conflicts=0,rich=0;
for(let n of [5,6]){let ee=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)ee.push([a,b]);for(let mask=1;mask<(1<<ee.length);mask+=2){let E=ee.filter((_,i)=>mask&bit(i));if(E.filter(e=>e.includes(0)).length!==3||E.filter(e=>e.includes(1)).length!==3)continue;let good=true;for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(!con(n,E,[a,b]))good=false;if(!good)continue;let P=routes(n,E),N=E.length-1,C=Array.from({length:N+1},()=>[]);cases++;
 for(let i=1;i<=N;i++)for(let j=i+1;j<=N;j++)if(!P.some(p=>(p&bit(i))&&(p&bit(j)))){C[i].push(j);C[j].push(i);conflicts++}
 assert(C.every(a=>a.length<=1),'incompatibility matching');
 for(let B=1;B<(1<<N);B++){let R=Array.from({length:N},(_,i)=>i+1).filter(i=>B&bit(i-1));if(R.length>=3){for(let g=1;g<=N;g++)assert(R.some(e=>e!==g&&!C[g].includes(e)),'compatible rich peer');rich++}}
}}
console.log('Rigid skeleton fixtures '+cases+'; incompatible edges '+conflicts+'; rich-list coverage tests '+rich);
let route=0;for(let W=1;W<=20;W++)for(let n=W;n<=100;n++)for(let a=1;a<=30;a++){let S=Array.from({length:n},(_,i)=>1+(i*a)%50).sort((x,y)=>x-y),sum=S.reduce((x,y)=>x+y,0),rest=S.slice(W).reduce((x,y)=>x+y,0);assert(rest*n>=sum*(n-W),'smallest-spread budget');if(n>=2*W)assert(sum<=2*rest,'twofold sum cap');route++}console.log('Route spread accounting checks '+route);assert(cases&&conflicts&&rich&&route,'nonvacuity');console.log('All controls passed. Not true minima.');
