function pairMenus(n,edges,ports=[0,1,2,3]){
 const adj=Array.from({length:n},()=>[]); for(const [u,v] of edges){adj[u].push(v);adj[v].push(u)}
 const menus=[]
 for(const [a,b,c,d] of [[ports[0],ports[1],ports[2],ports[3]],[ports[0],ports[2],ports[1],ports[3]],[ports[0],ports[3],ports[1],ports[2]]]){
 const lens=new Set(),pairs=[];
 function path2(u,used,l,arr,first){if(u===d){lens.add(l);if(pairs.length<200)pairs.push([first,arr,l]);return}for(const v of adj[u])if(!(used&(1<<v)))path2(v,used|(1<<v),l+1,[...arr,v],first)}
 function path1(u,used,l,arr){if(u===b){path2(c,used|(1<<c)|(1<<d),l, [c],arr);return}for(const v of adj[u])if(!(used&(1<<v))&&v!==c&&v!==d)path1(v,used|(1<<v),l+1,[...arr,v])}
 // d endpoint must not be marked on second path until reached
 function p2(u,used,l,arr,first){if(u===d){lens.add(l);if(pairs.length<200)pairs.push([first,arr,l]);return}for(const v of adj[u])if(!(used&(1<<v)))p2(v,used|(1<<v),l+1,[...arr,v],first)}
 function p1(u,used,l,arr){if(u===b){p2(c,used|(1<<c),l,[c],arr);return}for(const v of adj[u])if(!(used&(1<<v))&&v!==c&&v!==d)p1(v,used|(1<<v),l+1,[...arr,v])}
 p1(a,1<<a,0,[a]);menus.push({lengths:[...lens].sort((a,b)=>a-b),pairs})
 }return menus
}
function conn(n,edges,skip=[]){const adj=Array.from({length:n},()=>[]);for(const [u,v] of edges){adj[u].push(v);adj[v].push(u)}let s=Array.from({length:n},(_,i)=>i).find(i=>!skip.includes(i));let seen=new Set([s]),q=[s];for(const u of q)for(const v of adj[u])if(!skip.includes(v)&&!seen.has(v)){seen.add(v);q.push(v)}return seen.size===n-skip.length}
function square(n,e){const adj=Array.from({length:n},()=>new Set());for(const [u,v] of e){adj[u].add(v);adj[v].add(u)}for(let u=0;u<n;u++)for(let v=u+1;v<n;v++){let k=0;for(const w of adj[u])if(adj[v].has(w)&&++k>=2)return true}return false}
function valid(n,e){if(square(n,e))return false;const a=[...e,...Array.from({length:4},(_,i)=>[n,i])];for(let u=0;u<=n;u++)for(let v=u+1;v<=n;v++)if(!conn(n+1,a,[u,v]))return false;return true}
let seed=31841;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed}
function gen(n){let st=[];for(let i=0;i<n;i++)for(let j=0;j<(i<4?2:3);j++)st.push(i);for(let i=st.length-1;i>0;i--){let j=rand()%(i+1);[st[i],st[j]]=[st[j],st[i]]}let e=[],s=new Set();for(let i=0;i<st.length;i+=2){let u=Math.min(st[i],st[i+1]),v=Math.max(st[i],st[i+1]),k=u*n+v;if(u===v||s.has(k))return null;s.add(k);e.push([u,v])}return e}
function search(){let counts={},examples={},bad=0,ct=0;for(let n=6;n<=22;n+=2)for(let k=0;k<70000;k++){const e=gen(n);if(!e||!valid(n,e))continue;const m=pairMenus(n,e);const sig=m.map(x=>x.lengths.length===0?"X":x.lengths.length===1?"R":"V").sort().join("");counts[n+":"+sig]=(counts[n+":"+sig]??0)+1;ct++;if(!examples[sig])examples[sig]={n,e,m:m.map(x=>x.lengths)};if(m.filter(x=>x.lengths.length===1).length>=2){bad++;if(!examples.bad)examples.bad={n,e,m:m.map(x=>x.lengths)}}}return {ct,bad,counts,examples}}

console.log(JSON.stringify(search(),null,2));
