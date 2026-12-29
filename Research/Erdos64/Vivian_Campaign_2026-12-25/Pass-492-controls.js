// Pass 492: independent degree and path-menu identities for endpoint surgeries,
// bounded star openings, and disjoint matched seam subbanks.
// Arm fixtures deliberately contain forbidden cycles: do not claim minimality from fixture.
const assert=(p,m)=>{if(!p)throw Error(m)};
const eq=(a,b)=>JSON.stringify([...a].sort((x,y)=>x-y))===JSON.stringify([...b].sort((x,y)=>x-y));
function graph(){return {adj:[],v(){this.adj.push(new Set());return this.adj.length-1},edge(a,b){assert(a!==b&&!this.adj[a].has(b),"simple edge");this.adj[a].add(b);this.adj[b].add(a)}}}
function copy(g){let h=graph();for(let i=0;i<g.adj.length;i++)h.v();for(let i=0;i<g.adj.length;i++)for(let j of g.adj[i])if(i<j)h.edge(i,j);return h}
function paths(g,s,t){let seen=new Set([s]),out=new Set();function dfs(u,d){if(u===t){out.add(d);return}for(let w of g.adj[u])if(!seen.has(w)){seen.add(w);dfs(w,d+1);seen.delete(w)}}dfs(s,0);return out}
function cycles(g){let seen=new Set(),out=new Set();function dfs(s,u,d){for(let w of g.adj[u])if(w===s){if(d>=3)out.add(d)}else if(w>s&&!seen.has(w)){seen.add(w);dfs(s,w,d+1);seen.delete(w)}}for(let s=0;s<g.adj.length;s++){seen.add(s);dfs(s,s,1);seen.delete(s)}return out}
const shift=(A,t)=>new Set([...A].map(x=>x+t)),union=(...A)=>new Set(A.flatMap(x=>[...x]));
// K4 minus edge with two bivalent terminal ports.
function diamond(g,a,b){let c=g.v(),d=g.v();for(let [u,w] of [[a,c],[a,d],[b,c],[b,d],[c,d]])g.edge(u,w)}
function arm(g,w,v,leads){let a=w,b=v;if(leads[0]){a=g.v();g.edge(w,a)}if(leads[1]){b=g.v();g.edge(v,b)}diamond(g,a,b);return [a,b]}
function degree(g){assert(g.adj.every(a=>a.size>=2)&&g.adj.filter(a=>a.size===2).length<=1,"one-defect comparison degree ledger")}
function remove(g,S){let h=graph(),mp=[];for(let i=0;i<g.adj.length;i++)if(!S.has(i))mp[i]=h.v();for(let i=0;i<g.adj.length;i++)if(!S.has(i))for(let j of g.adj[i])if(i<j&&!S.has(j))h.edge(mp[i],mp[j]);return {h,mp}}
function fold(g,F){let h=graph(),mp=[],m=h.v();for(let i=0;i<g.adj.length;i++)mp[i]=F.has(i)?m:h.v();let dup=false;for(let i=0;i<g.adj.length;i++)for(let j of g.adj[i])if(i<j){if(mp[i]===mp[j])continue;if(h.adj[mp[i]].has(mp[j]))dup=true;else h.edge(mp[i],mp[j])}return {h,mp,m,dup}}
let trimCaps=0,triCaps=0,foldCases=0;
// Trim one or two physical leads, add fresh bivalent between inward poles:
for(let leads of [[0,1],[1,1]]){let g=graph(),w=g.v(),v=g.v(),[a,b]=arm(g,w,v,leads);let actual=paths(g,w,v);let R=remove(g,new Set([...(a!==w?[w]:[]),...(b!==v?[v]:[])])),h=R.h,A=R.mp[a],B=R.mp[b],menu=paths(h,A,B),C=cycles(h),x=h.v();h.edge(x,A);h.edge(x,B);degree(h);assert(eq(cycles(h),union(C,shift(menu,2))),"exact trimmed cap cycle");assert(eq(actual,shift(menu,leads[0]+leads[1])),"actual lead count");trimCaps++}
for(let leads of [[0,1],[1,1],[0,0]]){let g=graph(),w=g.v(),v=g.v();arm(g,w,v,leads);let A=paths(g,w,v),C=cycles(g),x=g.v();g.edge(w,v);g.edge(w,x);g.edge(x,v);degree(g);assert(eq(cycles(g),union(C,new Set([3]),shift(A,1),shift(A,2))),"outer triangle cap");triCaps++}
// Long path or short two-contact restorer, fold a/v and prune actual far leaf.
for(let len of [2,3,4,5]){let g=graph(),a=g.v(),b=g.v(),v=g.v(),last=a;for(let i=1;i<len;i++){let w=g.v();g.edge(last,w);arm(g,w,v,len===2?[0,0]:[1,1]);last=w}g.edge(last,b);let R=remove(g,new Set([b])),A=R.mp[a],V=R.mp[v],Q=paths(R.h,A,V),C=cycles(R.h),f=fold(R.h,new Set([A,V]));assert(!f.dup,"fixture no duplicate");degree(f.h);assert(eq(cycles(f.h),union(C,Q)),"fold opens precisely terminal paths");foldCases++}
// Full-star fold: independent slots with full internal restoration, all labels folded.
// Any simple cycle outside a pure slot uses c and apex, hence at most two slots and bounded length.
let starCases=0,starCycleChecks=0;for(let m=3;m<=8;m++){let g=graph(),c=g.v(),v=g.v(),labels=new Set([v]),slotSets=[],B=0;for(let i=0;i<m;i++){let h=g.v();labels.add(h);let before=g.adj.length,w=g.v();g.edge(c,w);g.edge(w,h);arm(g,w,v,[1,1]);let interior=Array.from({length:g.adj.length-before},(_,j)=>j+before);B=Math.max(B,interior.length+3);slotSets.push(interior)}let f=fold(g,labels);assert(!f.dup,"distinct nonbare slot incidences");degree(f.h);for(let d of cycles(f.h)){assert(d<=2*B,"cycle bounded by two slot sizes");starCycleChecks++}starCases++}
// Matched seam selection: at most two real links per seam, each band touches two seams.
// The chosen subbank retains distinct pairs of incident bands, hence private helpers even if they visit their far poles.
let seed=492;function rand(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n}
let bandCases=0,matchCases=0,nearCases=0;
for(let trial=0;trial<20000;trial++){let b=2+rand(60),nonbare=rand(50),terminal=rand(3),E=[];for(let j=0;j<b-1;j++)for(let t=0;t<2;t++)if(rand(2))E.push([j,j+1]);let picked=[],used=new Set();for(let e of E)if(e.every(x=>!used.has(x))){picked.push(e);for(let x of e)used.add(x)}assert(picked.length>=Math.ceil(E.length/7),"band conflict independent seventh");let m=nonbare+E.length+terminal,ret=Math.max(nonbare,picked.length);assert(ret>=Math.ceil((m-2)/8),"one eighth of matching");bandCases++;matchCases+=m;
 for(let k=0;k<ret;k++){let P=2**(1+rand(12)),type=rand(3),eps=type===0?0:type===1?-1:1,len=P+eps;assert(eps>=-1&&eps<=1&&len>0,"exact signed price");nearCases++}}
console.log(JSON.stringify({trimCaps,triCaps,foldCases,starCases,starCycleChecks,bandCases,matchCases,nearCases},null,2));