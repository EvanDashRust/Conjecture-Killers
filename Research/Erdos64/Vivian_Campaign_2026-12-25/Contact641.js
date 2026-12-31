// Authored mathematical controls for Pass 641. No external code.
const eq=(b,msg)=>{if(!b)throw Error(msg)};
let rng=641; const rand=n=>{rng=(Math.imul(rng,1664525)+1013904223)>>>0;return rng%n};
// The retained-load inequality is purely combinatorial.
let allocations=0;
for(let z=0;z<20000;z++){
  let n=5+rand(50),m=1+rand(30),a=2+rand(8),r=1+rand(10);
  let sets=Array.from({length:m},()=>new Set(Array.from({length:1+rand(n)},()=>rand(n)))).filter(s=>s.size>=r);
  let load=sets.map(()=>0),U=0,J=sets.reduce((s,t)=>s+t.size,0);
  for(let v=0;v<n;v++){let I=sets.flatMap((s,i)=>s.has(v)?[i]:[]);if(I.length){U++;load[I[rand(I.length)]]++;}}
  let kept=load.filter(x=>x>=a).reduce((s,t)=>s+t,0);
  eq(U<=kept+(a-1)*sets.length,"loss bound");
  eq(r*(U-kept)<=(a-1)*J,"incidence bound"); allocations++;
}
const pow2=x=>2**Math.ceil(Math.log2(x));
const isp=x=>x>0&&Number.isInteger(Math.log2(x));
const digitPair=[ [0,3],[1,3],[0,1],[0,0],[1,0],[3,1],[3,0] ];
let pairChecks=0,scales=0,sampleChecks=0;
for(let k=1;k<=6;k++){
  const L=7**k,D=L-1,C=pow2(4*(D+2)),H=pow2(Math.max(32*(C+D+2),L**1.5)),T=pow2(Math.max(8*H,L**2));
  const bands=[];for(let s=4*H;s<=T;s*=2)bands.push(s);
  const q=T+T/16,p=L+2*q-1;
  eq(p>=2*q&&C>D+1&&H>D&&T>=8*H,"scales");
  const pair=x=>{let z=x,A=0,B=0,j=1;for(let h=0;h<k;h++){const [a,b]=digitPair[z%7];A+=j*a;B+=j*b;j*=7;z=Math.floor(z/7);}eq(A-B===x-D/2,"balanced digit");return [A,B]};
  const chk=(i,j)=>{let [Ai,Bi]=pair(i),[Aj,Bj]=pair(j);
    for(let e=0;e<=2;e++){
      let cyc=2*C+Ai+Bi+Aj+Bj+j-i+e;
      let path=L+2*C+Ai+Bi+Aj+Bj-(j-i)+e;
      eq(cyc===2*C+2*(Bi+Aj)+e,"cycle formula");
      eq(path===L+2*C+2*(Ai+Bj)+e,"path formula");
      eq(cyc>2*C&&cyc<4*C&&!isp(cyc),"short cycle");
      eq(path>L&&path+2>2*C&&path+2<4*C&&!isp(path+2),"short closure");
    }
  };
  if(k<=4){for(let i=0;i<D;i++)for(let j=i+1;j<=D;j++){chk(i,j);pairChecks++;}}
  else {for(let z=0;z<30000;z++){let i=rand(L),j=rand(L);if(i===j)continue;if(i>j)[i,j]=[j,i];chk(i,j);sampleChecks++;}}
  for(let s of bands){
    eq(s+C>s&&17*s/16+C+D+1+L+2<2*s,"mixed upper");
    eq(2*s+1>2*s&&17*s/8+L+2<4*s,"same scale");
    for(let t of bands.filter(t=>t<s))eq(s+t>s&&17*(s+t)/16+L+2<2*s,"distinct scales");
    scales++;
  }
  eq(!isp(L+2),"real closure direct");
  // Digits of the sum alphabet have no carries. Count distinct values explicitly.
  let sums=new Set([0]);for(let j=0;j<k;j++){let next=new Set;for(const x of sums)for(const a of [0,1,2,3,4,6])next.add(x+a*7**j);sums=next;}
  eq(sums.size===6**k,"sum alphabet");
}
console.log(JSON.stringify({allocations,pairChecks,sampleChecks,scales}));
