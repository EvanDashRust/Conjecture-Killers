// Pass842 deterministic arithmetic and physical controls, not a minimum census.
const ck=(x,s)=>{if(!x)throw Error(s)},pow=x=>x>=2&&(x&(x-1))===0;
let packing=0,collisions=0;for(let L=1;L<=11;L++)for(let M of [1,2,4]){
 let P=[];for(let a=1;a<=M;a*=2)P.push(a);let a=[];
 function dfs(i){if(i===L){let E=a.map((p,j)=>({p,j})).filter(x=>x.p),l=new Set(E.map(x=>x.j-x.p)),r=new Set(E.map(x=>x.j+x.p-4*M));ck(l.size===E.length&&r.size===E.length&&[...l].every(x=>!r.has(x)),"endpoint pack");ck(2*E.length<=L+4*M-2,"packing count");packing++;return}a.push(0);dfs(i+1);a.pop();for(let p of P){if(a.some((q,j)=>q&&pow(p+q+i-j))){collisions++;continue}a.push(p);dfs(i+1);a.pop()}}
 dfs(0)
}
let seed=842;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32}
function graph(n){return Array.from({length:n},()=>new Set())}
function edge(G,a,b){G[a].add(b);G[b].add(a)}
function path(G,a,b){let out=[];function dfs(v,p,s){if(v===b){out.push(p);return}for(let w of G[v])if(!s.has(w)){s.add(w);dfs(w,[...p,w],s);s.delete(w)}}dfs(a,[a],new Set([a]));return out}
let strips=0,through=0,deficit=0,quota=0,cycles=0,duplicate=0,loops=0;
for(let z=0;z<240;z++){let n=7+z%4,G=graph(n);for(let i=1;i<n;i++)edge(G,i-1,i);for(let i=0;i<n;i++)for(let j=i+2;j<n;j++)if(rand()<.20)edge(G,i,j);let all=path(G,0,n-1),Q=all.reduce((x,y)=>x.length>y.length?x:y),P=Q.length-1,idx=new Map(Q.map((x,i)=>[x,i]));
 function k(G){return G.reduce((s,N,i)=>s+Math.max(0,(i===0||i===n-1?2:3)-N.size),0)}
 function low(G){return G.filter((N,i)=>i!==0&&i!==n-1&&N.size<3).length}
 for(let i=0;i<P-1;i++)for(let j=i+2;j<=P;j++){let H=G.map(N=>new Set(N)),inside=new Set(Q.slice(i+1,j)),B=new Set();
 for(let u of inside)for(let v of [...H[u]])if(!idx.has(v)||Math.abs(idx.get(u)-idx.get(v))!==1){H[u].delete(v);H[v].delete(u);if(!inside.has(v))B.add(v);}
 ck(k(H)<=k(G)+inside.size+3*B.size&&low(H)<=low(G)+inside.size+B.size,"distinct loss bound");deficit++;
 for(let p of path(H,0,n-1)){let hit=false;for(let a=1;a<p.length;a++)if((p[a-1]===Q[i]&&p[a]===Q[i+1])||(p[a]===Q[i]&&p[a-1]===Q[i+1]))hit=true;if(hit){let seq=Q.slice(i,j+1);ck(p.some((_,r)=>seq.every((v,t)=>p[r+t]===v)||seq.every((v,t)=>p[r+t]===seq[seq.length-1-t])),"forced segment");through++}}
 strips++}
}
for(let z=0;z<400;z++){let n=30+z%25,L=9,labels=5+z%5,G=graph(n+labels);for(let i=1;i<n;i++)edge(G,i-1,i);let records=[];
 for(let i=0;i<n;i++){if(rand()<.12)continue;let p=1<<(z%3===0?0:Math.floor(rand()*3)),y=n+Math.floor(rand()*labels),v=i,route=[i];for(let k=1;k<p;k++){let w=G.length;G.push(new Set());edge(G,v,w);v=w;route.push(v)}edge(G,v,y);route.push(y);records.push({i,p,y,route})}
 let selected=[];for(let start=0;start+L<=n;start+=L){let W=records.filter(r=>start<=r.i&&r.i<start+L),pair=null;for(let i=0;i<W.length&&!pair;i++)for(let j=i+1;j<W.length;j++)if(pow(W[i].p+W[j].p+W[j].i-W[i].i)){pair=[W[i],W[j]];break}if(!pair)continue;let [a,b]=pair,d=a.p+b.p+b.i-a.i,p=[...a.route].reverse();for(let x=a.i+1;x<=b.i;x++)p.push(x);p.push(...b.route.slice(1));ck(p.length===d+1&&p.every((x,k)=>!k||G[x].has(p[k-1])),"actual connector");quota++;
 if(a.y===b.y){ck(new Set(p.slice(0,-1)).size===d&&pow(d),"loop cycle");loops++;continue}
 let old=selected.find(r=>r.d===d&&((r.a===a.y&&r.b===b.y)||(r.b===a.y&&r.a===b.y)));if(old){let op=old.a===a.y?old.p:[...old.p].reverse(),cyc=[...op,...p.slice(1,-1).reverse()];ck(new Set(cyc).size===2*d&&pow(cyc.length)&&cyc.every((v,k)=>G[v].has(cyc[(k+1)%cyc.length])),"parallel cycle");duplicate++;continue}
 ck(selected.every(r=>p.slice(1,-1).every(v=>!r.p.slice(1,-1).includes(v))),"private connectors");selected.push({a:a.y,b:b.y,p,d});
 }
 for(let d of [4,8,16]){let E=selected.filter(x=>x.d===d);let H=graph(labels);for(let r of E)edge(H,r.a-n,r.b-n);
 function dfs(s,v,P,seen){for(let w of H[v]){if(w===s&&P.length>=4&&pow(P.length)&&P[1]<v){let C=[];for(let i=0;i<P.length;i++){let a=P[i]+n,b=P[(i+1)%P.length]+n,r=E.find(x=>(x.a===a&&x.b===b)||(x.a===b&&x.b===a));C.push(...(r.a===a?r.p:[...r.p].reverse()).slice(0,-1));}ck(new Set(C).size===d*P.length&&pow(C.length)&&C.every((v,k)=>G[v].has(C[(k+1)%C.length])),"quotient lift");cycles++;}else if(w>s&&!seen.has(w)){seen.add(w);dfs(s,w,[...P,w],seen);seen.delete(w)}}}
 for(let s=0;s<labels;s++)dfs(s,s,[s],new Set([s]));}
}
console.log(JSON.stringify({packing,collisions,strips,through,deficit,quota,loops,duplicate,cycles}));
