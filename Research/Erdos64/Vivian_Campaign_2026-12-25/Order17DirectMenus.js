function verify(W){
 const n=W.order,B=W.boundary,G=Array.from({length:n},()=>[]),D=new Set([4,8,16,32]);for(let [u,v] of W.edges){G[u].push(v);G[v].push(u)}let def=B.map(u=>3-G[u].length),P=Array.from({length:B.length},()=>[]),menus=[],cycleHist={};
 for(let s=0;s<n;s++){function dfs(v,mask,len){for(let w of G[v]){if(w===s){if(len>=2)cycleHist[len+1]=(cycleHist[len+1]||0)+1;continue}if(w<s||(mask>>w&1))continue;dfs(w,mask|1<<w,len+1)}}dfs(s,1<<s,0)}
 for(let k in cycleHist)cycleHist[k]/=2;
 for(let i=0;i<B.length;i++){P[i][i]=[0];for(let j=i+1;j<B.length;j++){let a=new Set;function dfs(v,mask,len){if(v===B[j]){a.add(len);return}for(let w of G[v])if(!(mask>>w&1))dfs(w,mask|1<<w,len+1)}dfs(B[i],1<<B[i],0);let A=[...a].sort((x,y)=>x-y);P[i][j]=P[j][i]=A;menus.push({i,j,lengths:A})}}
 let internal=menus.filter(x=>!x.lengths.some(l=>D.has(l+1)));let edges=[];for(let i=0;i<B.length;i++)for(let j=0;j<B.length;j++)edges.push([i,j]);let safePairs=[],triple=0;
 function legal(S){let a=Array(B.length).fill(0),b=a.slice();for(let [u,v] of S){if(++a[u]>def[u]||++b[v]>def[v])return false}for(let i=0;i<S.length;i++)for(let j=0;j<i;j++){let [u,v]=S[i],[x,y]=S[j];if(P[u][x].some(l=>P[v][y].some(m=>D.has(l+m+2))))return false}return true}
 for(let i=0;i<edges.length;i++)for(let j=i+1;j<edges.length;j++)if(legal([edges[i],edges[j]])){safePairs.push([i,j]);for(let k=j+1;k<edges.length;k++)if(legal([edges[i],edges[j],edges[k]]))triple++}
 let shifted=menus.map(x=>x.lengths.map(l=>l+1)),sums={};
 for(let k of [3,4,5]){let common=null,count=0;function scan(i,left,S){if(!left){count++;if(common===null)common=new Set(S);else for(let x of [...common])if(!S.has(x))common.delete(x);return}for(let j=i;j<shifted.length;j++){let T=new Set;for(let a of S)for(let b of shifted[j])T.add(a+b);scan(j,left-1,T)}}scan(0,k,new Set([0]));sums[k]={count,common:[...common].sort((a,b)=>a-b)}}
 return{boundary:B,deficits:def,cycleHist,cycles:Object.values(cycleHist).reduce((a,b)=>a+b,0),menus,admissibleInternal:internal,safePairs:safePairs.length,pairs:safePairs.map(([i,j])=>[edges[i],edges[j]]),triple,sums};
}
const fs=require("node:fs");console.log(JSON.stringify(verify(JSON.parse(fs.readFileSync(process.argv[2]||"TriangleFreeTreewidthOrder17Witness.json","utf8"))),null,2));
