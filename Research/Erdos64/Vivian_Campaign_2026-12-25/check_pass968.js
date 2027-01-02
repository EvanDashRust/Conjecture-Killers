// Pass968: actual complete-star core topology and pure-arm folding check.
const assert=(x,s)=>{if(!x)throw Error(s)};let hosts=0,joints=0,checks=0,folds=0,cycleChecks=0;
for(let tr=0;tr<80;tr++){
 let k=3+tr%8,adj=Array.from({length:4+k},()=>[]),x=0,L=new Set([1,2,3]),edge=(v,w)=>{adj[v].push(w);adj[w].push(v)},node=()=>{adj.push([]);return adj.length-1},rail=(v,w,len)=>{let a=[];for(let i=1;i<len;i++){let z=node();edge(v,z);v=z;a.push(z)}edge(v,w);return a};
 for(let i=0;i<k-1;i++)edge(4+i,5+i);edge(1,4);edge(2,4+Math.floor(k/2));edge(3,3+k);
 let U=[];for(let i=0;i<k;i++){let v=4+i,S=rail(x,v,5+(tr+i)%7);if(tr%3===0)S.push(...rail(S[0],S[S.length-1],5));U.push(new Set(S))}
 let V=new Set(adj.map((_,i)=>i));function paths(s,t,labels,allow){let out=[];const dfs=(v,P,p)=>{if(v===t){out.push(p);return}for(let w of adj[v])if(allow.has(w)&&!P.has(w)&&(!labels.has(w)||w===t)){P.add(w);dfs(w,P,[...p,w]);P.delete(w)}};dfs(s,new Set([s]),[s]);return out}
 let K=new Set(L),Vx=new Set([...V].filter(v=>v!==x));for(let y of L)for(let z of L)if(y<z)for(let P of paths(y,z,new Set(),Vx))P.forEach(v=>K.add(v));
 assert([...V].filter(v=>v!==x&&!K.has(v)).every(v=>U.some(S=>S.has(v))),"whole off-core branch list");
 for(let i=0;i<k;i++){let S=U[i],v=4+i,M=new Set([...S].flatMap(w=>adj[w].filter(z=>!S.has(z))));assert(M.size===2&&M.has(x)&&M.has(v),"two real contacts");joints++;
 let allow=new Set([...S,x,v]),proper=paths(x,v,new Set([x,v]),allow),prices=new Set(proper.map(p=>p.length-1)),es=new Set(),map=w=>w===v?x:w;
 for(let a of allow)for(let b of adj[a])if(a<b&&allow.has(b)){let z=map(a),w=map(b),key=Math.min(z,w)+":"+Math.max(z,w);assert(z!==w&&!es.has(key),"simple folded arm");es.add(key)}
 let fa=Array.from({length:adj.length},()=>[]);for(let e of es){let [a,b]=e.split(":").map(Number);fa[a].push(b);fa[b].push(a)}let lens=new Set();const dfs=(w,P,len)=>{for(let y of fa[w])if(y===x&&len>=3)lens.add(len);else if(!P.has(y)){P.add(y);dfs(y,P,len+1);P.delete(y)}};dfs(x,new Set([x]),1);
 for(let p of prices)assert(lens.has(p),"every proper passage folds to cycle");for(let p of prices)cycleChecks++;folds++;
 }
 for(let y of L)for(let z of L)if(y<z){let A=paths(y,z,new Set([0,1,2,3]),V),B=paths(y,z,L,K);assert(A.map(p=>p.join(",")).sort().join("|")===B.map(p=>p.join(",")).sort().join("|"),"exact other-label core menus");checks++}
 hosts++;
}
console.log(JSON.stringify({hosts,joints,checks,folds,cycleChecks}));
