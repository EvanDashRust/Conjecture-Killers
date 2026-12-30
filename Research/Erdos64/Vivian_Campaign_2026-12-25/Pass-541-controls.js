// Pass 541 synthetic finite arithmetic and private-bank checks.
let seed=5412026;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ck(b,m){if(!b)throw Error(m)}
let roles=0,axes=0,regularPairs=0,activated=0,retainedSets=0,cellChecks=0,holes=0;
for(let z=0;z<10000;z++){
 let u=1+rand(50),v=1+rand(50),p=1+rand(50),q=1+rand(50);
 let T=u+v,g12=2+p-u,g23=2+q-v,g13=2+p+q-u-v;
 ck(g12+g23-g13===2,"unit rung identity");
 ck((T+g12)+(T+g23)-(T+(T+g13))===2,"matched quadruple");roles++;
}
for(let z=0;z<1800;z++){
 let n=20+rand(160),A=4+rand(40),x=[0],y=[0];
 for(let j=0;j<n;j++){let d=1+rand(8);if(rand(50)===0)d+=rand(200);x.push(x.at(-1)+d+1);y.push(y.at(-1)+d)}
 let L=x.at(-1),bad=new Set,witness=[];
 for(let i=0;i<n;i++)for(let j=i+1;j<=n;j++)if(x[j]-x[i]>A*(j-i)){bad.add(i);witness[i]=j;break}
 let bill=0,count=0,cover=new Set,idx=0;
 while(idx<n){if(bad.has(idx)){let j=witness[idx];bill+=x[j]-x[idx];count+=j-idx;for(let a=idx;a<j;a++)cover.add(a);idx=j}else idx++}
 ck([...bad].every(i=>cover.has(i))&&bill<=L&&count<=L/A+1e-9,"regularity cover");
 let good=x.map((_,i)=>i).filter(i=>!bad.has(i)),H=1+rand(4),depth=x.map(()=>1+rand(H));
 // To keep activation tests nonvacuous, also use small H via an exterior star.
 let Hmax=2*H, phases=good.map(i=>(y[i]+depth[i])%2);
 for(let ii=0;ii<good.length;ii++)for(let jj=ii+1;jj<good.length;jj++){
  let i=good[ii],j=good[jj],k=j-i,d=x[j]-x[i],c=depth[i]+depth[j];
  ck(d<=A*k&&d-k===y[j]-y[i],"reference and regularity");regularPairs++;
  if(phases[ii]!==phases[jj])continue;
  for(let D=4;D<=L*2;D*=2)if(D>=16*A*(Hmax+1)&&Math.abs(d-D)<=D/(8*A)){
    let low=y[j]-y[i]+c;ck((D-low)%2===0&&low<=D&&D<=low+2*k,"activated dyadic");activated++;
  }
 }
 // Greedily select genuine no-activation same-phase contacts, then verify paired cells.
 for(let phase=0;phase<2;phase++){
  let S=[];
  const legal=(i,j)=>{let d=x[j]-x[i],c=depth[i]+depth[j],k=j-i,lo=y[j]-y[i]+c,hi=lo+2*k;for(let D=4;D<=hi;D*=2)if(D>=lo&&D%2===0)return false;return true}
  for(let i of good)if((y[i]+depth[i])%2===phase&&S.every(j=>legal(j,i)))S.push(i);
  let P=32;while(P<16*A)P*=2;let N=1;while(N<=L)N*=2;
  let cells=[[0,N]],rounds=0;
  while(cells.length&&cells[0][1]>=32*A*(Hmax+1)){
   let next=[];
   for(let [base,len]of cells){let D=len/2,t=len/P,occ=new Set(S.filter(i=>x[i]>=base&&x[i]<base+len).map(i=>Math.floor((x[i]-base)/t)));
    for(let o of occ)ck(!occ.has((o+P/2)%P),"forbidden paired cell");
    ck(occ.size<=P/2,"half survival");cellChecks++;
    for(let o of occ)next.push([base+o*t,t]);
   }
   cells=next;rounds++;
  }
  if(rounds)ck(S.length<=N/2**rounds,"integer cell mass");retainedSets++;holes+=n+1-S.length;
 }
 axes++;
}
// Dense exact axes exercise nonvacuous activation and multilevel cell matching.
for(let A of [2,4,8])for(let h of [2,4,8]){
 const n=1024,H=2*h,L=2*n,x=Array.from({length:n+1},(_,i)=>2*i),y=Array.from({length:n+1},(_,i)=>i);
 for(let D=4;D<=L;D*=2)if(D>=16*A*(H+1)){let i=0,j=D/2,k=j,lo=j+2*h,hi=lo+2*k;ck(D>=lo&&D<=hi&&(D-lo)%2===0,"dense activation");activated++}
 let S=[];for(let i=0;i<=n;i+=2){let ok=S.every(j=>{let d=i-j,lo=d+2*h,hi=lo+2*d;for(let D=4;D<=hi;D*=2)if(D>=lo)return false;return true});if(ok)S.push(i)}
 let P=32;while(P<16*A)P*=2;let N=1;while(N<=L)N*=2;let cells=[[0,N]],rounds=0;
 while(cells.length&&cells[0][1]>=32*A*(H+1)){let next=[];for(let [base,len]of cells){let tt=len/P,occ=new Set(S.filter(i=>x[i]>=base&&x[i]<base+len).map(i=>Math.floor((x[i]-base)/tt)));for(let o of occ)ck(!occ.has((o+P/2)%P),"dense paired cell");for(let o of occ)next.push([base+o*tt,tt]);cellChecks++}cells=next;rounds++}
 ck(S.length<=N/2**rounds,"dense mass");retainedSets++;
}
console.log(JSON.stringify({roles,axes,regularPairs,activated,retainedSets,cellChecks,holes,result:"PASS"}));