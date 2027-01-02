"use strict";
const ck=(x,m)=>{if(!x)throw Error(m||"check")};const uniq=a=>[...new Set(a)].sort((a,b)=>a-b);
const sum=(a,b)=>uniq(a.flatMap(x=>b.map(y=>x+y)));
const gap=a=>a.length<2?0:Math.max(...a.slice(1).map((x,i)=>x-a[i]));
const sep=(a,b)=>Math.max(0,b[0]-a.at(-1),a[0]-b.at(-1));
let cases=0,transitions=0,windowChecks=0,loc=0,spanCharges=0,bigG=0;
for(let m=2;m<=7;m++)for(let seed=0;seed<40;seed++){
let M=Array.from({length:m},(_,i)=>Array.from({length:2},(_,a)=>Array.from({length:2},(_,b)=>{let v=1+((seed*13+i*19+a*7+b*11)%24);let k=1+((seed+i+a*2+b*3)%4);return uniq(Array.from({length:k},(_,j)=>v+j*(1+(seed*3+i*5+a+b*4)%14)+(j*j%3)))})));
let h=Math.max(...M.flat(2).map(gap)),swlo=M.reduce((s,B)=>s+Math.min(...B.flat(2)),0),swhi=M.reduce((s,B)=>s+Math.max(...B.flat(2)),0);
for(let f=0;f<2;f++)for(let t=0;t<2;t++){
let states=[],lo=Infinity,hi=-Infinity,T=[];
for(let mask=0;mask<(1<<(m-1));mask++){let lane=[f,...Array.from({length:m-1},(_,i)=>(mask>>i)&1),t],a=[0],parts=[];for(let i=0;i<m;i++){let b=M[i][lane[i]][lane[i+1]];parts.push(b);a=sum(a,b)}ck(gap(a)<=h);states.push({a,parts});lo=Math.min(lo,a[0]);hi=Math.max(hi,a.at(-1));T=uniq(T.concat(a))}
let delta=0;for(let k=0;k<states.length;k++)for(let j=0;j<m-1;j++){let l=k^(1<<j);if(l>k){let A=states[k],B=states[l],d=sep(A.a,B.a);delta=Math.max(delta,d);let UA=sum(A.parts[j],A.parts[j+1]),UB=sum(B.parts[j],B.parts[j+1]),w=0;for(let i=0;i<m;i++)if(i!==j&&i!==j+1){ck(A.parts[i]===B.parts[i]);w+=A.parts[i].at(-1)-A.parts[i][0]}ck(d===Math.max(0,sep(UA,UB)-w));spanCharges++;transitions++}}
let H=Math.max(h,delta);ck(gap(T)<=H);if(states.every(st=>st.a[0]<=Math.min(...states.map(x=>x.a.at(-1)))))ck(delta===0);
for(let i=1;i<T.length;i++){let a=T[i-1],b=T[i],g=b-a;if(g>1){if(states.some(s=>s.a[0]<=a&&s.a.at(-1)>=b)){ck(h>=g);loc++}else{ck(delta>=g);bigG++}}}
for(let s=swlo;s<=swhi;s+=Math.max(1,Math.floor((swhi-swlo)/8))){let l=50,u=l+Math.max(H-1,0)+(lo-swlo)+(swhi-hi)+3,r=l+(lo-swlo);
ck(r+s-l>=lo&&r+s-u<=hi);ck(T.some(x=>r+s-u<=x&&x<=r+s-l));windowChecks++}
cases++}}
console.log(JSON.stringify({cases,transitions,windowChecks,loc,bigG,spanCharges,status:"PASS",scope:"actual finite pair-menu convolution, lane-hypercube overlap and bank interval arithmetic; physical realization not assumed"}));