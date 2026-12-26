function pureCyclesWithTerminals(){
 function graph(w,cyc){let n=w.length,adj=Array.from({length:n+3},()=>[]);const edge=(u,v)=>{adj[u].push(v);adj[v].push(u)};for(let i=0;i<n;i++){if(i+1<n)edge(i,i+1);if(w[i]>=0)edge(i,n+w[i])}if(cyc)edge(n-1,0);return adj}
 function bad(adj){for(let D of [4,8,16])if(D<=adj.length)for(let s=0;s<adj.length;s++){let used=new Uint8Array(adj.length);used[s]=1;function dfs(v,d){if(d===D-1)return adj[v].includes(s);for(let u of adj[v])if(u>s&&!used[u]){used[u]=1;if(dfs(u,d+1))return true;used[u]=0}return false}if(dfs(s,0))return true}return false}
 let words=[];function rec(w){if(w.length>0)words.push(w);if(w.length===8)return;for(let j=0;j<3;j++){let z=[...w,j];if(!bad(graph(z,false)))rec(z)}}rec([]);
 let result={segments:words.length,one:{tested:0,survivors:0,menus:{},max:0,profiles:{}},two:{tested:0,survivors:0,menus:{},max:0,profiles:{}}};
 function check(w,k){let R=k===1?result.one:result.two;if(w.length<3)return;R.tested++;if(bad(graph(w,true)))return;R.survivors++;R.max=Math.max(R.max,w.length);let M=0;for(let i=0;i<w.length;i++){let a=w[i],b=w[(i+2)%w.length];if(a<0||b<0)continue;if(a===b)throw Error("C4");let p=Math.min(a,b),q=Math.max(a,b),j=p===0?q-1:2;M|=1<<j}
 let key=w.length+":"+M;R.menus[key]=(R.menus[key]||0)+1;let pos=w.map((v,i)=>v<0?i:-1).filter(i=>i>=0),q=0;for(let i=0;i<pos.length;i++){let len=(pos[(i+1)%pos.length]+w.length-pos[i])%w.length;if(!len)len=w.length;q+=Math.floor((len-1)/3)}let key2=w.length+":"+M+":"+q;R.profiles[key2]=(R.profiles[key2]||0)+1
 }
 for(let a of words){check([-1,...a],1);for(let b of words)check([-1,...a,-1,...b],2)}
 return result
}
function scaffoldWords(m,cap=18){
 function bad(w){let n=w.length,N=n+3+m,adj=Array.from({length:N},()=>[]);function edge(a,b){adj[a].push(b);adj[b].push(a)}for(let i=0;i<n;i++){if(i)edge(i-1,i);edge(i,n+w[i])}for(let j=0;j<m;j++){let a=n,b=n+1+j;if(j===2){a=n+1;b=n+2}edge(n+3+j,a);edge(n+3+j,b)}
  for(let D of [4,8,16,32])if(D<=N)for(let s=0;s<N;s++){const seen=new Uint8Array(N);seen[s]=1;function dfs(v,d){if(d===D-1)return adj[v].includes(s);for(let x of adj[v])if(x>s&&!seen[x]){seen[x]=1;if(dfs(x,d+1))return true;seen[x]=0}return false}if(dfs(s,0))return true}return false
 }
 let words=[[]],counts=[],example=[];for(let n=0;n<=cap;n++){counts[n]=words.length;example[n]=words[0]?.join("");if(!words.length)break;let next=[];for(let w of words)for(let j=0;j<3;j++){let z=[...w,j];if(!bad(z))next.push(z)}words=next}return {m,counts,example};
}
function leafWords237(m,cap=12){
 function bad(w){let n=w.length,N=n+3+m,adj=Array.from({length:N},()=>[]);const edge=(a,b)=>{adj[a].push(b);adj[b].push(a)};for(let i=0;i<n;i++){if(i)edge(i-1,i);edge(i,n+w[i])}for(let j=0;j<m;j++){let a=n,b=n+1+j;edge(n+3+j,a);edge(n+3+j,b)}if(n)edge(n+3,0);
  for(let D of [4,8,16])if(D<=N)for(let s=0;s<N;s++){let seen=new Uint8Array(N);seen[s]=1;function dfs(v,d){if(d===D-1)return adj[v].includes(s);for(let x of adj[v])if(x>s&&!seen[x]){seen[x]=1;if(dfs(x,d+1))return true;seen[x]=0}return false}if(dfs(s,0))return true}return false
 }
 let words=[[]],counts=[],wex=[];for(let n=0;n<=cap;n++){counts[n]=words.length;wex[n]=words[0]?.join("");if(!words.length)break;let a=[];for(let w of words)for(let j=0;j<3;j++){let z=[...w,j];if(!bad(z))a.push(z)}words=a}return {m,counts,wex}
}
function twoLeafWords237(){
 function graphBad(A,B){let W=[A,B],n=A.length+B.length,N=n+5,adj=Array.from({length:N},()=>[]),H=n,L=n+3;let off=0;function edge(a,b){adj[a].push(b);adj[b].push(a)}edge(L,H);edge(L,H+1);edge(L+1,H);edge(L+1,H+2);
  for(let j=0;j<2;j++){for(let i=0;i<W[j].length;i++){if(i)edge(off+i-1,off+i);else edge(L+j,off);edge(off+i,H+W[j][i])}off+=W[j].length}
  for(let D of [4,8,16])if(D<=N)for(let s=0;s<N;s++){let seen=new Uint8Array(N);seen[s]=1;function dfs(v,d){if(d===D-1)return adj[v].includes(s);for(let x of adj[v])if(x>s&&!seen[x]){seen[x]=1;if(dfs(x,d+1))return true;seen[x]=0}return false}if(dfs(s,0))return true}return false
 }
 let A=[[]],B=[[]];for(let iter=0;iter<7;iter++){let start=A.filter(w=>w.length===iter),startB=B.filter(w=>w.length===iter);for(let w of start)for(let j=0;j<3;j++){let z=[...w,j];if(!graphBad(z,[]))A.push(z)}for(let w of startB)for(let j=0;j<3;j++){let z=[...w,j];if(!graphBad([],z))B.push(z)}}
 let best=-1,pairs=0,example=null,counts={};for(let a of A)for(let b of B)if(!graphBad(a,b)){let k=a.length+b.length;pairs++;counts[k]=(counts[k]||0)+1;if(k>best){best=k;example=[a,b]}}
 return {words:[A.length,B.length],best,pairs,example,counts,A,B}
}
function endpoint237(){
 let checked=0,worst=0;
 for(let k=0;k<=100;k++)for(let left=0;left<=1;left++)for(let right=0;right<=1;right++){
  let r=k%3,best=999;
  for(let start=0;start<=r;start++){
   let end=start+3*Math.floor(k/3);
   let lost=0;if(left&&(k===0||start<=0&&0<end))lost++;if(right&&(k===0||start<=k-1&&k-1<end))lost++;
   best=Math.min(best,lost)
  }
  if(best>2-r)throw Error("endpoint reservation");checked++;worst=Math.max(worst,best)
 }
 return {checked,worst}
}
function pair237(){
 const states=[[],[[0,1]],[[0,2]],[[1,2]]],keys=x=>x.map(e=>e.join(","));
 let checked=0,maxCover=0;
 for(let A of states)for(let B of states){let cover=new Set([...keys(A),...keys(B)]);if(cover.size===3)throw Error("three same-pair branches");checked++;maxCover=Math.max(maxCover,cover.size)}
 return {checked,maxCover}
}
function arithmetic237(){
 let checked=0,maxima={};
 for(let m=1;m<=3;m++)for(let e=0;e<=2;e++)for(let b=0;b<=2-e;b++)if(e+b)for(let B=1;B<=m+e;B++){
  let L=m+e,a=m===1?3:m===2?2:0;
  for(let h=0;h<=a;h++){let delta=h===0?B+L:h===3?0:Math.max(L,B+L-2*h);if(delta+3*h<B+L)throw Error("uniform deficit");checked++}
  maxima[m]=Math.max(maxima[m]||0,3+4*m+3*a+3*(e+b))
 }
 return {checked,maxima}
}

function main(){let pure=pureCyclesWithTerminals();for(let k of ["one","two"])for(let key of Object.keys(pure[k].profiles)){let [n,M,q]=key.split(":").map(Number),b=k==="one"?1:2;if(!M||n>3*b+3)throw Error("pure cycle correction");}
return {pure,endpoint:endpoint237(),pairIntersection:pair237(),arithmetic:arithmetic237(),scaffold:[1,2,3].map(m=>scaffoldWords(m)),leafWords:[1,2].map(m=>leafWords237(m)),twoLeafWords:twoLeafWords237()}}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(main(),null,2));
