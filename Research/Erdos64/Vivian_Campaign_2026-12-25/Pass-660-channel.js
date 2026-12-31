console.log(JSON.stringify((()=>{
// Independent Pass 660 replay of separated K3,5 using DSU connectivity, explicit row/column permutations.
// Layout stores row orders of column indices then column orders of row indices.
const perms=a=>a.length?a.flatMap((x,i)=>perms(a.slice(0,i).concat(a.slice(i+1))).map(y=>[x,...y])):[[]];
const seq=n=>Array.from({length:n},(_,i)=>i);
function masks(n){let out=[];for(let mask=1;mask<2**(3*n);mask++){let count=0,deg=Array(3+n).fill(0);for(let i=0;i<3*n;i++)if(mask>>i&1){count++;deg[Math.floor(i/n)]++;deg[3+i%n]++;}if(count<=8&&deg.every(x=>x%2===0))out.push({mask,count});}return out.sort((a,b)=>a.count-b.count||a.mask-b.mask);}
function check(n,R,C,mask){let O=[];for(let i=0;i<3;i++)for(let j of R[i])if(mask>>(i*n+j)&1)O.push(2*(i*n+j));for(let j=0;j<n;j++)for(let i of C[j])if(mask>>(i*n+j)&1)O.push(2*(i*n+j)+1);
let L=O.length,pos=new Int8Array(6*n),parent=new Int8Array(L);for(let i=0;i<L;i++){pos[O[i]]=i;parent[i]=i}const root=x=>{while(parent[x]!==x)x=parent[x];return x};function join(x,y){x=root(x);y=root(y);if(x!==y)parent[x]=y;}
for(let i=0;i<L;i++)if(!(O[i]&1))join(i,pos[O[i]^1]);for(let i=1;i<L-1;i+=2)join(i,i+1);
let x=root(0);for(let i=1;i<L;i++)if(root(i)!==x)return false;return true;}
function run(n,previous){let ms=masks(n), p3=perms([0,1,2]),p=perms(seq(n)),seen=0,counts={4:0,6:0,8:0},bad=[];function test(R,C){seen++;let m=ms.find(z=>check(n,R,C,z.mask));if(m)counts[m.count]=(counts[m.count]||0)+1;else bad.push({R,C});}
if(!previous){for(let a of p)for(let b of p)for(let c of p)for(let x of p3)for(let y of p3)for(let z of p3)test([a,b,c],[x,y,z]);}
else for(let {R,C}of previous){for(let i=0;i<n;i++)for(let j=0;j<n;j++)for(let k=0;k<n;k++)for(let z of p3){let insert=(L,p)=>L.slice(0,p).concat([n-1],L.slice(p));test([insert(R[0],i),insert(R[1],j),insert(R[2],k)],C.concat([z]));}}
return {n,maskCount:ms.length,seen,counts,bad};}
const a=run(3),b=run(4,a.bad),c=run(5,b.bad);
return {results:[a,b,c].map(x=>({...x,bad:x.bad.length})),bad4:b.bad};
})(),null,2));
