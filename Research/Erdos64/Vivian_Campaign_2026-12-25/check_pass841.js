// Pass841: local exact block spectra, parity and integer flux bookkeeping.
// Synthetic controls do not assert a minimum graph.
const ck=(x,s)=>{if(!x)throw Error(s)},pow=x=>x>=2&&(x&(x-1))===0;
let gapTests=0,tieTests=0,mateTests=0,periodTests=0,fluxTests=0;
let odd=[1,3,5,9,17,33,65,129,257];
for(let a of odd)for(let b of odd){let s=a+b;for(let t=0;t<=s/2;t++){let hit=false;for(let d=2;d<=3*s/2+t-1;d*=2)if(d>=s/2+t+1)hit=true;ck(t>=s/2||hit,"odd gap");if(t===s/2){ck(hit!==pow(s),"tie test");if(!hit)ck([[1,1],[1,3],[3,1],[3,5],[5,3]].some(x=>x[0]===a&&x[1]===b),"allowed pair");tieTests++;}gapTests++}}
for(let p of [1,2,4,8,16,32,64,128])for(let q of [1,2,4,8,16,32,64,128])if(p!==q){let n=p+q;for(let j=0;j<n;j++){let ok=false;for(let k=0;k<n;k++)if(pow(2*(j+k+1))){ok=true;break;}ck(ok,"same-block mate");mateTests++}}
let Epatterns=new Set();
function periods(a,sum){if(sum===8){let c=[0];for(let i=1;i<a.length;i++)c.push(c.at(-1)+a[i-1]+a[i]);let T=16;ck(c.at(-1)+a.at(-1)+a[0]===T,"center period");let E=new Set([...Array(T).keys()]),L=new Set(),R=new Set();for(let i=0;i<a.length;i++){let x=c[i],k=a[i];for(let j=-(k-1)/2;j<=(k-1)/2;j++)E.delete((x+j+T)%T);for(let j=0;j<k;j++){L.add((x-1-j+T)%T);R.add((x+j)%T)}}ck(E.size===8&&L.size===8&&R.size===8&&[...L].every(x=>!R.has(x)),"tiling");
let J=[...E].reduce((s,x)=>s+x,0);ck((2*J)%T===0,"first moment residue");let d=Array.from({length:T},(_,i)=>2*Number(E.has(i))-1),prefix=0,sumPrefix=0;for(let i=1;i<T;i++){prefix+=d[i];sumPrefix+=prefix}ck((sumPrefix%T+T)%T===T/2,"half integer flux");periodTests++;Epatterns.add([...E].sort((a,b)=>a-b).join(","));return}
for(let x of [1,3,5])if(sum+x<=8)periods([...a,x],sum+x)}
periods([],0);
// The congruence only required tile geometry, so every composition into odd sizes is eligible in controls.
for(let label of Epatterns){let E=new Set(label.split(",").map(Number)),T=16,D=64;
 function inE(x){return E.has((x%T+T)%T)}
 function q(x){return [1,2,4,8][(x%4+4)%4]}
 function L(k){let n=0;for(let x=k+1;x<=k+8;x++)if(inE(x)&&x-q(x)<=k)n++;return n}
 function R(k){let n=0;for(let x=k-7;x<=k;x++)if(inE(x)&&x+q(x)>k)n++;return n}
 function dest(k,sgn){let n=0;for(let x=k-8;x<=k+8;x++)if(inE(x)&&x+sgn*q(x)===k)n++;return n}
 let sumL=0,sumR=0;for(let k=0;k<T;k++){sumL+=L(k);sumR+=R(k);let d=R(k+D)-L(k)-R(k-1+D)+L(k-1);ck(d===2*Number(inE(k))-dest(k,-1)-dest(k+D,1),"flux identity");fluxTests++}
 ck(sumL===sumR,"symmetric mean flux");
}
// Exact finite turn-endpoint pair exclusion in a short sequence of complete/singleton blocks.
let blockTypes=[{n:1,a:[1]},{n:1,a:[2]},{n:1,a:[4]},{n:1,a:[8]},...[3,5,6,9,10,12].map(n=>({n,a:Array.from({length:n},(_,i)=>n+2*i)}))];
let nodes=0,max=0,example=[];
function dfs(blocks,t,L,R){nodes++;if(t>max){max=t;example=blocks.map(b=>[b.n,b.a[0]])}if(t>=20)return;for(let B of blockTypes){let l=B.a.map(x=>2*(t+B.n-1)-x),r=B.a.map(x=>2*t+x);let ok=true;for(let x of r)for(let y of L)if(pow(x-y)){ok=false;break}if(!ok)continue;ck(l.every(x=>!L.includes(x))&&r.every(x=>!R.includes(x)),"endpoint uniqueness");dfs([...blocks,B],t+B.n,[...L,...l],[...R,...r]);}}
dfs([],0,[],[]);
console.log(JSON.stringify({gapTests,tieTests,mateTests,periodTests,Epatterns:Epatterns.size,fluxTests,nodes,max,example}));
