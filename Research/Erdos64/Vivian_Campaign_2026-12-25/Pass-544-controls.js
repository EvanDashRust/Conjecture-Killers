// Pass 544 synthetic finite controls, not a proof of graph hypothesis existence.
'use strict';let seed=5442026;
const rng=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n},ok=(x,m)=>{if(!x)throw Error(m)};
const S={groupings:0,retainedStarts:0,neutralPairTests:0,conflictGraphs:0,independentRecords:0,intervalCovers:0,candidatePairs:0,angularTests:0};
for(let t=0;t<1600;t++){
 const n=20+rng(160),K=4+rng(16),a=Array.from({length:n},()=>{let b=K+1+rng(2*K);return{b,d:b+rng(2*K+1)-K,mark:rng(3)===0}});
 let g=[],bad=[];for(let i=0;i<n;i++)((a[i].b-a[i].d)%2===0?g:bad).push(i);
 let marks=xs=>xs.reduce((v,i)=>v+Number(a[i].mark),0),groups=[];
 if(marks(g)>=marks(bad))groups=g.map(i=>[i,i,[i]]);
 else groups=[0,1].map(off=>{let r=[];for(let j=off;j+1<bad.length;j+=2)r.push([bad[j],bad[j+1],[bad[j],bad[j+1]]]);return r}).sort((u,v)=>marks(v.map(x=>x[0]))-marks(u.map(x=>x[0])))[0];
 let old=a.filter(x=>x.mark).length,ret=marks(groups.map(x=>x[0]));ok(ret>=old/4-2,"start retention");S.retainedStarts+=ret;
 for(let j=0;j<groups.length;j++){let[l,r,sel]=groups[j];if(j)ok(groups[j-1][1]<l,"overlap");let straight=a.slice(l,r+1).reduce((s,x)=>s+x.b,0),lower=straight+sel.reduce((s,i)=>s+a[i].d-a[i].b,0);ok(lower>0&&(straight-lower)%2===0&&Math.abs(straight-lower)<=2*K,"neutrality")}
 S.groupings++;
}
for(let t=0;t<30000;t++){
 let A=2+rng(32),H=1+rng(16),K=1+rng(24),q=4*(H+1),pay=q*(K+1)+2*H,D=2**Math.ceil(Math.log2(64*A*(pay+q+1))),d=D+rng(2*Math.floor(D/(8*A))+1)-Math.floor(D/(8*A)),r=Math.ceil(d/A)+rng(20),n=rng(q+1),shift=0;
 for(let j=0;j<n;j++){let z=2*rng(K+1)-K;if(z%2===0)z++;if(Math.abs(z)>K+1)z=1;shift+=z}
 let a=1+rng(H),b=1+rng(H),center=d+shift+a+b,rad=r-n;
 ok(Math.abs(center-D)<=rad,"midpoint coverage");
 if((center-rad)%2===0)ok((D-center+rad)%2===0&&D>=center-rad&&D<=center+rad,"parity");S.neutralPairTests++;
}
for(let t=0;t<700;t++){
 let n=10+rng(80),H=1+rng(5),cap=2*(H+1),adj=Array.from({length:n},()=>new Set());
 for(let i=0;i<n;i++)for(let j=0;j<cap;j++){let v=rng(n);if(v!==i){adj[i].add(v);adj[v].add(i)}}
 let old=adj.map(s=>new Set(s)),alive=new Set(Array.from({length:n},(_,i)=>i)),order=[];
 while(alive.size){let x=[...alive].reduce((a,b)=>adj[a].size<=adj[b].size?a:b);ok(adj[x].size<=2*cap,"degree");for(let v of adj[x])adj[v].delete(x);alive.delete(x);order.push(x)}
 let col=Array(n).fill(-1),bins=Array(2*cap+1).fill(0);
 for(let x of order.reverse()){let used=new Set([...old[x]].map(v=>col[v]));let c=bins.findIndex((_,i)=>!used.has(i));ok(c>=0,"color");col[x]=c;bins[c]++}
 let k=Math.max(...bins);ok(k>=n/(2*cap+1),"independent");for(let u=0;u<n;u++)for(let v of old[u])ok(col[u]!==col[v],"edge");S.conflictGraphs++;S.independentRecords+=k;
}
for(let t=0;t<1200;t++){
 let D=2**(3+rng(5)),A=2+rng(7),n=60+rng(70),x=[];
 for(let i=0;i<n;i++)x.push((i?x[i-1]:0)+1+rng(8));
 let pairs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(x[j]-x[i]-D)<=D/(8*A))pairs.push([i,j]);
 let kept=[];for(let p of pairs)if(kept.every(q=>p[1]<q[0]||q[1]<p[0]))kept.push(p);
 let del=new Set();for(let[i,j]of kept)for(let h=0;h<n;h++)if(x[h]>=x[i]-2*D&&x[h]<=x[j]+2*D)del.add(h);
 ok(pairs.every(([i,j])=>del.has(i)||del.has(j))&&del.size<=kept.length*(6*D+2),"interval cover");S.intervalCovers++;S.candidatePairs+=pairs.length;
}
for(let t=0;t<200;t++){
 let P=32,depth=2+rng(2),parents=[[0,2*P**depth]],init=parents[0][1];
 for(let j=0;j<depth;j++){let child=[];for(let[l,r]of parents){let z=(r-l)/P;for(let h=0;h<P/2;h++){let c=h+(rng(2)?P/2:0);child.push([l+c*z,l+(c+1)*z])}}parents=child;ok(parents.reduce((s,[l,r])=>s+r-l,0)===init/2**(j+1),"angular loss");S.angularTests++}
}
console.log(JSON.stringify(S,null,2));
