function weightedMax(t){
 const E=[];let idx=Array.from({length:t},()=>Array(t).fill(-1));for(let i=0;i<t;i++)for(let j=i+1;j<t;j++){idx[i][j]=idx[j][i]=E.length;E.push([i,j])}
 let cycles=[];for(let s=0;s<t;s++){function rec(path,seen){let u=path.at(-1);if(path.length>=3&&path[1]<u){let es=[];for(let i=1;i<path.length;i++)es.push(idx[path[i-1]][path[i]]);es.push(idx[u][s]);cycles.push(es)}for(let v=s+1;v<t;v++)if(!(seen>>v&1))rec([...path,v],seen|1<<v)}rec([s],1<<s)}
 let prohib=[];for(const c of cycles)for(let k=0;k<1<<c.length;k++){let a=0,b=0,total=0;for(let i=0;i<c.length;i++)if(k>>i&1){b|=1<<c[i];total+=4}else{a|=1<<c[i];total+=2}if(!(total&(total-1)))prohib.push([a,b])}
 const bitcount=x=>{let c=0;for(;x;x&=x-1)c++;return c};
 function degenerate(mask){let live=(1<<t)-1;while(live){let d=Array(t).fill(0);for(let e=0;e<E.length;e++)if(mask>>e&1){let [a,b]=E[e];if((live>>a&1)&&(live>>b&1)){d[a]++;d[b]++}}let v=d.findIndex((x,i)=>x<=2&&(live>>i&1));if(v<0)return false;live^=1<<v}return true}
 const single=prohib.filter(([a,b])=>!a||!b).map(([a,b])=>a|b),valid=[];
 for(let m=0;m<1<<E.length;m++)if(single.every(c=>(m&c)!==c)&&degenerate(m))valid.push([m,bitcount(m)]);
 let max=-1,example=null,pairs=0;const mix=prohib.filter(([a,b])=>a&&b);for(const [a,ca] of valid){let forbid=mix.filter(([x,y])=>(x&a)===x).map(([x,y])=>y);for(const [b,cb] of valid){if(forbid.some(y=>(y&b)===y))continue;pairs++;let score=6*ca+3*cb;if(score>max){max=score;example=[E.filter((_,i)=>a>>i&1),E.filter((_,i)=>b>>i&1)]}}}
 return {t,cycles:cycles.length,prohibitions:prohib.length,singleGraphs:valid.length,pairs,max,example}}
function profileReplay(N=6){
 let checked=0,graphCount=0,tight=0,maxGap=0;
 function comps(adj,active){const n=adj.length,seen=new Uint8Array(n),out=[];for(let s=0;s<n;s++)if(active[s]&&!seen[s]){let todo=[s];seen[s]=1;for(let i=0;i<todo.length;i++)for(let v of adj[todo[i]])if(active[v]&&!seen[v]){seen[v]=1;todo.push(v)}out.push(todo)}return out}
 for(let n=0;n<=N;n++){let E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)E.push([i,j]);for(let mask=0;mask<1<<E.length;mask++){graphCount++;let adj=Array.from({length:n},()=>[]),edges=0;for(let k=0;k<E.length;k++)if(mask>>k&1){let [i,j]=E[k];adj[i].push(j);adj[j].push(i);edges++}
 let d=adj.map(x=>x.length),I=d.filter(x=>x===0).length,L=d.filter(x=>x===1).length,B=d.filter(x=>x>=3).length,C=comps(adj,d.map(()=>true)),f=edges-n+C.length,cCycle=C.filter(c=>c.every(v=>d[v]===2)).length,cOther=C.length-I-cCycle;
 let sets=[[]];for(let i=0;i<n;i++){sets.push([i]);for(let j=i+1;j<n;j++)sets.push([i,j])}
 for(let T of sets){let e=T.filter(v=>d[v]===1).length,b2=T.filter(v=>d[v]===2).length,W=d.map((x,i)=>x===2&&!T.includes(i)||x===1&&T.includes(i)),runs=comps(adj,W),q=runs.reduce((s,c)=>s+Math.floor(c.length/3),0),m=I+L-e;
 if(runs.length>L+B+f-cOther+b2)throw Error("run bound");
 let cap=6*m+3*q+5*e+3*b2-5*I+8*f-8*cOther-6*cCycle;
 if(n>cap)throw Error("size bound");
 checked++;if(n===cap)tight++;maxGap=Math.max(maxGap,cap-n);
 }
 }}
 return {N,graphCount,checked,tight,maxGap};
}
function wordSearch(t,cap=80){
 const counts=[],examples=[];let cycles=0,stopped=false;
 function bad(w){let n=w.length,N=n+t,adj=Array.from({length:N},()=>[]);function edge(a,b){adj[a].push(b);adj[b].push(a)}
 for(let i=0;i<n;i++){edge(i,n+w[i]);if(i)edge(i-1,i)}
 const root=n-1,target=n+w.at(-1);
 if(n===1)return false;
 let found=false;const seen=new Uint8Array(N);seen[root]=1;seen[root-1]=1;
 function dfs(v,d){if(v===target){if(d+2>=4&&((d+2)&(d+1))===0){found=true;return}}else if(d+2<N){for(let u of adj[v])if(!seen[u]){seen[u]=1;dfs(u,d+1);seen[u]=0;if(found)return}}}
 dfs(root-1,0);if(found)cycles++;return found;
 }
 function rec(w,used){let n=w.length;counts[n]=(counts[n]||0)+1; examples[n]=w.join("");if(n>=cap){stopped=true;return} for(let k=0;k<Math.min(t,used+1);k++){let v=[...w,k];if(!bad(v))rec(v,Math.max(used,k+1))}}
 rec([],0);return {t,counts,examples,cycles,stopped}}

function main(){return {weighted:Array.from({length:6},(_,i)=>weightedMax(i)),profiles:profileReplay(6),words:Array.from({length:7},(_,i)=>wordSearch(i+1,35))}}
if(typeof module!=="undefined" && require.main===module)console.log(JSON.stringify(main(),null,2));
