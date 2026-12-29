// Pass 474 donor-ticket and interval-target controls.
const ck=(x,m)=>{if(!x)throw Error(m)},rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return(seed>>>8)%n};
let seed=474,tickets=0,order=0,targets=0,parities=0,offsets=0,sparse=0;
const rg=(a,b)=>Array.from({length:Math.max(0,b-a+1)},(_,i)=>a+i),uniq=a=>[...new Set(a)].sort((x,y)=>x-y);
const sum=(a,b)=>uniq(a.flatMap(x=>b.map(y=>x+y)));
const pow=x=>x>=4&&(x&(x-1))===0;
for(let z=0;z<2600;z++){
 const v=10+rnd(21),a=1+rnd(Math.floor((v-2)/3)),b=Math.min(v-1,2*a+2+rnd(4)),A=uniq([a,a+1,b]),C=4*v;
 let k=rnd(5),u=rnd(12),w=Math.max(0,u-k),ell=Math.min(u,k),Q=w+1+rnd(35),m=Math.max(3,Math.ceil((Q+w)/(a+1)));
 ck(m*v<=C*Q,"donor order bound");order++;
 for(let donor of [m*a,m*b]){const r=m+donor-w;ck(r>=Q&&r<=C*Q,"ticket range");offsets++}
 const raw=Array.from({length:k},()=>{let d=1+rnd(5);return uniq([d,d+1,2*d+2+rnd(5)])});
 const S=raw.reduce(sum,[0]);let D=[0];for(let j=0;j<m;j++)D=sum(D,A);
 let found=false;
 for(let x of S){for(let y of D){let P=x+ell+m+y;if(pow(P)){let arm=x+u,r=P-arm;ck(r===m+y-w&&r>=Q&&r<=C*Q,"dyadic ticket identity");found=true;break}}if(found)break}
 if(found)tickets++;
}
for(let z=0;z<6000;z++){
 let D=10+rnd(100),s=1+rnd(8),W=rnd(10*D),Q=100*(D*(s+1)+W+1),C=3+rnd(5),L=1+rnd(12);
 let lo=2*Math.floor((D+26*D*s)/2)+1,hi=lo+100*D; 
 let n=Math.ceil((2*C*Q+2*D)/Math.ceil(3*D/4));
 for(let i=0;i<n;i++){let g=2*Math.ceil((3*D/4+rnd(23*D))/2);ck(g<=26*D+2&&g<=hi-lo,"overlap");hi+=g;}
 let r1=Q+rnd((C-1)*Q+1),r2=Q+rnd((C-1)*Q+1);if((r1+r2-lo)%2!==0){if(r2<C*Q)r2++;else r2--}
 ck(lo<=r1+r2&&r1+r2<=hi&&(r1+r2-lo)%2===0,"chosen offset sum inside progression");targets++;
 let count=2*L*20+rnd(100),map=new Map();
 for(let i=0;i<count;i++){let P=rnd(L),r=Q+rnd((C-1)*Q+1),a=i*(1+rnd(2));let col=P+":"+((a+r)%2);if(!map.has(col))map.set(col,[]);map.get(col).push({i,P,r,a});}
 let best=[...map.values()].reduce((x,y)=>x.length>y.length?x:y),f=best[0],g=best.at(-1);
 ck(g.i-f.i>=Math.ceil(count/(2*L))-1,"pigeonhole separation");ck(f.P===g.P&&((f.r+g.r)-(g.a-f.a))%2===0,"same-power parity");parities++;
}
for(let e=100;e<600;e++){let ld=e*Math.log(2),lm=1.01*ld,lr=.95*ld,lq=1.96*ld,ln=.975*ld;ck(lq>ld+lr&&ln+ld>lq&&lq>lm,"sparse exponent margins");sparse++}
console.log(JSON.stringify({tickets,order,offsets,targets,parities,sparse,seed}));
