// Independent four-pole small-order enumeration and limited seeded sample; no external dependencies.
console.log(JSON.stringify((()=>{
// Independent small four-pole spectrum enumeration.
function assert(x,m){if(!x)throw Error(m);}
function permutations(a){let out=[];function rec(left,p){if(!left.length){out.push(p);return;}for(let i=0;i<left.length;i++)rec(left.filter((_,j)=>i!==j),[...p,left[i]]);}rec(a,[]);return out;}
function cubic(k){let E=[],out=[],seen=new Set(),perms=permutations(Array.from({length:k},(_,i)=>i));function key(E){return E.map(([a,b])=>Math.min(a,b)*k+Math.max(a,b)).sort((a,b)=>a-b).join(",");}
 function rec(ds){let v=ds.findIndex(d=>d>0);if(v<0){let K=key(E);if(seen.has(K))return;for(let p of perms)seen.add(key(E.map(([a,b])=>[p[a],p[b]])));out.push(E.map(e=>e.slice()));return;}let d=ds[v];function choose(left,min,ns,es){if(!left){let old=ns[v];ns[v]=0;E.push(...es);rec(ns);E.splice(E.length-es.length);ns[v]=old;return;}for(let u=min;u<k;u++)if(ns[u]){ns[u]--;choose(left-1,u,ns,[...es,[v,u]]);ns[u]++;}}choose(d,v+1,ds,[]);}rec(Array(k).fill(3));return out;}
function expand(k,E,S){const n=k+4,A=Array(n).fill(0);let v=k;function add(a,b){if(A[a]>>b&1)return false;A[a]|=1<<b;A[b]|=1<<a;return true;}for(let i=0;i<E.length;i++){let [a,b]=E[i];for(let j=0;j<S[i];j++){add(a,v);a=v++;}if(!add(a,b))return null;}return A;}
function bits(x){let v=[];while(x){let a=31-Math.clz32(x&-x);v.push(a);x&=x-1;}return v;}
function count(x){let c=0;while(x){x&=x-1;c++;}return c;}
function valid(A,k){let n=A.length,full=(1<<n)-1;for(let i=0;i<n;i++){let allowed=full^(1<<i),s=allowed&-allowed;while(true){let t=s;for(let v of bits(s))t|=A[v]&allowed;if(t===s)break;s=t;}if(s!==allowed)return false;}
 for(let v=0;v<n;v++){function rec(w,used,depth){if((depth===4||depth===8)&&(A[w]>>v&1))return true;if(depth===8)return false;for(let u of bits(A[w]&~used))if(u>v&&rec(u,used|(1<<u),depth+1))return true;return false;}if(rec(v,1<<v,1))return false;}
 // Any cut of size at most two with no port is caught by deleting <=2 edges.
 let E=[];for(let u=0;u<n;u++)for(let v of bits(A[u]))if(v>u)E.push([u,v]);
 const ports=full^((1<<k)-1);for(let i=0;i<E.length;i++)for(let j=i;j<E.length;j++){
 let [a,b]=E[i],[c,d]=E[j];let Z=A.slice();Z[a]&=~(1<<b);Z[b]&=~(1<<a);Z[c]&=~(1<<d);Z[d]&=~(1<<c);let seen=ports;
 while(true){let t=seen;for(let v of bits(seen))t|=Z[v];if(t===seen)break;seen=t;}if(seen!==full)return false;
 }
 return true;}
function spec(A,k){let out=[];for(let a=k+1;a<k+4;a++){let [b,c]=[k+1,k+2,k+3].filter(v=>v!==a),S=new Set();function walk1(v,m,l){if(v===a){function walk2(w,N,d){if(w===c){S.add(l+d);return;}for(let u of bits(A[w]&~N))walk2(u,N|(1<<u),d+1);}walk2(b,m|(1<<b),0);return;}for(let u of bits(A[v]&~(m|(1<<b)|(1<<c))))walk1(u,m|(1<<u),l+1);}walk1(k,1<<k,0);out.push([...S].sort((a,b)=>a-b));}return out;}
let results=[],counter=null,firstCounter=null;function examine(A,k,source){if(!A||!valid(A,k))return false;let ss=spec(A,k);for(let i=0;i<3;i++){let S=ss[i];if(!S.length)continue;assert(S.length>1,"singleton");assert(S.some((v,j)=>j>0&&v-S[j-1]<=2),"step fails");let top=S[S.length-1]-S[S.length-2];if(top>2&&!counter)counter={k,source,i,S,E:A.map((m,j)=>bits(m).filter(v=>v>j).map(v=>[j,v])).flat()};if(S[1]-S[0]>2&&!firstCounter)firstCounter={k,source,i,S};}return ss;}
for(let k of [2,4,6]){let sk=cubic(k),valids=0,menus=0,maxTop=0,maxGap=0,topCounts={};for(let E of sk){let S=Array(E.length).fill(0);function rec(count,i){if(!count){let x=examine(expand(k,E,S),k,"exhaustive");if(x){valids++;for(let a of x)if(a.length){menus++;let g=a[a.length-1]-a[a.length-2];maxTop=Math.max(maxTop,g);topCounts[g]=(topCounts[g]||0)+1;for(let j=1;j<a.length;j++)maxGap=Math.max(maxGap,a[j]-a[j-1]);}}return;}for(let j=i;j<S.length;j++){S[j]++;rec(count-1,j);S[j]--;}}rec(4,0);}results.push({k,sk:sk.length,valids,menus,maxTop,maxGap,topCounts});}
let seed=324;function rand(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;seed>>>=0;return seed%n;}
function shuffle(a){for(let i=a.length-1;i>0;i--){let j=rand(i+1);[a[i],a[j]]=[a[j],a[i]];}return a;}
let random=[];for(let k of [8,10,12,14,16]){let validCount=0,menus=0,maxTop=0,maxGap=0,topCounts={};for(let it=0;it<5000;it++){let stubs=shuffle(Array.from({length:3*k},(_,i)=>Math.floor(i/3))),E=[];let loop=false;for(let j=0;j<stubs.length;j+=2){if(stubs[j]===stubs[j+1]){loop=true;break;}E.push([stubs[j],stubs[j+1]]);}if(loop)continue;let S=Array(E.length).fill(0);for(let j=0;j<4;j++)S[rand(E.length)]++;let A=expand(k,E,S);let x=examine(A,k,"random:"+it);if(x){validCount++;for(let a of x)if(a.length){menus++;let g=a[a.length-1]-a[a.length-2];maxTop=Math.max(maxTop,g);topCounts[g]=(topCounts[g]||0)+1;for(let j=1;j<a.length;j++)maxGap=Math.max(maxGap,a[j]-a[j-1]);}}if(counter)break;}random.push({k,validCount,menus,maxTop,maxGap,topCounts});if(counter)break;}return {results,random,counter,firstCounter};
})(),null,2));
