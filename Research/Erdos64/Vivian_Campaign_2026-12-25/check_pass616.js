// Small complete labeled-core replay, no upstream scripts.
const pc=x=>{let c=0;while(x){x&=x-1;c++}return c},add=(A,u,v)=>{A[u]|=1<<v;A[v]|=1<<u};
function connected(A,s=-1){let f=(1<<A.length)-1;if(s>=0)f^=1<<s;let v=0,q=f&-f;while(q){let b=q&-q;q^=b;if(v&b)continue;v|=b;q|=A[31-Math.clz32(b)]&f&~v}return v===f}
function dyad(A){for(let i=0;i<A.length;i++)for(let j=0;j<i;j++)if(pc(A[i]&A[j])>=2)return true;
function dfs(u,s,v,d){if(d===8)return !!(A[u]>>s&1);let q=A[u]&~v&(-1<<(s+1));while(q){let b=q&-q;q^=b;if(dfs(31-Math.clz32(b),s,v|b,d+1))return true}return false}
if(A.length>=8)for(let i=0;i<A.length;i++)if(dfs(i,i,1<<i,1))return true;return false}
for(let n=2;n<=6;n++){let R={n,bare:0,matched:0,coreHighRule:0,expanded2conn:0,surviving:0},es=[];for(let i=0;i<n;i++)for(let j=0;j<i;j++)es.push([i,j]);
for(let mask=0;mask<(1<<es.length);mask++){let A=Array(n).fill(0);for(let i=0;i<es.length;i++)if(mask>>i&1)add(A,...es[i]);let d=A.map(pc);if(d.includes(0)||d.filter(x=>x===1).length>1||dyad(A))continue;R.bare++;
let ls=d.findIndex(x=>x===1);for(let s=0;s<n;s++){if(d[s]!==1&&d[s]!==2)continue;if(ls>=0&&s!==ls)continue;
let forced=d.map((x,i)=>i===s?x===1:x===2),forbid=d.map((x,i)=>i===s&&x===2);
function match(mask,arr){if(!mask){R.matched++;let degree=d.slice();for(let [u,v] of arr){degree[u]++;degree[v]++}
if(degree.some((x,i)=>x<(i===s?2:3))||degree[s]!==2)return;
for(let i=0;i<n;i++)if(degree[i]>=4)for(let j=0;j<i;j++)if((A[i]>>j&1)&&degree[j]>=4)return;
if(arr.some(([u,v])=>degree[u]>=4&&degree[v]>=4)||arr.reduce((z,r)=>z+r[2]-1,0)<2)return;R.coreHighRule++;
let B=A.slice(),marks=[];for(let [u,v,w] of arr){let first=B.length;B.push(0);marks.push(first);add(B,u,first);if(w===3){let second=B.length;B.push(0);marks.push(second);add(B,first,second);add(B,second,v)}else add(B,first,v)}
if(!connected(B))return;for(let i=0;i<B.length;i++)if(!connected(B,i))return;R.expanded2conn++;
let z=B.length;B.push(0);for(let x of marks)add(B,z,x);if(!dyad(B)){R.surviving++;throw Error(JSON.stringify({A,s,arr}))}return;}
let bit=mask&-mask,i=31-Math.clz32(bit),rm=mask^bit;if(!forced[i])match(rm,arr);if(forbid[i])return;
for(let jj=rm;jj;jj&=jj-1){let b=jj&-jj,j=31-Math.clz32(b);if(forbid[j])continue;for(let w=2;w<=3;w++){if(w===3&&(A[i]>>j&1))continue;arr.push([i,j,w]);match(rm^b,arr);arr.pop()}}}
match((1<<n)-1,[])}}
console.log(JSON.stringify(R))}
const gcd=(x,y)=>y===0?x:gcd(y,x%y);
let rows=[];for(let c=5;c<=40;c++){if([8,16,32].includes(c))continue;const g=gcd(c,4),l=c/g;let cap=g*Math.floor(2*l/3);rows.push({c,g,l,maxEndpointUpper:cap,minimumNonend:c-cap});if(l<3)throw Error('bad orbit')}
console.log(JSON.stringify({cycleRows:rows.length,rows}));
