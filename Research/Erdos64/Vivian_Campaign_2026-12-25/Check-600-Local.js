"use strict";
function lists(total,k,lo=2){if(k===1)return total>=lo?[[total]]:[];let out=[];for(let g=lo;g<=total-(k-1)*lo;g++)for(let a of lists(total-g,k-1,lo))out.push([g,...a]);return out;}
function canon(a){let vals=[];for(let b of [a,[...a].reverse()])for(let i=0;i<b.length;i++)vals.push(b.slice(i).concat(b.slice(0,i)).join(","));return vals.sort()[0]===a.join(",");}
function graph(g){let m=g.reduce((a,b)=>a+b,0),r=g.length;let adj=Array.from({length:m+1},()=>new Set());function edge(a,b){adj[a].add(b);adj[b].add(a);}
 for(let i=0;i<m;i++)edge(i,(i+1)%m);let ends=[0];for(let i=0;i<r-1;i++)ends.push(ends[i]+g[i]);for(let i=0;i<r/2;i++)edge(ends[i],ends[i+r/2]);
 let ports=Array.from({length:m},(_,i)=>i).filter(i=>!ends.includes(i));return {m,adj,ports,ends};}
function dyadic(adj,lim){let n=adj.length,ds=[4,8,16,32].filter(x=>x<=n&&x<=lim),out=[];for(let d of ds){let found=null;for(let v=0;v<n&&!found;v++){let p=[v],seen=new Set(p);function dfs(u){if(p.length===d){if(adj[u].has(v))found=[...p];return;}for(let w of adj[u])if(w>v&&!seen.has(w)&&!found){p.push(w);seen.add(w);dfs(w);seen.delete(w);p.pop();}}dfs(v);}if(found)out.push({d,cycle:found});}return out;}
let base=0,baseValid=0,pairs=0,pass=[],failed=0,withGood=[];
for(let r of [2,4])for(let m=2*r;m<=4+3*r;m++)for(let g of lists(m,r))if(canon(g)){
 base++;let {adj,ports}=graph(g);if(dyadic(adj,m).length)continue;baseValid++;
 for(let i=0;i<ports.length;i++)for(let j=i+1;j<ports.length;j++){
  pairs++;let x=ports[i],y=ports[j],a=adj.map(s=>new Set(s));for(let p of ports)if(p!==x&&p!==y){a[p].add(m);a[m].add(p);}
  let ds=dyadic(a,m+1); if(ds.length){failed++;continue;}
  let prices=new Set(),path=[x],seen=new Set(path);function dfs(u){if(u===y){prices.add(path.length-1);return;}for(let v of adj[u])if(v<m&&!seen.has(v)){path.push(v);seen.add(v);dfs(v);seen.delete(v);path.pop();}}dfs(x);
  let P=[...prices].sort((a,b)=>a-b);let obj={g,x,y,ports,prices:P,powerExit:P.includes(2)||P.includes(6)};pass.push(obj);if(obj.powerExit)withGood.push(obj);
 }
}
console.log(JSON.stringify({base,baseValid,pairs,failed,surviving:pass,withGood},null,2));
