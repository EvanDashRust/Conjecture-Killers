function pureCyclesWithTerminals(){
 function graph(w,cyc){let n=w.length,adj=Array.from({length:n+3},()=>[]);const edge=(u,v)=>{adj[u].push(v);adj[v].push(u)};for(let i=0;i<n;i++){if(i+1<n)edge(i,i+1);if(w[i]>=0)edge(i,n+w[i])}if(cyc)edge(n-1,0);return adj}
 function bad(adj){for(let D of [4,8,16])if(D<=adj.length)for(let s=0;s<adj.length;s++){let used=new Uint8Array(adj.length);used[s]=1;function dfs(v,d){if(d===D-1)return adj[v].includes(s);for(let u of adj[v])if(u>s&&!used[u]){used[u]=1;if(dfs(u,d+1))return true;used[u]=0}return false}if(dfs(s,0))return true}return false}
 let words=[];function rec(w){if(w.length>0)words.push(w);if(w.length===8)return;for(let j=0;j<3;j++){let z=[...w,j];if(!bad(graph(z,false)))rec(z)}}rec([]);
 let result={segments:words.length,one:{tested:0,survivors:0,menus:{},max:0},two:{tested:0,survivors:0,menus:{},max:0}};
 function check(w,k){let R=k===1?result.one:result.two;if(w.length<3)return;R.tested++;if(bad(graph(w,true)))return;R.survivors++;R.max=Math.max(R.max,w.length);let M=0;for(let i=0;i<w.length;i++){let a=w[i],b=w[(i+2)%w.length];if(a<0||b<0)continue;if(a===b)throw Error("C4");let p=Math.min(a,b),q=Math.max(a,b),j=p===0?q-1:2;M|=1<<j}
 let key=w.length+":"+M;R.menus[key]=(R.menus[key]||0)+1
 }
 for(let a of words){check([-1,...a],1);for(let b of words)check([-1,...a,-1,...b],2)}
 return result
}

if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(pureCyclesWithTerminals(),null,2));
