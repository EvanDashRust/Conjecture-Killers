// Independent finite arithmetic checks for Pass 480. No repository code imported.
const assert=(p,m)=>{if(!p)throw Error(m)};
let seed=4801229;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
const gcd=(a,b)=>{while(b){const t=a%b;a=b;b=t}return a};
let grids=0,skipped=0,gridPoints=0,thresholds=0,reserve=0,donor=0;
function activate(values,n){
 const H=values.at(-1),first=values.slice(0,Math.floor(n/2)),second=values.slice(first.length,n);
 const gaps=new Map();
 for(let i=0;i+1<first.length;i+=2){const d=first[i+1]-first[i];if(!gaps.has(d))gaps.set(d,[]);gaps.get(d).push([first[i],first[i+1]])}
 const [d,pairs]=[...gaps].sort((a,b)=>b[1].length-a[1].length)[0],r=pairs.length;
 const residues=new Map();
 for(const x of second){const j=x%d;if(!residues.has(j))residues.set(j,[]);residues.get(j).push(x)}
 const picked=[...residues.values()].sort((a,b)=>b.length-a.length)[0];
 let runs=[[]];for(const x of picked){const run=runs.at(-1);if(run.length&&x-run.at(-1)>r*d)runs.push([]);runs.at(-1).push(x)}
 const run=runs.sort((a,b)=>b.length-a.length)[0],t=Math.floor(run.length/2);
 if(!t)return null;
 const A=pairs.reduce((s,p)=>s+p[0],0)+run.slice(0,t).reduce((s,x)=>s+x,0);
 const B=pairs.reduce((s,p)=>s+p[1],0)+run.slice(-t).reduce((s,x)=>s+x,0);
 if(B-A<2*d*d*H)return null;
 const tail=values.slice(n),groups=new Map();for(const x of tail){const j=x%d;if(!groups.has(j))groups.set(j,[]);groups.get(j).push(x)}
 let g=d,kept=0,rare=0,used=0;
 for(const [j,xs] of groups){if(xs.length<d){rare+=xs.length;continue}g=gcd(g,j);used+=d;kept+=xs.slice(d).reduce((s,x)=>s+x,0)}
 assert(rare<d*d&&used<=d*d,"reserve budgets");
 const lo=A+d*d*H,hi=B+kept;
 assert((hi-lo)%g===0,"final grid alignment");
 const all=values.reduce((s,x)=>s+x,0);
 assert(lo+(all-hi)<=(2*n+3*d*d)*H,"endpoint loss");
 let bits=1n;for(const x of values)bits|=bits<<BigInt(x);
 for(let z=lo;z<=hi;z+=g){assert(((bits>>BigInt(z))&1n)===1n,"actual subset sum");gridPoints++}
 return {d,g};
}
for(let i=0;i<360;i++){
 const len=100+rnd(100),values=[];let g=2+2*rnd(10);
 const gap=i%3===0?2:i%3===1?4:6;
 for(let j=0;j<len;j++){g+=gap+(j%11===0&&i%2===0?2:0);values.push(g)}
 if(activate(values,len-10))grids++;else skipped++;
}
for(let i=0;i<20000;i++){
 const H=10**(16+rnd(100)),n=Math.ceil(100*H**(6/7));if(n>H)continue;
 const G=Math.ceil(20*H/n),ell=n*n/(22*G*H);
 assert(ell*ell>=16*G*H*(1-1e-12),"unrestricted threshold");
 const W=1+rnd(30),nb=Math.ceil(100*W**2.5*Math.sqrt(H)),ellb=nb/(22*W*W);
 assert(ellb*ellb>=16*W*H*(1-1e-12),"bounded gaps threshold");thresholds++;
}
for(let i=0;i<20000;i++){
 const g=1+rnd(100),A=rnd(1000),B=A+g*(1+rnd(200)),c=rnd(10000);
 for(let j=0;j<20;j++){const x=A+c+rnd(B-A+g),z=x-A-c,q=Math.floor(z/g);assert(q*g<=B-A&&z-q*g>=0&&z-q*g<g,"unit completion")}
 reserve++;
}
for(let i=0;i<20000;i++){
 const k1=rnd(20),k2=rnd(20),u1=rnd(k1+3),u2=rnd(k2+3),k=k1+k2,u=u1+u2,ell=Math.min(u,k),w=u-ell,Q=w+1+rnd(10000);
 const a=2+rnd(30),v=3*a+1+rnd(20),m=Math.max(3,Math.ceil((Q+w)/(a+1)));
 let s=0;for(let j=0;j<m;j++)s+=a+rnd(v-a);
 const r=m+s-w,Cd=2*v/(a+1)+3*v+1;
 assert(r>=Q&&r<=m*v-w&&m*v<=Cd*Q,"joint donor ticket");
 const raw=1+rnd(100000),P=raw+u+r;assert(P-r===raw+u,"exact joint price identity");donor++;
}
console.log(JSON.stringify({grids,skipped,gridPoints,thresholds,reserve,donor,seed}));