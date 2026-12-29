const INITIAL="3 1 0 0 0 0 0 3 0 1 0 CLOSED\n5 1 0 0 0 0 0 5 0 1 6 CLOSED\n6 4 1 1 0 1 1 7 3 4 36 CLOSED\n7 12 4 4 0 2 5 8 4 22 235 CLOSED\n9 9 2 5 0 0 3 9 5 21 509 CLOSED\n10 43 17 14 3 7 18 12 5 119 4266 CLOSED\n11 80 30 30 12 9 28 15 6 218 7729 CLOSED\n12 175 73 42 31 31 70 16 6 487 24578 CLOSED\n13 382 172 113 83 56 129 18 6 1188 0 CLOSED\n14 1649 734 543 420 202 483 21 7 5241 0 CLOSED\n15 5323 2449 1898 1568 513 1343 22 8 17103 0 CLOSED\n17 1545 667 458 370 204 512 24 8 5599 0 CLOSED\n18 7102 3150 2070 2255 527 2249 26 9 25306 0 CLOSED\n19 11501 5218 3712 3939 712 3137 29 9 42660 0 CLOSED\n20 25689 12274 7163 9680 1797 7048 31 9 101174 0 CLOSED\n21 52290 25638 15000 20886 3165 13238 34 10 214208 0 CLOSED\n22 138483 69614 40607 57627 7295 32953 39 10 582595 0 CLOSED\n23 294754 149860 91054 124277 14702 64720 42 11 1307911 0 CLOSED\n24 615291 315207 193543 266016 29846 125885 45 12 2795701 0 CLOSED\n25 1249759 646586 406782 552544 52870 237562 49 13 5876859 0 CLOSED\n26 2924679 1521466 981807 1316296 112040 514535 51 13 14506723 0 CLOSED\n27 6365411 3315225 2201460 2905719 218306 1039925 52 15 33157716 0 CLOSED\n28 14567484 7664386 5045964 6784943 478395 2258181 55 15 79298030 0 CLOSED\n29 32965030 17473316 11662426 15561903 994943 4745757 61 16 186889078 0 CLOSED\n30 79479974 42173284 28937716 37633941 2201795 10706521 65 17 472077358 0 CLOSED\n31 187162442 99440035 70024657 88780919 4896938 23459927 75 18 1174911495 0 CLOSED\n";
const EXTRA="33 16042167 8225171 4425805 7072986 781449 3761926 76 12 91085296 0 CLOSED\n34 45964800 23905669 12978894 20511335 2014200 10460370 69 13 253167213 0 CLOSED\n35 56265136 29886484 16149685 25831839 2347504 11936107 73 14 320852283 0 CLOSED\n36 105406736 55921372 28906779 48811806 4730582 22957568 76 15 598685506 0 CLOSED\n37 145915273 78605515 40627021 69337804 5893315 30057132 78 16 839119809 0 CLOSED\n38 295796595 159380020 84143763 140040598 11440170 60172063 80 15 1741945527 0 CLOSED\n39 433631461 235201366 124669822 207985196 16071853 84904589 86 17 2646020802 0 CLOSED\n";
// Pass 473: arithmetic and graph-support controls for open tile/trim transfers.
const ck=(x,m)=>{if(!x)throw Error(m)};
let seed=473;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return(seed>>>8)%n};
const rg=(a,b)=>Array.from({length:Math.max(0,b-a+1)},(_,i)=>a+i);
const uniq=a=>[...new Set(a)].sort((x,y)=>x-y);
const sum=(a,b)=>uniq(a.flatMap(x=>b.map(y=>x+y)));
const gap=a=>Math.max(1,...a.slice(1).map((x,i)=>x-a[i]));
const power=x=>x>=4&&(x&(x-1))===0;
let layouts=0,absorb=0,bad=0,largeGap=0,partitions=0,shells=0;
for(let j=0;j<18000;j++){
 let k=1+rnd(5),w=rnd(16)-2,H=8+rnd(12),gamma=1/20;
 let A=Array.from({length:k},()=>{let d=1+rnd(9),p=2*d+2+rnd(13);return uniq([d,p,...rg(d+1,p-1).filter(()=>rnd(3)===0)])});
 let X=A.map(a=>a.map(v=>v+1)),C=X.reduce(sum,[w]);if(!C.length||C[0]<3||C.some(power))continue;
 let low=[],high=[];A.forEach((a,i)=>(a.at(-1)<=H?low:high).push(i));
 let S=low.reduce((s,i)=>s+A[i].at(-1),0);
 let Y=low.reduce((v,i)=>sum(v,X[i]),[0]),a=Y[0],b=Y[0],best=[a,b];
 for(let z of Y.slice(1)){if(z===b+1)b=z;else {a=z;b=z}if(b-a>best[1]-best[0])best=[a,b]}
 let E=best[0]-Y[0]+Y.at(-1)-best[1],width=best[1]-best[0],G=Math.max(1,...high.map(i=>gap(X[i])));
 ck(width>=S/2-E,"reserved width");ck(best[1]-2*best[0]>=gamma*S-2*E,"charged interval excess");
 if(width>=G-1){let Z=rg(...best);for(let i of high)Z=sum(Z,X[i]);Z=Z.map(x=>x+w);ck(Z.length===Z.at(-1)-Z[0]+1,"absorption no holes");ck(Z.every(x=>C.includes(x)),"actual inclusion");ck(gamma*A.reduce((s,a)=>s+a.at(-1),0)<=w+2*E-3+1e-8,"complete margin");absorb++}
 else {ck(G>width+1,"large omitted gap");bad++}
 if(gamma*S>w+2*E-3+1e-8){ck(G>width+1&&G>=S/2-E+1,"forced large gap");largeGap++}
 layouts++;
}
// Tile support charging: synthetic paths and chords/components of contact span <=M.
for(let t=0;t<5000;t++){
 let r=10+rnd(190),M=3+rnd(25),B=1+rnd(75),tiles=[];
 for(let l=0;l<r;l+=B)tiles.push([l,Math.min(r,l+B)]);
 const attachments=Array.from({length:1+rnd(100)},()=>{let a=rnd(r+1),hi=Math.min(r,a+M);return uniq([a,...Array.from({length:rnd(5)},()=>a+rnd(hi-a+1))])});
 const ownership=attachments.map(C=>tiles.findIndex(([a,b])=>C.every(x=>a<=x&&x<=b)));
 let count=0;
 for(let z=0;z<tiles.length;z++){const [a,b]=tiles[z],marked=new Set([a,b]);for(let j=0;j<attachments.length;j++)if(ownership[j]!==z)for(let x of attachments[j])if(a<=x&&x<=b)marked.add(x);
  for(let x of marked)ck(Math.min(x-a,b-x)<=M,"discarded star near cut");
  count+=marked.size;
 }
 ck(count<=2*(M+1)*tiles.length,"total boundary charge");partitions++;
}
// Shell threshold ensures O(L) count allowance per shell, O(L^2) removals.
for(let j=0;j<10000;j++){let P=1+rnd(1e6),L=1+Math.ceil(Math.log2(2*P+1)),w=rnd(1e6),T=Math.max(1,Math.floor((w+1)/L));let n=0;for(let U=T;U<P;U*=2){ck((w+1)/U<=2*L,"shell load");n++}ck(n<=L,"shell count");shells++}
function ledger(s,rows){for(let line of s.trim().split(/\n/)){let v=line.trim().split(/\s+/),[c,n,st,ch,tr,pa,fr,order,depth,prices,lit]=v.slice(0,11).map(BigInt);
 ck(v.length===12&&v[11]==="CLOSED","closed ledger");ck(n===1n+ch+tr+pa+fr,"visit ledger");ck(st>=0n&&st<=n&&order>=c&&order<=128n&&depth<256n&&lit>=0n,"ledger bounds");ck(!power(Number(c))&&!rows.has(Number(c)),"unique row");rows.set(Number(c),{n,prices,lit});}}
