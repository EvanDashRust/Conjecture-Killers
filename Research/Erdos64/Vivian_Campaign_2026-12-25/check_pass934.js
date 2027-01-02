// Pass934 exact bare root-hub table and singleton classification controls.
const assert=(x,m)=>{if(!x)throw Error(m)};
const M={p:[[2,5],[3,4]],c:[[3,4],[2,5]],w:[[3,4],[3,4]]};
let table={},legCases=0,nearHubCases=0,flanks=0,routeChecks=0;
for(const x of Object.keys(M)){table[x]=[];for(let h=0;h<2;h++){
 const E=new Set(M[x][h]);for(const a of M[x][1-h])for(const r of [3,6])E.add(a+r);
 table[x][h]=Array.from({length:7},(_,i)=>i+1).filter(d=>![...E].some(a=>[4,8,16,32].includes(a+d)));legCases+=7;
}}
assert(JSON.stringify(table)===JSON.stringify({p:[[4,5],[2,6,7]],c:[[2,6,7],[4,5]],w:[[3],[3]]}),"leg table");
const patterns=[];
for(const [a,b] of [["p","c"],["p","w"],["c","w"]])for(let h=0;h<2;h++)for(const d of table[a][h])for(const e of table[b][h]){if(d===2||e===2)continue;if(d+e===8){patterns.push([a,b,h,d,e]);nearHubCases++;}}
assert(JSON.stringify(patterns)===JSON.stringify([["p","w",0,5,3],["c","w",1,5,3]]),"leg decompositions");
for(const [x,y,max] of [["p","c",8],["p","w",6],["c","w",6],["p","p",4],["c","c",4]]){
 const E=new Set();for(let h=0;h<2;h++)for(let k=0;k<2;k++)for(const a of M[x][h])for(const b of M[y][k])for(const r of h===k?[0]:[3,6])E.add(a+b+r);
 for(let d=1;d<=max;d++){if(x===y&&d===3)continue;assert([...E].some(a=>[4,8,16,32].includes(d+a)),"flank table");flanks++;}
}
for(let i=1;i<=7;i++)for(let j=1;j<=7;j++){assert(Math.min(i+8-j,8-i+j)<=8,"pair intersection");routeChecks++;}
const g=Array.from({length:7},()=>[]);const edge=(x,y)=>{g[x].push(y);g[y].push(x);};
for(let i=0;i<5;i++)edge(i,(i+1)%5);edge(0,5);edge(4,6);
for(const [q,len] of [[[5,0,1],2],[[1,0,4,6],3],[[1,2,3,4,6],4],[[2,1,0,4,6],4],[[2,3,4,0,5],4]]){
 assert(q.length-1===len&&q.slice(1).every((x,i)=>g[q[i]].includes(x))&&new Set(q).size===q.length,"old route");routeChecks++;
}
console.log(JSON.stringify({table,legCases,nearHubCases,flanks,routeChecks}));