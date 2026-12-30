// Pass 505: local band cross cap 3 in normalized units; contracted terminal cycles never tested.
const assert=(b,m)=>{if(!b)throw Error(m)};
const pop=n=>{let r=0;for(;n;n&=n-1)r++;return r};
let out=[];
function run(overlap){
 const m=overlap?3:4,X=[0,1],Y=overlap?[0,2]:[2,3],a=m,b=m+1;
 let count={types:0,base:0,direct:0,cycle:0,path:0,final:0,degree:0,conn:0,survivors:0},samples=[];
 for(let bits=0;bits<1<<(m-1);bits++){
  const phi=Array.from({length:m},(_,i)=>i?(bits>>(i-1))&1:0),types=[];
  for(let k=1;k<=2;k++)for(let z=0;z<1<<k;z++){
   let phases=Array.from({length:k},(_,i)=>(z>>i)&1);
   let masks=Array.from({length:1<<m},(_,i)=>i).filter(t=>pop(t)>=4-k);
   for(let A of masks)for(let B of k===1?[0]:masks){
    if(pop(A|B)<3||k===2&&(A>B||A===B&&phases[0]>phases[1]))continue;
    let ed=[];[A,B].slice(0,k).forEach((mask,j)=>{for(let i=0;i<m;i++)if(mask>>i&1)ed.push([i,m+2+j,phi[i]===phases[j]?2:1])});
    if(k===2)ed.push([m+2,m+3,phases[0]===phases[1]?2:1]);
    types.push({k,A,B,ed});
   }
  }
  count.types+=types.length;
  const adj=Array.from({length:12},()=>[]);for(let x of X)add(a,x,0);for(let y of Y)add(b,y,0);
  function add(u,v,w){adj[u].push([v,w]);adj[v].push([u,w])}
  function del(u,v){assert(adj[u].at(-1)[0]===v&&adj[v].at(-1)[0]===u,"undo");adj[u].pop();adj[v].pop()}
  const pow=n=>n>=2&&(n&(n-1))===0;
  function cycle(u,v,w){let bad=false;let seen=new Set([u]);function dfs(x,c){if(bad)return;if(x===v){if(pow(c+w))bad=true;return;}for(let [y,z] of adj[x])if(y!==a&&y!==b&&!seen.has(y)){seen.add(y);dfs(y,c+z);seen.delete(y)}}dfs(u,0);return bad;}
  function paths(){let ok=true,seen=new Set([a]);function dfs(x,c){if(!ok)return;if(x===b){if(c>3)ok=false;return}for(let [y,w] of adj[x])if(!seen.has(y)){seen.add(y);dfs(y,c+w);seen.delete(y)}}dfs(a,0);return ok;}
  function conn(lim,u,v){let s=0;while(s===u||s===v)s++;let seen=new Set([s]),q=[s];for(let l=0;l<q.length;l++){let x=q[l],ng=adj[x].map(z=>z[0]);if(x===a)ng.push(b);if(x===b)ng.push(a);for(let y of ng)if(y!==u&&y!==v&&!seen.has(y)){seen.add(y);q.push(y)}}return seen.size===lim-2}
  const pairs=[];for(let u=0;u<m;u++)for(let v=u+1;v<m;v++)pairs.push([u,v,phi[u]===phi[v]?[0,2]:[0,1,3]]);
  function direct(i,lim){
   count.direct++;if(i===pairs.length){count.final++;
    if(Array.from({length:lim},(_,u)=>u).some(u=>adj[u].length+((u===a||u===b)?1:0)<3)){count.degree++;return}
    for(let u=0;u<lim;u++)for(let v=u+1;v<lim;v++)if(!conn(lim,u,v)){count.conn++;return}
    count.survivors++;if(samples.length<10)samples.push({phi,lim,adj:adj.slice(0,lim).map(z=>z.slice())});return;
   }
   let [u,v,ws]=pairs[i];for(let w of ws){if(!w){direct(i+1,lim);continue}if(cycle(u,v,w)){count.cycle++;continue}add(u,v,w);if(paths())direct(i+1,lim);else count.path++;del(u,v)}
  }
  function rec(start,lim,usedSides,ncomp){
   count.base++;direct(0,lim);if(ncomp===(overlap?1:2))return;
   for(let j=start;j<types.length;j++){let t=types[j],masks=t.A|t.B,side=overlap?3:((masks&3)===3?1:0)|((masks&12)===12?2:0);
    if(side&usedSides)continue;
    let map=u=>u<m+2?u:lim+u-m-2,ee=t.ed.map(([u,v,w])=>[map(u),map(v),w]),i=0,ok=true;
    for(let [u,v,w] of ee){if(cycle(u,v,w)){count.cycle++;ok=false;break}add(u,v,w);i++}
    if(ok&&paths())rec(j+1,lim+t.k,usedSides|side,ncomp+1);else if(ok)count.path++;
    for(let k=i-1;k>=0;k--)del(ee[k][0],ee[k][1])
   }
  }
  rec(0,m+2,0,0);
 }
 return {overlap,count,samples};
}
let data=[run(false),run(true)];for(let d of data){console.log("Foot overlap "+d.overlap+"; "+JSON.stringify(d.count));assert(d.count.survivors===0,"small nonidentical band survived")};console.log("No capped 3-connected band of cross-price at most three with distinct foot sets survives the genuine-interior census.");
