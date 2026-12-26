function search(v){
let rows=[],deg=new Uint8Array(v),sig=new Uint16Array(v),calls=0,completions=0,dyadic16=0,examples=[],depthCounts=Array(v+1).fill(0);
function pop(x){let n=0;while(x){x&=x-1;n++}return n}
function adjFromRows(){let g=Array.from({length:2*v},()=>[]);for(let i=0;i<rows.length;i++)for(let j=0;j<v;j++)if(rows[i]>>j&1){g[i].push(v+j);g[v+j].push(i)}return g}
function has16(){let g=adjFromRows();for(let s=0;s<2*v;s++){function dfs(u,m,k){if(k===16)return g[u].includes(s);for(let w of g[u])if(w>s&&!(m&(1<<w))&&dfs(w,m|1<<w,k+1))return true;return false}if(dfs(s,1<<s,1))return true}return false}
const masks=[[],[],[],[]];for(let m=0;m<1<<v;m++){let k=pop(m);if(k===2||k===3)masks[k].push(m)}
function dfs(k){
 calls++;depthCounts[k]++;
 if(k===v){if(deg.some(d=>d<2||d>3))return;completions++;if(has16()){dyadic16++;return}if(examples.length<10)examples.push(rows.slice());return}
 const d=k< v-4?3:2,remaining=v-k;
 let capacity=0,missing=0;for(let j=0;j<v;j++){if(deg[j]+remaining<2)return;missing+=Math.max(0,2-deg[j]);capacity+=3-deg[j]}
 const edgerem=Math.max(0,v-4-k)*3+(v-Math.max(k,v-4))*2;
 if(missing>edgerem||capacity<edgerem)return;
 let forbidden=Array(v).fill(0);
 // C4 and C8: paths of 1 or 3 distinct old rows, all columns distinct
 const rr=Array.from({length:v},()=>[]);for(let i=0;i<rows.length;i++)for(let j=0;j<v;j++)if(rows[i]>>j&1)rr[j].push(i);
 for(let s=0;s<v;s++){
   function walk(u,cm,rm,z){for(let i of rr[u])if(!(rm>>i&1)){let next=rows[i]&~cm;for(let b=0;b<v;b++)if(next>>b&1){if(z===0||z===2)forbidden[s]|=1<<b;if(z<2)walk(b,cm|1<<b,rm|1<<i,z+1)}}}
   walk(s,1<<s,0,0)
 }
 let group=Array.from({length:v},(_,i)=>{let prior=0;for(let j=0;j<i;j++)if(sig[j]===sig[i])prior|=1<<j;return prior});
 for(let mask of masks[d]){
   let ok=true;for(let j=0;j<v;j++)if(mask>>j&1){if(deg[j]>=3||(forbidden[j]&mask)||(group[j]&~mask)){ok=false;break}}else if(deg[j]+remaining-1<2){ok=false;break}
   if(!ok)continue;
   rows.push(mask);for(let j=0;j<v;j++)if(mask>>j&1){deg[j]++;sig[j]|=1<<k}
   dfs(k+1);
   for(let j=0;j<v;j++)if(mask>>j&1){deg[j]--;sig[j]^=1<<k}
   rows.pop();
 }
}
dfs(0);return {v,calls,depthCounts,completions,dyadic16,free:completions-dyadic16,examples};
}
function prismControl(){
const c=[[0,1,2],[1,3,4],[3,5,10],[4,5,6],[6,7,8],[2,7,9],[8,9,11],[0,9,12],[0,3,13],[5,8,14]];
const g=Array.from({length:20},()=>[]);for(let i=0;i<10;i++)for(let r of c[i])if(r<10){g[i].push(10+r);g[10+r].push(i)}
const socks=g.map((x,i)=>x.length===2?i:-1).filter(i=>i>=0),pm={};for(let x of socks)for(let y of socks)if(x<y){let arr=[];function dfs(u,m,k){if(u===y){arr.push([m,k]);return;}for(let v of g[u])if(!(m>>v&1))dfs(v,m|1<<v,k+1)}dfs(x,1<<x,0);pm[x+","+y]=arr}
const power=x=>x>=4&&(x&(x-1))===0, parity=(x,y)=>(x<10)!==(y<10)?1:0;
function paths(x,y){return pm[[x,y].sort((a,b)=>a-b).join(",")]}
let short=0;for(let i=0;i<socks.length;i++)for(let j=i+1;j<socks.length;j++)for(let d=1;d<=6;d++)if(d%2===parity(socks[i],socks[j])){if(!paths(socks[i],socks[j]).some(([m,k])=>power(k+d)))throw Error("short");short++}
const tests=[],exceptions=[];
for(const [a,b] of [[1,1],[1,2],[1,3],[1,4],[1,5],[1,6],[2,2],[2,3],[2,4],[2,5],[2,6]]){
 let total=0,closed=0,by=new Map();
 for(let i=0;i<socks.length;i++)for(let j=i+1;j<socks.length;j++){
 let x=socks[i],y=socks[j];if(a%2===parity(x,y))continue;
 for(let k=0;k<socks.length;k++)for(let l=k+1;l<socks.length;l++){
 let z=socks[k],w=socks[l];if(b%2===parity(z,w)||new Set([x,y,z,w]).size<4||(a===b&&i>k))continue;total++;
 let hit=false;for(let [s,t] of [[z,w],[w,z]]){outer:for(let [m1,k1] of paths(x,s))for(let [m2,k2] of paths(y,t))if(!(m1&m2)&&power(k1+k2+a+b)){hit=true;break outer}if(hit)break}
 if(hit)closed++;else {if(a!==2||b!==6)throw Error("short pair");const key=x+","+y;if(!by.has(key))by.set(key,[]);by.get(key).push([z,w])}
 }}
 if(a===2&&b===6)for(const [shared,allowed] of by){if(allowed.length>2||new Set(allowed.flat()).size!==2*allowed.length)throw Error("not matching");exceptions.push({shared,allowed})}
 tests.push({a,b,total,closed});
}
let layer=[];for(let p=0;p<=5;p++)for(let q=0;q<=5;q++){let A=2*p+4*q-1-2*Math.min(q,p+1),B=2*q+4*p-1-2*Math.min(p,q+1);if(p+q>=8){if(Math.max(A,B)<=14)throw Error("eight possible");layer.push({p,q,A,B})}}
return {socks,short,tests,exceptions,layer};
}
function run(){return {exterior:[8,9,10,11].map(search),prism:prismControl()}}
if(typeof module!=="undefined")module.exports=run;
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));