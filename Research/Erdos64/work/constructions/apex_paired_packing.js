/* Checks a family of disjoint eligible forest P3s and leaf wedges solely
   through their union. The undecided portions of the forest are omitted. */
const fs = require("node:fs");
function decode(g6) {
  const n = g6.charCodeAt(0)-63, edges=[];
  let pos=0;
  for (let b=1;b<n;b++) for (let a=0;a<b;a++,pos++) {
    if ((g6.charCodeAt(1+Math.floor(pos/6))-63) & (1<<(5-pos%6))) edges.push([a,b]);
  }
  return [n,edges];
}
function search(n, edges, target, onWitness = null) {
  const N=n+edges.length, adj=Array.from({length:N},()=>[]);
  const add=(a,b,w)=>{adj[a].push([b,w]);adj[b].push([a,w]);};
  const pop=(a,b)=>{adj[a].pop();adj[b].pop();};
  edges.forEach(([a,b],i)=>{add(a,n+i,1);add(b,n+i,1);});
  const badNew=([a,b,w])=>{
    function dfs(x, seen, length) {
      for (const [y,l] of adj[x]) {
        if (seen & (1<<y)) continue;
        const next=length+l;
        if (y===b) {
          if (!(next & (next-1))) return true;
        } else if (dfs(y,seen|(1<<y),next)) return true;
      }
      return false;
    }
    return dfs(a,1<<a,w);
  };
  for (let i=0;i<edges.length;i++){
    const x=edges[i][0],y=n+i;
    adj[x].splice(adj[x].findIndex(a=>a[0]===y),1);
    adj[y].splice(adj[y].findIndex(a=>a[0]===x),1);
    const fail=badNew([x,y,1]);
    add(x,y,1); if(fail)return {calls:0,result:null};
  }
  const opts=[];
  for (let a=0;a<N;a++) for (let b=a+1;b<N;b++) {
    const w=4-Number(a>=n)-Number(b>=n);
    const leafMask=(a>=n?1<<a:0)|(b>=n?1<<b:0);
    const opt=[a,b,w,leafMask];
    if(!badNew(opt)) opts.push(opt);
  }
  let calls=0;
  function go(pool, chosen) {
    ++calls;
    if (chosen.length===target) { if (onWitness) { onWitness(chosen); return null; } return chosen; }
    if (chosen.length+pool.length<target) return null;
    for (let i=0;i<=pool.length-(target-chosen.length);i++) {
      const t=pool[i];
      add(t[0],t[1],t[2]);
      const remaining=pool.slice(i+1).filter(k=>!(k[3]&t[3])&&!badNew(k));
      const result=go(remaining,chosen.concat([t]));
      pop(t[0],t[1]);
      if (result!==null) return result;
    }
    return null;
  }
  const result=go(opts,[]);return {calls,result};
}
if (require.main===module){
  const totals=new Map();
  for(const line of fs.readFileSync(0,"utf8").trim().split(/\s+/)) {
    const [n,E]=decode(line);
    const target=Number(process.argv[2]);
    const {calls,result}=search(n,E,target);
    const key=`${n},${E.length},${target}`;
    if(!totals.has(key))totals.set(key,{types:0,survive:0,calls:0});
    const t=totals.get(key); t.types++;t.calls+=calls;
    if(result){t.survive++; if(t.survive===1)console.log("first labelled witness",key,line,JSON.stringify(result));}
  }
  for(const [key,t] of totals)console.log(key,JSON.stringify(t));
}
module.exports={decode,search};
