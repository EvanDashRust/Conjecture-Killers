// Pass404 independent terminal-run activation and tight-interval arithmetic.
function run(){
let seed=40401;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(v,m){if(!v)throw Error(m)}
function dyadic(L,U){let p=4;while(p<L)p*=2;return p<=U}
let patterns=0,bad=0,good=0,runs=0,altEdges=0,repeatChecks=0,favorable=0,tight=0,extra=0,slotRows=0,ownerRows=0;
for(let t=0;t<5000;t++){
let n=5+rand(80),cycle=rand(2)===0,x=Array.from({length:n},()=>t%3===0?0:(rand(7)<2?1:0)),y=Array.from({length:cycle?n:n-1},(_,i)=>t%3===0?i%2:(rand(7)<2?1:0)),cent=Array.from({length:cycle?n:n-2},(_,i)=>cycle?i:i+1),failed=[],goodset=new Set;
for(let i of cent){
let a=(i+n-1)%n,c=(i+1)%n,ym=y[a],yp=y[i],s=x[a]+x[i]+x[c]+ym+yp,outer=x[a]+ym+yp+x[c];
if(outer===0){ok(outer===0,"bare outer path");failed.push(i);bad++}
else if(s>=2){let options=[[x[a]+ym+x[i],3],[x[i]+yp+x[c],3],[outer,4]];ok(options.some(([m,k])=>2*m>=k),"strong pair");failed.push(i);bad++}
else{ok(s===1&&x[i]===0,"good triple");goodset.add(i);good++}
}
let chosen=[];for(let i of failed){let S=[(i+n-1)%n,i,(i+1)%n];if(!chosen.some(j=>S.some(v=>[(j+n-1)%n,j,(j+1)%n].includes(v))))chosen.push(i)}
ok(failed.length<=5*chosen.length,"packing cover");
let removed=new Set;for(let i of failed)for(let j of [(i+n-1)%n,i,(i+1)%n])removed.add(j);if(!cycle){removed.add(0);removed.add(n-1)}
let live=Array.from({length:n},(_,i)=>i).filter(i=>!removed.has(i));for(let i of live)ok(x[i]===0,"bare spoke");
for(let i of live){let a=(i+n-1)%n,c=(i+1)%n;if(live.includes(a)&&live.includes(c)){ok(y[a]+y[i]===1,"alternating");altEdges++}}patterns++;
}
for(let t=0;t<3000;t++){
let n=3+rand(40),start=rand(2),mins=Array.from({length:n-1},(_,i)=>(i+start)%2?1+rand(500):1),acts=mins.map((_,i)=>(i+start)%2),maxs=mins.map((m,i)=>acts[i]?2*m+1:1);
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
let L=2+mins.slice(i,j).reduce((s,x)=>s+x,0),U=2+maxs.slice(i,j).reduce((s,x)=>s+x,0),d=j-i;
let f=d%2===0||acts[i]===1;
if(f){ok(U-2*L>=-2&&dyadic(L,U),"favorable pair power");favorable++}else{ok(U-2*L===-3,"tight arc excess");if(!dyadic(L,U)){let D=2**Math.floor(Math.log2(L-1));ok(L===D+1&&U===2*D-1,"tight endpoints");tight++}}
repeatChecks++;
}
runs++;
}
for(let t=0;t<3000;t++){
let D=2**(7+rand(10)),L=D+1,U=2*D-1,w=1+rand(Math.min(D-2,100)),l=1+rand(Math.min(D-2,100)),u=l+w;
let wo=U-L-w;
if(wo<0)continue;
let a=1+rand(Math.min(l,wo+1));if(l-a>0){let x=l-a;ok(dyadic(L-l+x,L-l+x+wo),"near low extension");extra++}
let y=u+1+rand(Math.max(1,wo+1));ok(dyadic(U-u+y-wo,U-u+y),"near high extension");extra++;
let k=1+rand(10),j=k===1?rand(3):rand(k+2),E=3*k-j;
if(E<2)ok(k===1&&j===2,"tight child shape");slotRows++;
}
for(let b=0;b<1000;b++){let e=rand(100),B=rand(100),r=Math.floor(3*B/2)+e,owner=2*r+B+e;ok(owner<=4*B+3*e,"owner contacts");ownerRows++}
return {patterns,bad,good,runs,altEdges,repeatChecks,favorable,tight,extra,slotRows,ownerRows,note:"Synthetic binary patterns and exact interval checks; not Lean or actual unrestricted graph search."}
}
const result=run();if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));