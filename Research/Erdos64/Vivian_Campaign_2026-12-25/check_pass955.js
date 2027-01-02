// Pass955: ordinary degree-two hull strings, exact original-pole access and restricted one-excursion minima.
const assert=(x,s)=>{if(!x)throw Error(s)};
let seed=955,rnd=()=>((seed=Math.imul(seed,1664525)+1013904223|0)>>>0)/4294967296;
let hosts=0,hulls=0,strings=0,ageChecks=0,same=0,mixed=0,cross=0,highPairs=0,localized=0,localizedMulti=0,contracted=0,projections=0;
function paths(adj,s,t,L,allow){if(s===t)return [[s]];let out=[];const dfs=(v,U,p)=>{if(v===t){out.push(p);return}for(let w of adj[v])if(!U.has(w)&&(!L.has(w)||w===t)&&(!allow||allow.has(w))){U.add(w);dfs(w,U,[...p,w]);U.delete(w)}};dfs(s,new Set([s]),[s]);return out}
function access(adj,x,y,F){if(x===y)return Infinity;let tau=Infinity,L=new Set([0,1]);for(let [s,t] of [[0,1],[1,0]]){if((L.has(x)&&x!==s)||(L.has(y)&&y!==t))continue;for(let p of paths(adj,x,s,L,F))for(let q of paths(adj,y,t,L,F))if(!p.some(v=>q.includes(v)))tau=Math.min(tau,p.length+q.length-2)}return tau}
function run(adj){let n=adj.length,L=new Set([0,1]),pp=paths(adj,0,1,L);if(!pp.length)return;hosts++;
 let mu=Array(n).fill(Infinity);for(let p of pp)for(let v of p)mu[v]=Math.min(mu[v],p.length-1);
 for(let a of [...new Set(pp.map(p=>p.length-1))]){let F=new Set(pp.filter(p=>p.length-1<=a).flat()),out=pp.filter(p=>p.some(v=>!F.has(v)));if(!out.length)continue;hulls++;
 let m=Math.min(...out.map(p=>p.length-1)),D=m-a,V=new Set([...F].filter(v=>!L.has(v)&&adj[v].filter(w=>F.has(w)).length===2)),left=new Set(V),S=[],who=new Map();
 while(left.size){let x=[...left].find(v=>adj[v].filter(w=>V.has(w)).length<=1);assert(x!==undefined,"no cycle string");let arr=[],prev=null,cur=x;
 while(cur!==undefined){arr.push(cur);left.delete(cur);let next=adj[cur].find(w=>V.has(w)&&w!==prev);prev=cur;cur=next}
 let z=adj[arr[0]].find(w=>F.has(w)&&!V.has(w)),y=adj[arr[arr.length-1]].find(w=>F.has(w)&&!V.has(w)&&w!==z);if(arr.length>1)y=adj[arr[arr.length-1]].find(w=>F.has(w)&&!V.has(w));assert(z!==y&&z!==undefined&&y!==undefined,"actual distinct string ends");let full=[z,...arr,y],r=mu[arr[0]],idx=S.length;for(let v of arr){assert(mu[v]===r,"equal ages");who.set(v,idx);ageChecks++}S.push({full,arr,r});strings++}
 for(let i=0;i<S.length;i++){let T=S[i],d=T.full.length-1,F0=new Set([...F].filter(v=>!T.arr.includes(v)));
 for(let x of T.arr){let j=T.full.indexOf(x);
 for(let y of T.arr)if(x<y){assert(access(adj,x,y,F)===T.r-Math.abs(j-T.full.indexOf(y)),"same-string exact tau");same++}
 for(let y of F0){let expected=Math.min(j+access(adj,T.full[0],y,F0),d-j+access(adj,T.full[d],y,F0));assert(access(adj,x,y,F)===expected,"mixed exact tau");mixed++}
 // Exact two-string four-term formula.
 for(let K of S.slice(i+1)){let e=K.full.length-1,F1=new Set([...F0].filter(v=>!K.arr.includes(v)));for(let y of K.arr){let k=K.full.indexOf(y);let expected=Math.min(j+k+access(adj,T.full[0],K.full[0],F1),j+e-k+access(adj,T.full[0],K.full[e],F1),d-j+k+access(adj,T.full[d],K.full[0],F1),d-j+e-k+access(adj,T.full[d],K.full[e],F1));assert(access(adj,x,y,F)===expected,"cross-string exact tau");cross++}}
 }}
 for(let p of out){let exc=[],j=0;while(j<p.length-1){if(!F.has(p[j+1])){let k=j+1;while(!F.has(p[k]))k++;let x=p[j],y=p[k],z=who.get(x);if(z!==undefined&&z===who.get(y)){let T=S[z],h=Math.abs(T.full.indexOf(x)-T.full.indexOf(y));assert(k-j>=m-T.r+h,"same-string gain");highPairs++;exc.push({z,j,k})}else exc.push({z:-1,j,k});j=k}else j++}
 if(exc.every(e=>e.z>=0)){localized++;if(exc.length>1){localizedMulti++;assert(p.length-1>m,"first outside must use at most one if localized")}}
 }
 // Small exact contraction controls: all contiguous internal blocks, provided outside sites have <=1 hull neighbor.
 if(D>2)for(let T of S){let k=T.arr.length-1;if(k<1||k>5)continue;
 for(let mask=1;mask<(1<<k);mask++){let parent=Array.from({length:n},(_,i)=>i);let root=x=>parent[x]===x?x:(parent[x]=root(parent[x]));for(let j=0;j<k;j++)if(mask&(1<<j))parent[root(T.arr[j+1])]=root(T.arr[j]);let seen=new Set(),qa=Array.from({length:n},()=>[]);
 for(let x=0;x<n;x++)for(let y of adj[x])if(x<y){let v=root(x),w=root(y);if(v===w)continue;let key=Math.min(v,w)+":"+Math.max(v,w);assert(!seen.has(key),"no parallel contraction");seen.add(key);qa[v].push(w);qa[w].push(v)}contracted++;
 let qp=paths(qa,0,1,L),proj=new Set();for(let p of pp){let q=p.map(root).filter((v,i,arr)=>i===0||v!==arr[i-1]);if(new Set(q).size===q.length)proj.add(q.join(","))}
 for(let p of qp){assert(proj.has(p.join(",")),"true path lift");projections++}
 }}
 }
}
for(let tr=0;tr<550;tr++){let n=8+tr%3,adj=Array.from({length:n},()=>[]);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd()<.25){adj[i].push(j);adj[j].push(i)}run(adj)}
for(let tr=0;tr<18;tr++){let adj=Array.from({length:10},()=>[]);const edge=(x,y)=>{adj[x].push(y);adj[y].push(x)},node=()=>{adj.push([]);return adj.length-1},rail=(x,y,len)=>{for(let i=1;i<len;i++){let w=node();edge(x,w);x=w}edge(x,y)};
 let q=[0,2,3,4,5,6,7,8,9,1];for(let i=1;i<q.length;i++)edge(q[i-1],q[i]);rail(2,4,5+tr%3);rail(5,7,6+tr%4);rail(8,9,5+tr%3);run(adj)}
console.log(JSON.stringify({hosts,hulls,strings,ageChecks,same,mixed,cross,highPairs,localized,localizedMulti,contracted,projections}));
