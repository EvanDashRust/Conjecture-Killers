function crossAudit(A,B,t,patterns,target){
const perms=[];function rec(p){if(p.length===t){perms.push(p);return}for(let j=0;j<t;j++)if(!p.includes(j))rec([...p,j])}rec([]);
const pop=(x)=>x.toString(2).replace(/0/g,"").length;
const slots=c=>c.flatMap((d,i)=>Array(d).fill(i));
function matchKey(p){return p.map(([a,b])=>[Math.min(a,b),Math.max(a,b)]).sort((x,y)=>x[0]-y[0]||x[1]-y[1]).map(x=>x.join(",")).join(";")}
const patternIndex=new Map(patterns.map((p,i)=>[matchKey(p),i]));
const pm=perms.map(p=>patterns.map(q=>patternIndex.get(matchKey(q.map(([a,b])=>[p[a],p[b]])))));
const connected=patterns.map(q=>patterns.map(r=>{let x=new Set(q.flat());if(x.size!==new Set(r.flat()).size||r.flat().some(i=>!x.has(i)))return false;let seen=new Set([q[0][0]]);for(let i=0;i<t;i++)for(let [a,b] of [...q,...r]){if(seen.has(a))seen.add(b);if(seen.has(b))seen.add(a)}return seen.size===x.size}));
const candidates=[];for(let i=0;i<patterns.length;i++)for(let j=0;j<patterns.length;j++)if(connected[i][j])candidates.push([i,j,2*patterns[i].length]);
candidates.sort((a,b)=>a[2]-b[2]);
function sums(x,y,c){for(let b=0;b<=31;b++)if((x>>>b)&1)for(let d of target){let k=d-c-b;if(k>=0&&k<=31&&((y>>>k)&1))return d}return 0}
let checked=0,invalid=0,valid=0,badByArity={},survivors=[],pairs=0,noSurvivor=0;
for(let a of A)for(let b of B){if(a.id>b.id&&A===B)continue;pairs++;let count=0;let as=slots(a.caps),bs=slots(b.caps);for(let u=0;u<perms.length;u++){checked++;let p=perms[u];if(new Set(p.map((v,i)=>as[i]+","+bs[v])).size<t){invalid++;continue}valid++;let reason=0;for(let [i,j,k] of candidates){let d=sums(a.masks[i], b.masks[pm[u][j]],k);if(d){reason=k;badByArity[k]=(badByArity[k]||0)+1;break}}
if(!reason){count++;survivors.push([a.id,b.id,p])}}if(!count)noSurvivor++;}
return {t,checked,invalid,valid,pairs,noSurvivor,badByArity,survivors}
}
function patterns(t){let out=[];function rec(i,used,ps){if(i===t){if(ps.length)out.push(ps);return}if(used.has(i)){rec(i+1,used,ps);return}rec(i+1,used,ps);for(let j=i+1;j<t;j++)if(!used.has(j))rec(i+1,new Set([...used,i,j]),[...ps,[i,j]])}rec(0,new Set(),[]);return out}
function normalizeGeneral(c,t){let ps=patterns(t),p4=[[[0,1],[2,3]],[[0,2],[1,3]],[[0,3],[1,2]]];let A=c.types.filter(a=>a.caps.reduce((x,y)=>x+y,0)===t).map(a=>{let s=a.caps.flatMap((d,i)=>Array(d).fill(i));return {...a,masks:ps.map(p=>p.length===1?a.P[s[p[0][0]]][s[p[0][1]]]:a.four[p4.findIndex(x=>JSON.stringify(x)===JSON.stringify(p))])}});return [A,ps]}

