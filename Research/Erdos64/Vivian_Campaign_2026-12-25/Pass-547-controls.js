// Pass 547: finite arithmetic and collision geometry controls, not graph-proof verification.
'use strict';let seed=5472026;
const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n},ok=(b,m)=>{if(!b)throw Error(m)};
const stats={donorHits:0,hitParityTests:0,conflictSystems:0,retainedHits:0,greedySystems:0,selectedIntervals:0,blockedOrigins:0,projectionMargins:0};
for(let t=0;t<60000;t++){
 const A=1+rnd(24),K=1+rnd(32),G=1+rnd(120),F=rnd(3*G+3),v=2+rnd(40);
 const s=128*A*(K+2)*(G+F+1)+rnd(50000),r=s+rnd((v-1)*s+1),r2=rnd(Math.floor(s/(16*A))+1),e=rnd(2*Math.floor(s/(64*A))+1)-Math.floor(s/(64*A)),disp=r+e;
 let disabled=rnd(2*F+1),shift=0;
 for(let i=0;i<disabled;i++){let z=2*rnd(K+1)-K;if(z%2===0)z++;if(Math.abs(z)>K+1)z=1;shift+=z}
 const rad=Math.ceil(disp/A)-disabled,center=disp+shift,need=r+r2;
 ok(Math.abs(need-center)<=rad,"paid donor hit");
 if((center-rad-need)%2===0){ok(need>=center-rad&&need<=center+rad&&(need-center+rad)%2===0,"hit parity");stats.hitParityTests++}
 stats.donorHits++;
 const D=100+rnd(100000),gamma=.05+rnd(50)/100,tArm=4+rnd(150),eta=gamma/8;
 const bare=Math.floor(D*gamma/16),E=gamma*tArm*(D-bare)-tArm*(bare+eta*D);
 ok(E>=gamma*tArm*D/2,"cycle signed surplus");stats.projectionMargins++;
}
for(let t=0;t<2000;t++){
 let n=10+rnd(90),F=1+rnd(12),a=Array.from({length:n},()=>new Set());
 for(let i=0;i<n;i++)for(let j=0;j<2*F;j++){let k=rnd(n);if(k!==i){a[i].add(k);a[k].add(i)}}
 let old=a.map(s=>new Set(s)),alive=new Set(Array.from({length:n},(_,i)=>i)),order=[];
 while(alive.size){let u=[...alive].reduce((x,y)=>a[x].size<=a[y].size?x:y);ok(a[u].size<=4*F,"degree");for(let v of a[u])a[v].delete(u);alive.delete(u);order.push(u)}
 let c=Array(n).fill(-1),bins=Array(4*F+1).fill(0);
 for(let u of order.reverse()){let used=new Set([...old[u]].map(v=>c[v]));let k=bins.findIndex((_,i)=>!used.has(i));ok(k>=0,"color");c[u]=k;bins[k]++}
 for(let u=0;u<n;u++)for(let v of old[u])ok(c[u]!==c[v],"conflict");let ret=Math.max(...bins);ok(ret>=n/(4*F+1),"fraction");stats.conflictSystems++;stats.retainedHits+=ret;
}
for(let t=0;t<2200;t++){
 let n=25+rnd(110),lambda=1+rnd(8),x=[],p=[],label=[];
 for(let i=0;i<n;i++){x.push((i?x[i-1]:0)+1+rnd(8));p.push(4+rnd(900));label.push(rnd(5+rnd(8)))}
 let proposals=[];
 for(let i=0;i<n;i++){let mates=[];for(let j=0;j<n;j++)if(j!==i&&label[i]===label[j]&&p[j]<=p[i]&&Math.abs(x[i]-x[j])<=p[i]/lambda)mates.push(j);if(mates.length){let j=mates[rnd(mates.length)];proposals.push({i,j,p:p[i],l:Math.min(x[i],x[j]),r:Math.max(x[i],x[j]),y:label[i]})}}
 proposals.sort((a,b)=>b.p-a.p);let used=[];for(let a of proposals){let z=used.find(b=>b.y===a.y||!(b.r<a.l||a.r<b.l));if(!z){used.push({...a,blocked:0,spatial:0});continue}
 z.blocked++;stats.blockedOrigins++;if(z.y!==a.y){ok(a.p<=z.p&&x[a.i]>=z.l-z.p/lambda&&x[a.i]<=z.r+z.p/lambda,"blocked interval");z.spatial++}}
 for(let z of used)ok(z.spatial<=3*z.p/lambda+2,"integer count");
 stats.greedySystems++;stats.selectedIntervals+=used.length;
}
console.log(JSON.stringify(stats,null,2));