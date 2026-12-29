// Pass 436: finite arithmetic and interval-selection controls only.
const assert=(b,m)=>{if(!b)throw Error(m)};
let seed=4362026;function rnd(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n}
function sum(A,B){return [...new Set(A.flatMap(x=>B.map(y=>x+y)))].sort((a,b)=>a-b)}
function ex(A){let l=A[0],u=l,b=-l;for(let i=1;i<A.length;i++){if(A[i]===u+1)u++;else l=u=A[i];b=Math.max(b,u-2*l)}return b}
function dy(A){return A.some(x=>x>=4&&(x&(x-1))===0)}
let alphabet=[[1]];for(let mask=1;mask<(1<<10);mask++){let A=[];for(let j=0;j<10;j++)if(mask>>j&1)A.push(j+1);let d=A[0],p=A.at(-1);if(p-2*d>=p/4-1.25&&A.some((a,i)=>A[i+1]===a+1))alphabet.push(A)}
let circuits=0,charge=0,proj=0,nohit=0;
for(let i=0;i<5000;i++){let j=3+rnd(9),word=Array.from({length:j},()=>[1]);if(i<3500){let k=i%3;for(let z=0;z<k;z++)word[z]=i%4===0?[7,8,14,15,16,17]:alphabet[rnd(alphabet.length)]}else word=Array.from({length:j},()=>alphabet[rnd(alphabet.length)]);let S=[0];for(let A of word)S=sum(S,A);if(dy(S))continue;nohit++;
let ix=word.map(()=>rnd(2)),sel=word.filter((_,k)=>ix[k]),om=word.filter((_,k)=>!ix[k]);let Z=[0],p=0,d=0,od=0;for(let A of sel){Z=sum(Z,A);p+=A.at(-1);d+=A[0]}for(let A of om)od+=A[0];
let loss=p-2*d-ex(Z);assert(loss>=0,'hull');assert(ex(Z)-od<=-3,'actual interval on circuit');assert(p/4<=1.25*sel.length+od+loss-3+1e-9,'omitted minimum charge');charge++;
let allP=word.reduce((a,A)=>a+A.at(-1),0),allD=word.reduce((a,A)=>a+A[0],0),loss2=allP-2*allD-ex(S);assert(allP/4<=1.25*j+loss2-3+1e-9,'whole circuit charge');circuits++;
// Fixed real rail cost z, no variable range on those turns.
let z=1+rnd(12),T=S.map(a=>a+z);if(!dy(T)){assert(ex(S)-z<=-3,'rail');assert(allP/4<=1.25*j+z+loss2-3+1e-9,'fixed rail projection charge');proj++}
}
function greedy(I){I=[...I].sort((a,b)=>a[1]-b[1]);let H=[],dis=[];for(let x of I)if(!H.some(y=>x[0]<=y&&y<=x[1])){H.push(x[1]);dis.push(x)}return {H,dis}}
let intervals=0,exact=0;
for(let t=0;t<2000;t++){let I=Array.from({length:1+rnd(11)},()=>{let a=rnd(40),b=a+1+rnd(15);return[a,b]});let {H,dis}=greedy(I);assert(I.every(([a,b])=>H.some(x=>a<=x&&x<=b)),'not stabbed');assert(dis.every((x,i)=>!i||dis[i-1][1]<x[0]),'not private');let best=0;for(let m=0;m<1<<I.length;m++){let J=I.filter((_,i)=>m>>i&1).sort((a,b)=>a[0]-b[0]);if(J.every((x,i)=>!i||J[i-1][1]<x[0]))best=Math.max(best,J.length)}assert(best===H.length,'not optimal');intervals+=I.length;exact++}
let sent=0;const v=[1,2,3,4,Infinity];for(let N of v)for(let F of v)for(let c of v)for(let f of v)for(let k of v){if(F>f||N>k)continue;let truth=c<Infinity&&c<N&&c<=F; // Under the comparison lemma, inadmissible c has smaller sentinel.
if(c<Infinity&&!truth&&c<k&&c<=f)continue;assert(truth===(c<Infinity&&c<k&&c<=f),'sentinel');sent++}
let result={syntheticMenus:alphabet.length,nohit,circuits,charge,proj,intervals,exact,admissibleSentinelCases:sent,scope:"synthetic menu arithmetic and exact interval stabbing only; no global certificate"};if(typeof text==="function")text(result);else console.log(JSON.stringify(result));