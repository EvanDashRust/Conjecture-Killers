// Pass 460 finite arithmetic/wiring controls: node Pass-460-controls.js
let seed=4602026;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n)}
function ok(v,s){if(!v)throw Error(s)}
const R={seriesCases:0,intervalValues:0,powerClosures:0,pairCases:0,pairEarChecks:0,completionCases:0,completionCycles:0,oneMatchCycles:0,twoMatchCycles:0};
const power=x=>x>=4&&(x&(x-1))===0;
for(let t=0;t<3500;t++){
 const k=1+rnd(7),q=rnd(k+2),min=[],max=[];let lo=q,hi=q;
 for(let j=0;j<k;j++){let l=1+rnd(20),u=2*l+3+rnd(10);min.push(l);max.push(u);lo+=l;hi+=u}
 ok(hi-2*lo>=3*k-q&&hi-2*lo>=1,"series margin");
 // Real sum of the chosen raw intervals; check every integer has a decomposition.
 for(let z=lo;z<=hi;z++){let rem=z-q-min.reduce((s,x)=>s+x,0),sum=q;for(let j=0;j<k;j++){let add=Math.min(rem,max[j]-min[j]);sum+=min[j]+add;rem-=add}ok(rem===0&&sum===z,"integer interval sum");R.intervalValues++}
 let d=4;while(d<lo+1)d*=2;ok(d<=hi+1&&power(d),"folded power closure");R.powerClosures++;R.seriesCases++;
}
for(let t=0;t<12000;t++){
 const x=10+rnd(20),delta=1+rnd(80),y=x+delta,a=2+rnd(15),b=2+rnd(15),d1=2+rnd(20),d2=2+rnd(20),p1=2*d1+1+rnd(30),p2=2*d2+1+rnd(30);
 let lo=a+b+d1+d2,hi=a+b+p1+p2,slack=rnd(100);
 // Build real returning path between starts through one common receiver.
 const p=["r"+x,...Array.from({length:a-1},(_,i)=>"a"+i),"c0",...Array.from({length:d1-1},(_,i)=>"s0"+i),"w",...Array.from({length:d2-1},(_,i)=>"s1"+i),"c1",...Array.from({length:b-1},(_,i)=>"b"+i),"r"+y];
 ok(new Set(p).size===p.length&&p.length-1===lo,"private pair return path");R.pairEarChecks++;
 if(lo>=delta&&hi<=delta+slack)ok(delta<=a+b+slack-2,"two-chain slack inequality");
 if(hi<=delta+slack)ok(p1<=delta+slack&&p2<=delta+slack,"single max bound from pair");
 R.pairCases++;
}
for(let t=0;t<3000;t++){
 const k=3+rnd(4),L=Array.from({length:k},()=>2+rnd(6)),A=L.map(x=>x+1),G=Array.from({length:2+k},()=>[]),match=[],C=Array.from({length:k},(_,i)=>i+2);
 function edge(u,v,w,m){const id=G.reduce((z,a)=>z+a.length,0)/2;G[u].push({v,w,m,id});G[v].push({v:u,w,m,id})}
 for(let i=0;i<k;i++){edge(0,C[i],1,false);edge(1,C[i],L[i],false)}
 for(let i=0;i+1<k;i+=2){edge(C[i],C[i+1],1,true);match.push([i,i+1])}
 const expected=[new Set(),new Set(),new Set()];
 for(const [i,j] of match){expected[1].add(3);expected[1].add(A[i]+A[j]-1);for(let h=0;h<k;h++)if(h!==i&&h!==j){expected[1].add(A[i]+A[h]+1);expected[1].add(A[j]+A[h]+1)}}
 for(let a=0;a<match.length;a++)for(let b=a+1;b<match.length;b++)for(const i of match[a])for(const j of match[b])expected[2].add(A[i]+A[j]+2);
 for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)expected[0].add(A[i]+A[j]);
 const got=[new Set(),new Set(),new Set()];
 for(let s=0;s<G.length;s++){function dfs(v,path,seen,cost,matches){for(const e of G[v]){if(e.v===s&&path.length>=3){let h=matches+(e.m?1:0);ok(h<=2,"at most two matches in a physical cycle");got[h].add(cost+e.w);R.completionCycles++;if(h===1)R.oneMatchCycles++;if(h===2)R.twoMatchCycles++}else if(e.v>s&&!seen.has(e.v)){seen.add(e.v);path.push(e.v);dfs(e.v,path,seen,cost+e.w,matches+(e.m?1:0));path.pop();seen.delete(e.v)}}}dfs(s,[s],new Set([s]),0,0)}
 for(let i=0;i<3;i++){ok(got[i].size===expected[i].size&&[...got[i]].every(a=>expected[i].has(a)),"exact completed cycle menu")}
 R.completionCases++;
}
R.note="Synthetic interval sums, path geometry and exact weighted completion cycle menus only; no imported extremal theorem or Lean verification.";
console.log(JSON.stringify(R,null,2));
