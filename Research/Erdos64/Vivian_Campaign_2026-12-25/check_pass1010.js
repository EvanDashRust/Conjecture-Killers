// Pass 1010 deterministic colored-cycle switch and zero-chord metric controls.
function ck(x,m){if(!x)throw Error(m)}
const key=(a,b)=>Math.min(a,b)+','+Math.max(a,b),xor=(A,B)=>new Set([...A].filter(x=>!B.has(x)).concat([...B].filter(x=>!A.has(x))));
function match(a){if(!a.length)return [[]];let x=a[0],out=[];for(let i=1;i<a.length;i++)for(let M of match(a.slice(1,i).concat(a.slice(i+1))))out.push([[x,a[i]],...M]);return out}
function conn(E,s=null,t=null){let adj=new Map();for(let k of E){let [a,b]=k.split(',').map(Number);for(let [x,y] of [[a,b],[b,a]]){if(!adj.has(x))adj.set(x,[]);adj.get(x).push(y)}}if(!adj.size)return false;
 for(let [x,ys] of adj)if(ys.length!==((x===s||x===t)?1:2))return false;
 let r=[...adj.keys()][0],seen=new Set([r]),q=[r];for(let i=0;i<q.length;i++)for(let y of adj.get(q[i]))if(!seen.has(y)){seen.add(y);q.push(y)}return seen.size===adj.size&&(s===null||seen.has(s)&&seen.has(t));
}
let cases=0,shortcuts=0,four=0,metric=0;
for(let k of [4,6,8]){
 let n=3*k,marks=Array.from({length:k},(_,i)=>3*i),red=new Set(),blue=new Set();for(let i=0;i<n;i++)(Math.floor(i/3)%2?blue:red).add(key(i,(i+1)%n));
 for(let M of match(marks)){let F=new Set(M.map(([x,y])=>key(x,y))),P=new Set([...red,...F]),Q=new Set([...blue,...F]);if(!conn(P)||!conn(Q))continue;
 for(let [x,y] of M){let tail=key(x,y),s=n,t=n+1;let p=new Set(P),q=new Set(Q);p.delete(tail);q.delete(tail);for(let z of [p,q]){z.add(key(s,x));z.add(key(t,y));ck(conn(z,s,t),'original paths')}cases++;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
 let a1=Array.from({length:j-i-1},(_,z)=>i+z+1).filter(x=>marks.includes(x)).length,a2=k-a1-(marks.includes(i)?1:0)-(marks.includes(j)?1:0),ends=Number(marks.includes(i))+Number(marks.includes(j));
 let ok=Math.min(a1,a2)<=2-ends;if(!ok)continue;if(k===4)four++;
 // new ear with new internal vertex, not an existing edge.
 let E=new Set([key(i,n+2),key(j,n+2)]),A=new Set(E),B=new Set(E);for(let u=0;u<n;u++)(u>=i&&u<j?A:B).add(key(u,(u+1)%n));
 if(!conn(xor(p,A),s,t)&&!conn(xor(q,A),s,t)&&!conn(xor(p,B),s,t)&&!conn(xor(q,B),s,t))throw Error('short-arc exchange failed');
 shortcuts++;
 }
 }
 }
}
function floyd(a){for(let k=0;k<a.length;k++)for(let i=0;i<a.length;i++)for(let j=0;j<a.length;j++)a[i][j]=Math.min(a[i][j],a[i][k]+a[k][j]);return a}
for(let r of [[4,5,6,7],[1,2,19,4],[20,3,1,7],[2,2,2,2]]){
 let n=r.reduce((a,b)=>a+b,0),A=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?0:Infinity));
 for(let i=0;i<n;i++)A[i][(i+1)%n]=A[(i+1)%n][i]=1;let p=[0,r[0],r[0]+r[1],r[0]+r[1]+r[2]];for(let i=0;i<2;i++)A[p[i]][p[i+2]]=A[p[i+2]][p[i]]=0;floyd(A);
 for(let i=0;i<4;i++)for(let x=0;x<=r[i];x++)for(let y=x;y<=r[i];y++)if(2*(y-x)<=r[i]){ck(A[(p[i]+x)%n][(p[i]+y)%n]===y-x,'half-run metric');metric++}
}
console.log(JSON.stringify({cases,shortcuts,four,metric}));