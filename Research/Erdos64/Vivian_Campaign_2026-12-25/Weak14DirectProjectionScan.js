// Exact direct-projection scale checks and a singleton-square countercontrol.
const fs=require("node:fs"),path=require("node:path"),R=JSON.parse(fs.readFileSync(path.join(__dirname,"Weak14ResidualData.json"),"utf8")).profiles,M=JSON.parse(fs.readFileSync(path.join(__dirname,"Weak14ContactData.json"),"utf8")).full,W=JSON.parse(fs.readFileSync(path.join(__dirname,"Weak14SingletonSquareWitness.json"),"utf8"));
const mask=a=>a.reduce((m,x)=>m|1n<<BigInt(x+1),0n),vals=x=>{let r=[];for(;x;x&=x-1n)r.push((x&-x).toString(2).length-1);return r},pop=x=>{let n=0;for(;x;x&=x-1n)n++;return n},min=A=>{let r=[];for(let [,x] of [...new Set(A)].map(x=>[pop(x),x]).sort((a,b)=>a[0]-b[0]))if(!r.some(y=>(x&y)===y))r.push(x);return r},sum=(x,y)=>{let z=0n;for(let a of vals(y))z|=x<<BigInt(a);return z};
let U=min(R.flatMap(q=>q.M.map(mask))),A=[];for(let b of [3,4])for(let q of M[b])for(let i=0;i<b;i++)for(let j=i+1;j<b;j++)A.push(mask(q.s[i+"-"+j]));
for(let i=0;i<U.length;i++)for(let j=i;j<U.length;j++)if(!(sum(U[i],U[j])&(1n<<16n)))throw Error("unmerged direct dyadic stride");
let C=min(A),P=min(C.flatMap(x=>C.map(y=>sum(x,y))));for(let x of P){
 let a=vals(x),m=-Infinity;for(let i=0,j=0;i<a.length;i=j+1){j=i;while(j+1<a.length&&a[j+1]===a[j]+1)j++;if(a[j]-a[i]>=5)m=Math.max(m,a[j]-2*a[i])}if(m<0)throw Error("absorbed direct interval seed")}
for(let x of A){let a=vals(x);if(a.at(-1)-2*a[0]<0||a.slice(1).some((v,i)=>v-a[i]>6))throw Error("absorbed turn extrema")}
function cycles(G){let result=new Set,count=0;for(let s=0;s<G.adj.length;s++){function rec(v,m,l){for(let u of G.adj[v]){if(u===s){if(l>=2){result.add(l+1);count++}continue}if(u<s||m&(1n<<BigInt(u)))continue;rec(u,m|(1n<<BigInt(u)),l+1)}}rec(s,1n<<BigInt(s),0)}return {lengths:[...result].sort((a,b)=>a-b),count:count/2}}
const actual=cycles(W.ring);if(actual.lengths.some(x=>x>=4&&!(x&(x-1))))throw Error("witness dyadic");if(actual.count!==1054)throw Error("cycle count");
console.log(JSON.stringify({unmerged:U.length,unmergedPairs:U.length*(U.length+1)/2,absorbed:C.length,absorbedSeeds:P.length,singletonSquare:actual},null,2));
