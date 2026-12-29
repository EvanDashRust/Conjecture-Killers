// Pass 432 serial addendum: arithmetic-only synthetic controls.
const assert=(x,m)=>{if(!x)throw Error(m)};
function sum(A,B){return [...new Set(A.flatMap(a=>B.map(b=>a+b)))].sort((a,b)=>a-b)}
function interval(A){let l=A[0],u=l,bl=l,bu=u;for(let i=1;i<A.length;i++){if(A[i]===u+1)u++;else{l=A[i];u=l}if(u-2*l>bu-2*bl){bl=l;bu=u}}return {l:bl,u:bu,E:bu-2*bl}}
function dy(A){return A.some(a=>a>=4&&(a&(a-1))===0)}
function rng(n){s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)%n}let s=20261229;
let ap=0;for(let L=3;L<10000;L++){let D=4;while(D<L)D*=2;assert(D<=2*L-2,'next power');ap++}
const menus=[];for(let mask=1;mask<(1<<12);mask++){let A=[];for(let i=0;i<12;i++)if(mask>>i&1)A.push(i+1);let d=A[0],b=A.at(-1);if(b-2*d<3||!A.some((a,i)=>A[i+1]===a+1))continue;menus.push({A,b,...interval(A)})}
let exact=0,forced=0,remaining=0;for(let it=0;it<4500;it++){let J=3+rng(10),bad=menus.filter(x=>x.E<=0&&x.b<=J),good=menus.filter(x=>x.E>=1);if(!bad.length||!good.length)continue;let r=Math.max(1,J-2),K=Math.ceil((r*(J+1)-1)/2),k=rng(Math.min(K+3,26)),g=rng(7);if(!k&&!g)continue;let word=Array.from({length:k},()=>bad[rng(bad.length)]).concat(Array.from({length:g},()=>good[rng(good.length)]));let c=k+g+(k+g===1?1:rng(2));let A=[c];for(let x of word)A=sum(A,x.A);let hit=dy(A),E=word.reduce((a,x)=>a+x.E,0);if(!hit)assert(E<=c-3,'sum excess');let goodWidth=word.slice(k).reduce((a,x)=>a+x.l+1,0),bills=word.slice(0,k).map(x=>x.b).sort((a,b)=>a-b);let tighter=k>=r&&2*k>=r+bills.slice(0,r).reduce((a,b)=>a+b,0)-1;
if(!k||goodWidth>=r||k>=K||tighter){assert(hit,'serial force');forced++}else remaining++;exact++}
let A=Array.from({length:9},(_,i)=>7+i).concat(17);assert(interval(A).E===1,'example V not W');let B=[0],example=0;for(let k=1;k<=100;k++){B=sum(B,A);for(let c=k;c<=k+1;c++){if(k===1&&c===1)continue;assert(dy(B.map(x=>x+c)),'example safe');example++}}
const result={nextDyadicCases:ap,syntheticMenus:menus.length,exactWordChecks:exact,forced,remaining,benignExampleChecks:example,scope:"synthetic menu arithmetic only; no actual graph census"};
if(typeof text==="function")text(result);else console.log(JSON.stringify(result));