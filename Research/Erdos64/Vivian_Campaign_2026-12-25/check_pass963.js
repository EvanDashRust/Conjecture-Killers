// Pass963: real private-leaf branch decomposition, independent actual age minima and rank.
const assert=(x,s)=>{if(!x)throw Error(s)};let fixtures=0,arms=0,pairs=0,lifts=0,ageChecks=0,rankChecks=0,coreChecks=0;
function paths(adj,s,t,L,allow){let out=[];const dfs=(v,U,p)=>{if(v===t){out.push(p);return}for(let w of adj[v])if(!U.has(w)&&allow.has(w)&&(!L.has(w)||w===t)){U.add(w);dfs(w,U,[...p,w]);U.delete(w)}};dfs(s,new Set([s]),[s]);return out}
function rank(vs){let B=new Map;for(let x of vs){while(x){let i=x.toString(2).length-1;if(B.has(i))x^=B.get(i);else{B.set(i,x);break}}}return B.size}
for(let tr=0;tr<120;tr++){let k=3+tr%5,adj=Array.from({length:4+k},()=>[]),x=0,L=new Set([0,1,2,3]),edge=(v,w)=>{adj[v].push(w);adj[w].push(v)},node=()=>{adj.push([]);return adj.length-1},rail=(v,w,len)=>{let a=[];for(let i=1;i<len;i++){let z=node();edge(v,z);v=z;a.push(z)}edge(v,w);return a};
 // Core is a genuine connected strip with three other labels.
 for(let i=0;i<k-1;i++)edge(4+i,5+i);edge(1,4);edge(2,4+Math.floor(k/2));edge(3,3+k);
 let U=[],joints=[];
 for(let i=0;i<k;i++){let v=4+i,branch=rail(x,v,4+(tr+i)%4);if((tr+i)%4===0){let w=branch[0],z=branch[branch.length-1];branch.push(...rail(w,z,5))}U.push(new Set(branch));joints.push(v)}
 let V=new Set(adj.map((_,i)=>i)),K=new Set([1,2,3]);let Vx=new Set([...V].filter(v=>v!==x));for(let y=1;y<=3;y++)for(let z=y+1;z<=3;z++)for(let p of paths(adj,y,z,new Set(),Vx))p.forEach(v=>K.add(v));assert(U.every(S=>[...S].every(v=>!K.has(v))),"private branch off return core");fixtures++;
 let all=[];for(let y=1;y<=3;y++)for(let p of paths(adj,x,y,L,V))all.push({p,y});
 let shifts=[0,2+tr%3,4,1],m=Math.min(...all.map(o=>o.p.length-1+shifts[o.y])),minimums=[],voted=[];
 for(let i=0;i<k;i++){let S=U[i],v=joints[i],joint=new Set([...S].flatMap(w=>adj[w].filter(z=>!S.has(z))));assert(joint.size===2&&joint.has(x)&&joint.has(v),"literal two contacts");arms++;
 let A=paths(adj,x,v,new Set([x,v]),new Set([...S,x,v])),cont=[];for(let y=1;y<=3;y++)for(let p of paths(adj,v,y,L,K))cont.push({p,shift:shifts[y]});let kap=Math.min(...cont.map(o=>o.p.length-1+o.shift)),d=Math.min(...A.map(p=>p.length-1)),mi=d+kap;minimums.push(mi);
 let visits=all.filter(o=>o.p.some(z=>S.has(z)));assert(Math.min(...visits.map(o=>o.p.length-1+shifts[o.y]))===mi,"exact branch min");
 for(let P of A)for(let o of cont){let joined=[...P,...o.p.slice(1)];assert(new Set(joined).size===joined.length&&all.some(v=>v.p.join(",")===joined.join(",")),"actual compatible branch+core path");lifts++}
 for(let w of S){let a=Math.min(...A.filter(p=>p.includes(w)).map(p=>p.length-1));let b=Math.min(...visits.filter(o=>o.p.includes(w)).map(o=>o.p.length-1+shifts[o.y]));assert(a+kap===b,"all private site ages");ageChecks++}
 // Fixed arm choices from distinct joints can close via a core path.
 for(let j=0;j<i;j++){let u=joints[j],R=paths(adj,v,u,L,K)[0];assert(R&&!R.some(z=>S.has(z)||U[j].has(z)||z===x),"literal joint connector");let maxOther=0;for(let y=1;y<=3;y++)for(let z=y+1;z<=3;z++)for(let p of paths(adj,y,z,L,K))maxOther=Math.max(maxOther,p.length-1);assert(R.length-1<=2*maxOther,"core connector upper bound for this fixture");coreChecks++;pairs++}
 }
 // Per-branch activating route contributes its own private incidence coordinate.
 for(let b of [...new Set(minimums)]){let vectors=[];for(let o of all)if(o.p.length-1+shifts[o.y]<=b){let vec=0n;for(let i=0;i<k;i++)if(o.p.some(v=>U[i].has(v)))vec|=1n<<BigInt(i);vectors.push(vec)}assert(rank(vectors)===minimums.filter(m=>m<=b).length,"private branch incidence rank");rankChecks++}
}
console.log(JSON.stringify({fixtures,arms,pairs,lifts,ageChecks,rankChecks,coreChecks}));
