// Pass 493: residue flipping, bounded positive-difference packets, actual interval
// extension, and variable-offset regular-child/entropy identities. No graph realization claim.
const assert=(p,m)=>{if(!p)throw Error(m)};
const mod=(x,n)=>((x%n)+n)%n,gcd=(a,b)=>b?gcd(b,a%b):a;
let seed=493;function rand(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n}
let residueChecks=0,bankCases=0;
for(let trial=0;trial<10000;trial++){let n=2+rand(60),A=[];for(let i=0;i<n;i++){let phi=2*rand(2),type=rand(2),p=2**(1+rand(7)),prices=type?[2**(2+rand(7))-1,2**(2+rand(7))+1]:[p];let group=type?2:mod(p+phi,4)/2;A.push({phi,prices,group})}let G=[0,1,2].map(g=>A.filter(x=>x.group===g)).sort((a,b)=>b.length-a.length)[0];assert(G.length>=Math.ceil(n/3),"alignment thinning");for(let i=0;i<G.length;i++)for(let j=i+1;j<G.length;j++){let a=G[i],b=G[j];assert(a.prices.some(x=>b.prices.some(y=>mod(b.phi-a.phi+x+y,4)===0)),"actual residue flip");residueChecks++}bankCases++}
// If gcd(S)=1, nonnegative BFS on residues mod min S uses <=min S-1 additions;
// its positive sum=1+q min S; both subsets fit when B copies of every generator available.
let packetCases=0,maxCopies=0;
function packet(S,B){let a=S[0];if(a===1){maxCopies=Math.max(maxCopies,1);return}let prev=Array(a).fill(-1),generator=Array(a).fill(-1),queue=[0];prev[0]=0;for(let j=0;j<queue.length&&prev[1]===-1;j++)for(let s of S){let y=(queue[j]+s)%a;if(prev[y]===-1){prev[y]=queue[j];generator[y]=s;queue.push(y)}}assert(prev[1]!==-1,"gcd residue generation");let count=Array(B+1).fill(0),u=0,y=1;while(y!==0){const s=generator[y];count[s]++;u+=s;y=prev[y]}assert(u%a===1&&u>1&&u<=(a-1)*B,"positive residue witness");let q=(u-1)/a;assert(q>=0&&q<=B,"matching minimum copies");assert(count[a]===0&&count.every(c=>c<=B)&&u-q*a===1,"two disjoint subsets differ one");maxCopies=Math.max(maxCopies,q,...count)}
for(let B=1;B<=11;B++)for(let mask=1;mask<1<<B;mask++){let S=Array.from({length:B},(_,i)=>i+1).filter((x,i)=>mask&(1<<i));if(S.reduce(gcd)===1){packet(S,B);packetCases++}}
for(let t=0;t<12000;t++){let B=2+rand(150),S=[...new Set(Array.from({length:2+rand(15)},()=>1+rand(B)))].sort((a,b)=>a-b);if(S.reduce(gcd)===1){packet(S,B);packetCases++}}
// Actual integer-sum identities under normalization and extension by all unused extreme choices.
const sum=(A,B)=>new Set([...A].flatMap(a=>[...B].map(b=>a+b)));
const signed=A=>new Set([...sum(sum(A,A),A)].flatMap(x=>[...A].map(y=>x-y)));
let activationCases=0,extensionChecks=0,gcdChecks=0;
for(let t=0;t<5000;t++){let H=2+rand(15),A=new Set([0,1+rand(H),H]),B=new Set([0,1+rand(H),H]),AB=sum(A,B),sa=signed(A),sb=signed(B);assert(signed(AB).size===sum(sa,sb).size&&[...signed(AB)].every(x=>sum(sa,sb).has(x)),"signed sum identity");let g=A=>[...A].reduce(gcd);assert(g(AB)===gcd(g(A),g(B)),"ordinary sum gcd");gcdChecks++;let l=rand(20),u=l+H+rand(H),P=new Set(Array.from({length:u-l+1},(_,i)=>l+i));let width=1+rand(H),D=new Set([0,width]);let E=sum(P,D);for(let j=l;j<=u+width;j++){assert(E.has(j),"extremes extend full interval");extensionChecks++}activationCases++}
// Check constant margins and child geometry in variable-offset entropy selection.
let regularChecks=0,entropyChecks=0;
for(let t=0;t<30000;t++){let density=1/(1+rand(512)),b=Math.ceil(Math.log2(4096/density)),C=1+rand(64),D=2**b*2**Math.ceil(Math.log2(C))*(rand(2)?2:1),s=D/2**b,N=D-C;assert(s>=C&&N>=D/2,"scale cutoff");let source=rand(14*2**b),target=source+Math.floor(N/s)-1;assert(target>source&&target<16*2**b,"child indices");let l=source*s+rand(s),r=target*s+rand(s),d=r-l;assert(d>N-3*s&&d<=N,"target child geometry");let c=rand(C+1);assert(D-d-c>=0&&D-d-c<=4*s,"bounded variable correction");let completeCells=target-source-1;assert(completeCells*s>=D/4,"between mass");let p=Math.ceil(D*density),betweenLower=p*(1/64-1/1024);assert(betweenLower>4*s,"switch count margin");regularChecks++;
 let k=2+rand(20),w=Array.from({length:k},()=>rand(100)+1),S=w.reduce((a,b)=>a+b,0),tv=w.reduce((a,x)=>a+Math.abs(x/S-1/k),0)/2,kl=w.reduce((a,x)=>a+(x/S)*Math.log(k*x/S),0);assert(kl+1e-10>=2*tv*tv,"entropy Pinsker margin");entropyChecks++}
console.log(JSON.stringify({residueChecks,bankCases,packetCases,maxCopies,activationCases,extensionChecks,gcdChecks,regularChecks,entropyChecks},null,2));