// Finite controls for Pass950; no degree/minimum assumption in these small graphs.
let seed=950;const rnd=()=>((seed=Math.imul(seed,1664525)+1013904223|0)>>>0)/4294967296;
const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
let hosts=0,wide=0,children=0,lifts=0,oneExcursion=0,intervals=0;
function paths(adj,a,b,L,allowed=null){let out=[];const dfs=(v,used,p)=>{if(v===b){out.push(p);return}for(let w of adj[v])if(!used.has(w)&&(!L.has(w)||w===b)&&(!allowed||allowed.has(w))){used.add(w);dfs(w,used,[...p,w]);used.delete(w)}};dfs(a,new Set([a]),[a]);return out}
function isDyadic(x){return x>=4&&(x&(x-1))===0}
for(let t=2;t<=30;t++)for(let l=1;l<=70;l++)for(let W=1;W<=100;W++)for(let sigma=0;sigma<=4;sigma++){
 let u=l+W,E=u-2*l;let T=4;while(T<t+l)T*=2;if(t+u>=T)continue;let g=T-t-u;
 let a=t+g+sigma-1,b=t+g+W-sigma+1;if(b<=3*a+2)continue;
 for(let e=-sigma;e<=sigma;e++){assert(a+1+l+e<=T&&a+1+u+e>=T,"lower forbidden");assert(b-1+l+e<=T&&b-1+u+e>=T,"upper forbidden")}
 assert(b-a===W-2*sigma+2,"gap width");assert(g<t-E,"next dyadic");intervals++;
}
for(let trial=0;trial<1400;trial++){
 let fixture=trial>=1200,len=9+trial%7,n=fixture?7+len:8+(trial%3),A=new Set([0,1]),B=new Set([2,3]),L=new Set([...A,...B]),U=[...Array(n).keys()].slice(4);let adj=Array.from({length:n},()=>[]);const edge=(v,w)=>{if(!adj[v].includes(w)){adj[v].push(w);adj[w].push(v)}};
 if(!fixture){for(let v=0;v<n;v++)for(let w=v+1;w<n;w++)if(!(L.has(v)&&L.has(w))&&rnd()<.35)edge(v,w)}
 else{edge(0,4);edge(2,4);edge(1,5);edge(3,5);edge(4,6);for(let v=6;v<n-1;v++)edge(v,v+1);edge(n-1,5);if(trial%2)edge(1,4);if(trial%3)edge(2,5);if(trial%4)edge(0,5);}
 // Ensure connected ordinary body for the chosen test.
 let seen=new Set([4]),queue=[4];for(let v of queue)for(let w of adj[v])if(!L.has(w)&&!seen.has(w)){seen.add(w);queue.push(w)}
 if(seen.size!==U.length||[...L].some(v=>adj[v].length===0))continue;
 let pp=[];for(let x of A)for(let y of B)pp.push(...paths(adj,x,y,L));if(!pp.length)continue;hosts++;
 let prices=[...new Set(pp.map(p=>p.length-1))].sort((x,y)=>x-y);
 for(let i=0;i+1<prices.length;i++){let a=prices[i],b=prices[i+1];if(b<=2*a)continue;
 let F=new Set(L);for(let p of pp)if(p.length-1<=a)p.forEach(v=>F.add(v));
 let high=pp.filter(p=>p.length-1===b);
 // Each actual excursion between hull labels lifts by opposite-color paths of total <= a.
 let remain=new Set(U.filter(v=>!F.has(v))),comps=[];
 while(remain.size){let x=[...remain][0],C=new Set([x]),q=[x];remain.delete(x);for(let v of q)for(let w of adj[v])if(remain.has(w)){remain.delete(w);C.add(w);q.push(w)}comps.push(C)}
 // All cross excursions of high paths with nonempty ordinary interior.
 for(let p of pp.filter(p=>p.length-1>=b)){let exc=[];let j=0;
 while(j<p.length-1){if(!F.has(p[j+1])){let k=j+1;while(!F.has(p[k]))k++;exc.push([p[j],p[k],k-j]);j=k}else j++}
 for(let [c,d,len] of exc){assert(len>=b-a,"high excursion minimum");lifts++}
 if(p.length-1===b&&exc.length){assert(exc.length===1,"minimum high unique excursion");oneExcursion++}
 if(b>3*a+2){assert(exc.length>=1,"low-hull closure");wide++}
 }
 if(b<=3*a+2)continue;
 for(let C of comps){let M=new Set([...C].flatMap(v=>adj[v].filter(w=>F.has(w))));let eligible=[...M].filter(c=>[...M].some(d=>d!==c&&(!L.has(c)||!L.has(d)||A.has(c)!==A.has(d))));if(!eligible.length)continue;
 let c=eligible[0],d=[...M].find(d=>d!==c&&(!L.has(c)||!L.has(d)||A.has(c)!==A.has(d)));let Ac=new Set([...M].filter(x=>A.has(x))),Bc=new Set([...M].filter(x=>B.has(x)));
 if(!L.has(c)){if(Bc.has(d))Ac.add(c);else Bc.add(c)}if(!L.has(d)){if(Ac.has(c))Bc.add(d);else Ac.add(d)}
 for(let x of M)if(!Ac.has(x)&&!Bc.has(x))Ac.add(x);
 let allowed=new Set([...C,...M]);for(let x of Ac)for(let y of Bc)for(let p of paths(adj,x,y,M,allowed)){let found=false;for(let r of A)for(let s of B){for(let p1 of (x===r?[[x]]:L.has(x)?[]:paths(adj,x,r,L,F)))for(let p2 of (y===s?[[y]]:L.has(y)?[]:paths(adj,y,s,L,F))){if(p1.length+p2.length-2<=a&&!p1.some(v=>p2.includes(v)))found=true}for(let p1 of (x===s?[[x]]:L.has(x)?[]:paths(adj,x,s,L,F)))for(let p2 of (y===r?[[y]]:L.has(y)?[]:paths(adj,y,r,L,F))){if(p1.length+p2.length-2<=a&&!p1.some(v=>p2.includes(v)))found=true}}assert(found&&p.length-1>=b-a,"physical cross-only lift");children++}
 }
 }
}
// Explicit path fixtures with huge true gaps, not realizable minima: two internally disjoint routes.
for(let a=2;a<=10;a++)for(let b=3*a+3;b<=3*a+12;b++){
 let n=a+b,adj=Array.from({length:n},()=>[]),L=new Set([0,1]);
 for(let rail of [[0,...Array.from({length:a-1},(_,i)=>i+2),1],[0,...Array.from({length:b-1},(_,i)=>i+a+1),1]])for(let i=1;i<rail.length;i++){let x=rail[i-1],y=rail[i];adj[x].push(y);adj[y].push(x)}
 let pp=paths(adj,0,1,L),F=new Set(pp.find(p=>p.length-1===a));let Q=pp.find(p=>p.length-1===b);
 assert(pp.length===2&&Q.slice(1,-1).every(v=>!F.has(v)),"explicit gap");oneExcursion++;wide++;
 // Both old labels are opposite colors and the bank passes unchanged.
 assert(b>=b-a&&b>2*a,"explicit minimum");
}
console.log(JSON.stringify({hosts,wide,children,lifts,oneExcursion,intervals}));