function literalCross(A,t,targets){
 const stubs=o=>o.caps.flatMap((d,i)=>Array(d).fill(i));
 const vals=m=>Array.from({length:32},(_,i)=>i).filter(i=>(m>>>i)&1);
 const patterns=[];for(let i=0;i<t;i++)for(let j=i+1;j<t;j++)patterns.push([i,j]);
 const P=A.map(o=>({id:o.id,roots:stubs(o),lengths:patterns.map(([i,j])=>vals(o.pair(i,j)))}));
 const index=Array.from({length:t},()=>Array(t));patterns.forEach(([i,j],k)=>index[i][j]=index[j][i]=k);
 let valid=0,invalid=0,checked=0,success=0,exceptional=[];
 for(let i=0;i<P.length;i++)for(let j=i;j<P.length;j++){let a=P[i],b=P[j];
  function visit(p,unused,edges){if(!unused.length){checked++;if(new Set(edges).size!==t){invalid++;return}valid++;for(let k=0;k<patterns.length;k++){let [u,v]=patterns[k],B=b.lengths[index[p[u]][p[v]]];if(a.lengths[k].some(x=>B.some(y=>targets.includes(x+y+2)))){success++;return}}exceptional.push([a.id,b.id,p]);return}
   for(let q of unused)visit([...p,q],unused.filter(x=>x!==q),[...edges,a.roots[p.length]+":"+b.roots[q]])}visit([],Array.from({length:t},(_,i)=>i),[]);
 }
 return {t,checked,invalid,valid,success,exceptional};
}
function literalEightVertexChecks(c,exceptional){
 let D=new Map(c.types.map(a=>[a.id,a])),result=[];
 for(let [a,b,p] of exceptional){let A=D.get(a),B=D.get(b);if(A.example.state!==0||B.example.state!==0)throw Error("nonempty physical state");
 let vs=o=>Array.from({length:1+Math.max(...o.example.rootEdges.flat(),...o.example.roots)},(_,i)=>i).filter(i=>o.example.actual>>i&1);
 let VA=vs(A),VB=vs(B),offset=VA.length,n=VA.length+VB.length;
 let E=[...A.example.rootEdges.map(([u,v])=>[VA.indexOf(u),VA.indexOf(v)]),...B.example.rootEdges.map(([u,v])=>[offset+VB.indexOf(u),offset+VB.indexOf(v)])],s=o=>o.caps.flatMap((d,i)=>Array(d).fill(o.example.roots[i])),aS=s(A),bS=s(B);
 let cut=p.map((v,i)=>[VA.indexOf(aS[i]),offset+VB.indexOf(bS[v])]);E.push(...cut);
 const adj=Array.from({length:n},()=>[]);for(let [u,v] of E){adj[u].push(v);adj[v].push(u)}if(adj.some(x=>x.length<3||new Set(x).size!==x.length))throw Error("not simple min3");
 let cycles=[],seen=new Set;for(let s=0;s<n;s++){function go(path){let u=path.at(-1);for(let v of adj[u]){if(v===s&&path.length>=3&&path[1]<u){let k=path.join(",");if(!seen.has(k)){seen.add(k);if([4,8,16].includes(path.length)){let cross=path.reduce((z,x,i)=>z+Number((x<offset)!==(path[(i+1)%path.length]<offset)),0);cycles.push({path,cross});}}}else if(v>s&&!path.includes(v))go([...path,v])}}go([s]);}
 if(cycles.length===0||cycles.some(x=>x.cross===2)||!cycles.some(x=>x.cross===4))throw Error("literal exceptional witness mismatch");
 result.push({a,b,p,n,edges:E,cycle:cycles.find(x=>x.cross===4).path,cycleCounts:cycles.reduce((z,x)=>(z[x.path.length+":"+x.cross]=(z[x.path.length+":"+x.cross]||0)+1,z),{})});
 }return result;
}
const fs=require("fs");
const g=JSON.parse(fs.readFileSync(process.argv[2]||"GeneralSmallPoleSubstitutionResults.json","utf8")).catalogue;
const c=JSON.parse(fs.readFileSync(process.argv[3]||"TriangleFreeTw6FiveSixPortProfiles.json","utf8")).catalogue;
const primary=[3,4].map(t=>{let [A,P]=normalizeGeneral(g,t);return crossAudit(A,A,t,P,[4,8,16,32])});
for(let t of [5,6]){let A=c.types.filter(o=>o.caps.reduce((x,y)=>x+y,0)===t);primary.push(crossAudit(A,A,t,c.patterns[t],[4,8,16]))}
const independent=(function(g,c){
const direct=[];
for(let t of [3,4]){let A=g.types.filter(o=>o.caps.reduce((a,b)=>a+b,0)===t).map(o=>{let s=o.caps.flatMap((d,i)=>Array(d).fill(i));return {...o,pair:(i,j)=>o.P[s[i]][s[j]]}});direct.push(literalCross(A,t,[4,8,16,32]))}
for(let t of [5,6]){let index=new Map(c.patterns[t].map((p,i)=>[JSON.stringify(p),i]));let A=c.types.filter(o=>o.caps.reduce((a,b)=>a+b,0)===t).map(o=>({...o,pair:(i,j)=>o.masks[index.get(JSON.stringify([[i,j]]))]}));direct.push(literalCross(A,t,[4,8,16]))}
return {direct,physical:literalEightVertexChecks(c,direct[3].exceptional)}})(g,c);
for(let i=0;i<4;i++)if(primary[i].valid!==independent.direct[i].valid||primary[i].invalid!==independent.direct[i].invalid||primary[i].badByArity[2]!==independent.direct[i].success||independent.direct[i].exceptional.length)throw Error("cross-audit mismatch");
console.log(JSON.stringify({primary,independent},null,2));
