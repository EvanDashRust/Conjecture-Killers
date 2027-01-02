// Pass931 exact spare paths and closure matrices.
const assert=(b,m)=>{if(!b)throw Error(m)};
let paths=0,entries=0,links=0;
for(let mask=0;mask<4;mask++){
 const n=7+(mask&1?1:0)+(mask&2?1:0),g=Array.from({length:n},()=>[]);
 const e=(a,b)=>{g[a].push(b);g[b].push(a);};
 for(let i=0;i<5;i++)e(i,(i+1)%5);e(0,5);e(4,6);
 let k=7;if(mask&1){e(k,1);e(k,2);k++;}if(mask&2){e(k,2);e(k,3);}
 const len=new Set();function dfs(q){if(q.at(-1)===6){len.add(q.length-1);return;}for(const x of g[q.at(-1)])if(!q.includes(x))dfs(q.concat(x));}dfs([5]);
 assert(len.has(3)&&len.has(6)&&(!mask||len.has(7))&&(mask!==3||len.has(8)),"spare prices");paths+=len.size;
}
const M={p:[[2,5],[3,4]],c:[[3,4],[2,5]],w:[[3,4],[3,4]],u:[[3,4,5,6],[4,5]],z:[[4,5],[3,4,5,6]]};
for(const prices of [[3,6],[3,6,7]])for(const x of Object.keys(M))for(const y of Object.keys(M)){
 const V=new Set();for(let h=0;h<2;h++)for(let k=0;k<2;k++)for(const a of M[x][h])for(const b of M[y][k])for(const r of h===k?[0]:prices)V.add(a+b+r);
 const allowed=Array.from({length:10},(_,i)=>i+1).filter(d=>![...V].some(e=>[4,8,16,32].includes(d+e)));
 const expected=x==="u"&&y==="z"||x==="z"&&y==="u"?[10]:prices.length===2&&(x===y&&(x==="p"||x==="c"))?[3]:[];
 assert(allowed.join(",")===expected.join(","),"matrix");entries++;
 if(["p","c"].includes(x)&&["p","c"].includes(y))for(let d=6;d<=8;d++){assert(!allowed.includes(d),"two compatible links");links++;}
}
console.log(JSON.stringify({paths,entries,links}));