let R=new Map();ledger(INITIAL,R);ledger(EXTRA,R);let expected=rg(3,39).filter(c=>!power(c));ck(R.size===expected.length&&expected.every(c=>R.has(c)),"coverage");
let visits=[...R.values()].reduce((s,q)=>s+q.n,0n),prices=[...R.values()].reduce((s,q)=>s+q.prices,0n);
let projection=0,bins=0;
for(let i=0;i<12000;i++){let t=1+rnd(20),H=10+rnd(200),beta=.1,threshold=beta*H/2,D=0,g=0;
 for(let j=0;j<t;j++){let tips=uniq(Array.from({length:1+rnd(25)},()=>rnd(1000)));D+=tips.at(-1)-tips[0];let starts=[];for(let x of tips)if(!starts.length||x-starts.at(-1)>=threshold)starts.push(x);g+=starts.length;for(let x of tips){let a=starts.filter(v=>v<=x).at(-1);ck(x-a<threshold,"refined bin price");}}
 ck(g<=t+D/threshold+1e-8,"number of refined bins");bins++;
 let q=3+rnd(50),p=H+rnd(50);let l=10+rnd(50),u=2*l+Math.ceil(beta*p);let turns=Array.from({length:q},()=>rnd(Math.max(1,Math.ceil(threshold))));
 let lo=q*l+turns.reduce((a,b)=>a+b,0),hi=q*u+turns.reduce((a,b)=>a+b,0);ck(hi>=2*lo,"positive projected circuit");ck(2**Math.ceil(Math.log2(lo))<=hi,"projected dyadic");projection++;
}
console.log(JSON.stringify({layouts,absorb,bad,largeGap,partitions,shells,projection,bins,ledgerRows:R.size,visits:String(visits),prices:String(prices),seed}));
