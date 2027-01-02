// Pass961: physical hub arm pair activation and rank bound, same-string exact prices.
const assert=(x,s)=>{if(!x)throw Error(s)};let seed=961,rnd=()=>((seed=Math.imul(seed,1664525)+1013904223|0)>>>0)/4294967296;
let fixtures=0,levels=0,starChecks=0,pairChecks=0,treeRanks=0;
function rank(vs){let B=new Map;for(let x of vs){while(x){let i=x.toString(2).length-1;if(B.has(i))x^=B.get(i);else{B.set(i,x);break}}}return B.size}
for(let tr=0;tr<240;tr++){
 let h=6+tr%9,edges=[],N=h+2,hub=h+1,s=0,t=h;for(let i=0;i<h;i++)edges.push([i,i+1,1]);
 let pos=Array.from({length:h-1},(_,i)=>i+1).filter(()=>rnd()<.6);if(pos.length<2)pos=[1,h-1];
 let arms=[],lens=[];
 for(let x of pos){let len=h+3+Math.floor(rnd()*10),cur=x,mask=0n;lens.push(len);for(let i=1;i<len;i++){let w=N++;mask|=1n<<BigInt(edges.length);edges.push([cur,w,1]);cur=w}mask|=1n<<BigInt(edges.length);edges.push([cur,hub,1]);arms.push(mask)}
 let adj=Array.from({length:N},()=>[]);for(let i=0;i<edges.length;i++){let [x,y]=edges[i];adj[x].push([y,i]);adj[y].push([x,i])}
 let pp=[];const dfs=(v,U,m,c)=>{if(v===t){pp.push({m,c});return}for(let [w,i] of adj[v])if(!U.has(w)){U.add(w);dfs(w,U,m|(1n<<BigInt(i)),c+1);U.delete(w)}};dfs(s,new Set([s]),0n,0);
 let baseline=(1n<<BigInt(h))-1n,age=[...new Set(pp.map(p=>p.c))].sort((a,b)=>a-b);assert(age[0]===h,"true initial rail");fixtures++;
 let offer=[];for(let i=0;i<arms.length;i++)for(let j=i+1;j<arms.length;j++){let b=h+lens[i]+lens[j]-Math.abs(pos[i]-pos[j]),vec=arms[i]^arms[j];assert(pp.some(p=>p.c===b&&(p.m&~baseline)===vec),"physical pair offer");offer.push({i,j,b,vec});pairChecks++}
 for(let b of age){let vectors=offer.filter(o=>o.b<=b),parent=arms.map((_,i)=>i),root=i=>parent[i]===i?i:(parent[i]=root(parent[i]));for(let o of vectors)parent[root(o.i)]=root(o.j);let J=arms.length-new Set(parent.map((_,i)=>root(i))).size;assert(rank(vectors.map(o=>o.vec))===J,"private arm forest rank");treeRanks++;
 let low=pp.filter(p=>p.c<=b),R=rank(low.map(p=>p.m^baseline));assert(J<=R,"activation rank dominates pairs");let count=lens.filter(l=>2*l<=b-h).length;assert(Math.max(0,count-1)<=R,"short arm clique rank");let i=lens.indexOf(Math.min(...lens)),k=lens.filter((l,j)=>i!==j&&l+lens[i]<=b-h).length;assert(k<=R,"shortest star rank");starChecks++;levels++;
 }
}
console.log(JSON.stringify({fixtures,levels,starChecks,pairChecks,treeRanks}));
