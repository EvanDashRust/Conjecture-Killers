// Independent finite arithmetic checks for Pass 481; no repository code imported.
const assert=(p,m)=>{if(!p)throw Error(m)};
let seed=4811229;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
const gcd=(a,b)=>{while(b){const t=a%b;a=b;b=t}return a};
let grids=0,skipped=0,gridPoints=0,thresholds=0,residues=0,repairs=0,grouped=0,sweep=0;
function activate(values,n){
 const H=values.at(-1),m=Math.floor(n/3),chunks=[values.slice(0,m),values.slice(m,2*m),values.slice(2*m,n)];
 const gaps=new Map();
 for(let i=0;i+1<chunks[0].length;i+=2){const p=[chunks[0][i],chunks[0][i+1]],d=p[1]-p[0];if(!gaps.has(d))gaps.set(d,[]);gaps.get(d).push(p)}
 const [d,pairs]=[...gaps].sort((a,b)=>b[1].length-a[1].length)[0];
 let lo=pairs.reduce((s,p)=>s+p[0],0),hi=pairs.reduce((s,p)=>s+p[1],0);
 for(const chunk of chunks.slice(1)){
  const w=hi-lo,byRes=new Map();for(const x of chunk){const j=x%d;if(!byRes.has(j))byRes.set(j,[]);byRes.get(j).push(x)}
  const runs=[];for(const rr of byRes.values()){let run=[];for(const x of rr){if(run.length&&x-run.at(-1)>w){runs.push(run);run=[]}run.push(x)}if(run.length)runs.push(run)}
  for(const run of runs){const t=Math.floor(run.length/2);if(!t)continue;lo+=run.slice(0,t).reduce((s,x)=>s+x,0);hi+=run.slice(-t).reduce((s,x)=>s+x,0)}
 }
 if(hi-lo<2*d*H)return null;
 let S=new Set([0]),left=values.slice(n),picked=0;
 for(;;){const i=left.findIndex(x=>[...S].some(a=>!S.has((a+x)%d)));if(i<0)break;const [x]=left.splice(i,1),ss=[...S];for(const a of ss)S.add((a+x)%d);picked++}
 assert(picked<=d-1,"greedy bound");
 const g=left.reduce((a,x)=>gcd(a,x%d),d);
 for(let j=0;j<d;j+=g)assert(S.has(j),"subgroup reps");
 lo+=d*H;hi+=left.reduce((s,x)=>s+x,0);
 assert((hi-lo)%g===0,"final grid alignment");
 const all=values.reduce((s,x)=>s+x,0);assert(lo+all-hi<=(2*n+2*d)*H,"endpoint loss");
 let bits=1n;for(const x of values)bits|=bits<<BigInt(x);
 for(let z=lo;z<=hi;z+=g){assert(((bits>>BigInt(z))&1n)===1n,"actual grid sums");gridPoints++}
 return {d,g}
}
for(let i=0;i<400;i++){
 const len=100+rnd(90),values=[];let g=2+2*rnd(15);const gap=i%3===0?2:i%3===1?4:6;
 for(let j=0;j<len;j++){g+=gap+(j%11===0&&i%2===0?2:0);values.push(g)}
 if(activate(values,len-10))grids++;else skipped++;
}
for(let i=0;i<20000;i++){
 const H=10**(12+rnd(100)),n=Math.ceil(1000*H**(2/3));if(n>H)continue;const G=Math.ceil(48*H/n);
 assert(25*G*H/n<=n/8,"run count");
 const d=G,W0=n*d/(24*G),F=n*n/(256*H);
 const W1=F*Math.min(W0,H),W2=F*Math.min(W1,H);
 assert(W2>=2*d*H*(1-1e-12),"general threshold");
 const G0=1+rnd(100),nb=Math.ceil(1000*Math.max(G0*G0,Math.sqrt(G0*H),G0*H**(1/3)));
 const db=G0,wb0=nb*db/(24*G0),fb=nb/(256*G0),wb1=fb*Math.min(wb0,nb*G0),wb2=fb*Math.min(wb1,nb*G0);
 assert(wb2>=2*db*H*(1-1e-12),"bounded threshold");thresholds++;
}
for(let i=0;i<20000;i++){
 const d=1+rnd(100),left=Array.from({length:1+rnd(60)},()=>rnd(10000));let S=new Set([0]),pick=0;
 for(;;){const j=left.findIndex(x=>[...S].some(a=>!S.has((a+x)%d)));if(j<0)break;const [x]=left.splice(j,1),ss=[...S];for(const a of ss)S.add((a+x)%d);pick++}
 assert(pick<=d-1,"greedy residue count");const g=left.reduce((a,x)=>gcd(a,x%d),d);for(let j=0;j<d;j+=g)assert(S.has(j),"residual subgroup");residues++;
}
for(let i=0;i<20000;i++){
 const G=1+rnd(30),E=rnd(50),chosen=rnd(1000),a=chosen-E+rnd(2*E+1),b=a+G+rnd(40),z=a-E+rnd(b-a+2*E+1);
 const middle=[10];for(let j=0;j<100;j++)middle.push(middle.at(-1)+1+rnd(G));
 if(middle.at(-1)-middle[0]<2*(E+G))continue;
 const r=middle[0]+E+G+rnd(middle.at(-1)-middle[0]-2*(E+G)+1);
 const zs=Math.max(a,Math.min(b,z)),ms=r+z-zs;
 const low=middle.filter(x=>x<=ms).at(-1),high=middle.find(x=>x>=ms);
 assert(low!==undefined&&high!==undefined,"central bounds");
 const x1=zs+ms-low,x2=zs+ms-high;
 const x=x1<=b?x1:x2,m=x1<=b?low:high;
 assert(x>=a&&x<=b&&m+x-z===r&&Math.abs(x-z)<=E+G,"post ticket repair");repairs++;
}
for(let i=0;i<10000;i++){
 const steps=Array.from({length:2+rnd(50)},()=>{let a=rnd(4),b=rnd(4);if(!a&&!b)b=1;return [a,b]});
 let A=0,B=0,groups=0,count=0;for(const [a,b] of steps){A+=a;B+=b;count++;if(A&&B){groups++;A=0;B=0;count=0}}
 assert(!(A&&B),"single sided remainder");assert(groups<=steps.length,"valid grouping");grouped++;
 const s=[3+rnd(100)];for(let j=0;j<10;j++)s.push(s.at(-1)+1+rnd(5));const a=0,x=2,y=5,bp=8+rnd(3);
 const actual=(s[x]-s[a])+s[a]+s[bp]+s[bp]-s[y];
 assert(actual===s[x]-s[y]+2*s[bp],"one-sided sweep");sweep++;
}
console.log(JSON.stringify({grids,skipped,gridPoints,thresholds,residues,repairs,grouped,sweep,seed}));