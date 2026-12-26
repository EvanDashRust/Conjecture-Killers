function replay(){
const base=[[0,1,2],[1,3,4],[3,5,10],[4,5,6],[6,7,8],[2,7,9],[8,9,11]],cols=base.concat([[6,12,13],[0,12,14],[13,14,15]]);
let rows=Array.from({length:16},()=>[]);cols.forEach((c,i)=>c.forEach(r=>rows[r].push(i)));let real=rows.map((r,i)=>r.length>1?i:-1).filter(i=>i>=0),idx=new Map(real.map((r,i)=>[r,10+i])),g=Array.from({length:23},()=>[]);cols.forEach((c,i)=>c.forEach(r=>{if(idx.has(r)){let j=idx.get(r);g[i].push(j);g[j].push(i)}}));
let socks=g.map((r,i)=>r.length===2?i:-1).filter(i=>i>=0),exceptions=[],tested=0;
for(let i=0;i<socks.length;i++)for(let j=i+1;j<socks.length;j++){let x=socks[i],y=socks[j],p=(x<10)!==(y<10)?1:0,lens=new Set();function dfs(u,m,k){if(u===y){lens.add(k);return}for(let v of g[u])if(!(m>>v&1))dfs(v,m|1<<v,k+1)}dfs(x,1<<x,0);for(let d=1;d<=6;d++)if(d%2===p){tested++;if(![...lens].some(l=>[4,8,16,32].includes(l+d))){if(d!==1||!g[x].includes(y))throw Error("unclosed return");exceptions.push([x,y,d])}}}
const flip=[0,5,6,4,3,1,2];
function triplesGraph(cs){let E=[];for(let i=0;i<cs.length;i++)for(let j=i+1;j<cs.length;j++)if(cs[i].some(r=>cs[j].includes(r)))E.push([i,j]);return E}
let es=triplesGraph(base),edgeSet=new Set(es.map(e=>e.join(",")));if(es.some(e=>!edgeSet.has(e.map(i=>flip[i]).sort((a,b)=>a-b).join(","))))throw Error("flip");
const neighbor1=[0,5,7],neighbor2=neighbor1.map(i=>i<7?flip[i]:8);
if(!neighbor1.some(i=>neighbor2.includes(i)))throw Error("4 cycle");
return{physicalParts:[10,13],sockets:[socks.filter(i=>i<10),socks.filter(i=>i>=10)],tested,existingEdgeExceptions:exceptions,flip,otherAnchorAtFirst:neighbor1,otherAnchorAtSecond:neighbor2}
}
if(typeof module!=="undefined")module.exports=replay;
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(replay(),null,2));