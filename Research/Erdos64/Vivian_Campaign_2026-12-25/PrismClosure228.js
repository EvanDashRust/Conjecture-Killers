function run(){
const c=[[0,1,2],[1,3,4],[3,5,10],[4,5,6],[6,7,8],[2,7,9],[8,9,11],[0,9,12],[0,3,13],[5,8,14]];
const g=Array.from({length:20},()=>[]);for(let i=0;i<10;i++)for(let r of c[i])if(r<10){g[i].push(10+r);g[10+r].push(i)}
const socks=g.map((x,i)=>x.length===2?i:-1).filter(i=>i>=0),pm={};for(let x of socks)for(let y of socks)if(x<y){let arr=[];function dfs(u,m,k){if(u===y){arr.push([m,k]);return;}for(let v of g[u])if(!(m>>v&1))dfs(v,m|1<<v,k+1)}dfs(x,1<<x,0);pm[x+","+y]=arr}
const power=x=>x>=4&&(x&(x-1))===0;
function paths(x,y){return pm[[x,y].sort((a,b)=>a-b).join(",")]}
function closure(e,f,a,b){let [x,y]=e,[z,w]=f;for(let [s,t] of [[z,w],[w,z]])for(let [m1,k1] of paths(x,s))for(let [m2,k2] of paths(y,t))if(!(m1&m2)&&power(k1+k2+a+b))return true;return false}
const same=[],opp=[];for(let i=0;i<10;i++)for(let j=i+1;j<10;j++)((socks[i]<10)===(socks[j]<10)?same:opp).push([socks[i],socks[j]]);
const single=[];for(const [pairs,lengths] of [[same,[2,4,6,8,10]],[opp,[1,3,5,7]]])for(let d of lengths){let allowed=pairs.filter(([x,y])=>!paths(x,y).some(([m,l])=>power(l+d)));single.push({d,total:pairs.length,allowed});if(d===7){if(allowed.length!==5||new Set(allowed.flat()).size!==10)throw Error("seven matching")}else if(allowed.length)throw Error("unexpected single exception")}
function records(a,b){let e1=a%2?same:opp,e2=b%2?same:opp,total=0,closed=0,by=[];for(let i=0;i<e1.length;i++){let e=e1[i],allow=[];for(let j=0;j<e2.length;j++){let f=e2[j];if(a===b&&i>=j)continue;if(new Set([...e,...f]).size<4)continue;total++;if(closure(e,f,a,b))closed++;else allow.push(f)}if(allow.length)by.push({e,allow})}return {a,b,total,closed,by}}
const tables=[[3,3],[3,4],[3,5],[3,6],[4,4],[4,5],[5,5]].map(([a,b])=>records(a,b));
if(tables[0].total!==tables[0].closed||tables[1].total!==tables[1].closed)throw Error("short pairs");
const third5=tables.find(x=>x.a===3&&x.b===5);if(third5.by.length!==20||third5.by.some(x=>x.allow.length!==1))throw Error("3+5");
let best=0,families=[];function rec(cur,start){if(cur.length>best){best=cur.length;families=[]}if(cur.length===best)families.push(cur);for(let i=start;i<same.length;i++)if(cur.every(e=>new Set([...e,...same[i]]).size===4&&!closure(e,same[i],5,5)))rec([...cur,same[i]],i+1)}rec([],0);
if(best!==2)throw Error("5 families");
let bounds=[];for(let tau=0;tau<=2;tau++){let T=2-tau,a=10-tau,m=a-2;bounds.push({tau,T,internal:5*(a-2)-2*T,shared1:tau===2?30:5*(a-2)-2*T-4,rootEdge:4*m+5-2*T,noRootEdge:4*a-2*T-2})}
if(bounds.some(z=>Math.min(z.internal,z.shared1,z.rootEdge,z.noRootEdge)<29))throw Error("order bound")
return{socks,single,tables,maxFiveFamily:best,maxFiveFamilies:families,bounds}
}

function anchorOverlay(){
const base=[[0,1,2],[1,3,4],[3,5,10],[4,5,6],[6,7,8],[2,7,9],[8,9,11]];
const unions=[base.concat([[6,12,13],[0,12,14],[13,14,15]]),base.concat([[0,9,12]])];
const pop=x=>{let z=0;while(x){x&=x-1;z++}return z};
function info(cols){let n=cols.length,m=Math.max(...cols.flat())+1,rows=Array.from({length:m},()=>[]);for(let i=0;i<n;i++)for(let r of cols[i])rows[r].push(i);if(rows.some(r=>r.length>3))return null;
let span=new Map([[0,0]]);for(let i=0;i<n;i++){let z=cols[i].reduce((s,r)=>s|(1<<r),0);if(span.has(z))return null;for(let [x,s] of [...span])span.set(x^z,s|(1<<i))}
for(let z of span.keys())if(z!==0&&pop(z)<=2)return null;
for(let s=0;s<n;s++){function dfs(u,cm,rm,l){for(let r of cols[u])if(!(rm>>r&1))for(let v of rows[r]){if(v===s){if([2,4,8].includes(l))return true;continue}if(v>s&&!(cm>>v&1)&&l<8&&dfs(v,cm|1<<v,rm|1<<r,l+1))return true}return false}if(dfs(s,1<<s,0,1))return null}
let tris=[...span].filter(([z,s])=>pop(z)===3),hex=tris.filter(([z,s])=>pop(s)===3).map(([z,s])=>s),as=tris.filter(([z,s])=>pop(s)===7).map(([z,s])=>s),t=cols.map((_,i)=>hex.filter(h=>h>>i&1).length);return{n,m,hex,as,t}}
function options(cols,pairs){let m=Math.max(...cols.flat())+1,ret=[],tested=0;for(let p of pairs)for(let r=0;r<=m;r++)if(!p.includes(r)){tested++;let c=p.concat(r).sort((a,b)=>a-b),cs=cols.concat([c]),i=info(cs);if(i)ret.push({c,cs,i})}return{tested,ret}}
let out=[];for(let j=0;j<2;j++){let root=unions[j],A=options(root,[[0,3],[2,3]]),B=options(root,[[5,7],[4,8],[5,8]]),results=[],tested=A.tested+B.tested;
for(let a of A.ret){let z=options(a.cs,[[5,7],[4,8],[5,8]]);tested+=z.tested;for(let b of z.ret){if(b.i.t[2]===1&&b.i.t[1]===2&&b.i.t[3]===2)results.push({A:a.c,B:b.c,t:b.i.t,hex:b.i.hex,as:b.i.as,cols:b.cs})}}
out.push({j,root:info(root),tested,first:A.ret.map(a=>a.c),second:B.ret.map(a=>a.c),results})}
if(out[0].results.length||out[1].results.length!==1)throw Error("anchor closure");
return out;
}
function replay(){return {physical:run(),anchors:anchorOverlay()}}
if(typeof module!=="undefined")module.exports=replay;
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(replay(),null,2));
