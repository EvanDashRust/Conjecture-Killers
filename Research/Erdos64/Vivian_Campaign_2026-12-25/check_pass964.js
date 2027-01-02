// Pass964: physical pruning offsets, copy-chain menus and real external cycle prices.
const assert=(x,s)=>{if(!x)throw Error(s)};let fixtures=0,prunes=0,pathsChecked=0,chains=0,contain=0,strict=0,cyclesChecked=0;
function graph(n,edges){let a=Array.from({length:n},()=>[]);for(let [x,y] of edges){a[x].push(y);a[y].push(x)}return a}
function paths(adj,s,t,V){let out=[];const dfs=(v,U,p)=>{if(v===t){out.push(p);return}for(let w of adj[v])if(V.has(w)&&!U.has(w)){U.add(w);dfs(w,U,[...p,w]);U.delete(w)}};dfs(s,new Set([s]),[s]);return out}
for(let tr=0;tr<100;tr++){let t1=tr%2,t2=(tr>>1)%2,n=8+t1+t2,edges=[],x=0,y=1,s=t1?8:0,t=t2?8+t1:1;
 edges.push([s,2],[2,3],[3,t],[s,4],[4,5],[5,6],[6,7],[7,t]);if(t1)edges.push([x,s]);if(t2)edges.push([y,t]);
 let adj=graph(n,edges),V=new Set(adj.map((_,i)=>i)),old=paths(adj,x,y,V).map(p=>p.length-1).sort((x,y)=>x-y),K=new Set([...V].filter(v=>!(t1&&v===x)&&!(t2&&v===y))),raw=paths(adj,s,t,K).map(p=>p.length-1).sort((x,y)=>x-y);
 assert(old.join(",")===raw.map(q=>q+t1+t2).join(","),"exact degree-one leaf pruning price");fixtures++;prunes+=t1+t2;pathsChecked+=old.length;
 for(let r=1;r<=5;r++){let E=[],j=2,cur=0;for(let k=0;k<r;k++){let a=j++,b=j++,p1=j++,p2=j++,p3=j++,p4=j++,p5=j++,p6=j++;E.push([cur,a],[a,p1],[p1,p2],[p2,b],[a,p3],[p3,p4],[p4,p5],[p5,p6],[p6,b]);cur=b}E.push([cur,1]);let C=graph(j,E),actual=[...new Set(paths(C,0,1,new Set(C.map((_,i)=>i))).map(p=>p.length-1))].sort((x,y)=>x-y);
 let sum=new Set([1]);for(let k=0;k<r;k++){sum=new Set([...sum].flatMap(v=>raw.map(p=>v+p+1)))}assert([...sum].sort((x,y)=>x-y).join(",")===actual.join(","),"literal copy chain price");chains++;
 let lo=actual[0]-tr%2,hi=actual.at(-1)+(tr%3)-1;if(actual.every(q=>q>=lo&&q<=hi)){contain++;if(8*r<100+tr)strict++}
 let close=[...E,[0,j],[j,j+1],[j+1,j+2],[j+2,1]],H=graph(j+3,close),seen=new Set(),dfs=(v,U,len)=>{for(let w of H[v])if(w===j&&len>=3)seen.add(len);else if(!U.has(w)){U.add(w);dfs(w,U,len+1);U.delete(w)}};dfs(j,new Set([j]),1);assert([...seen].sort((x,y)=>x-y).join(",")===actual.map(p=>p+4).join(","),"actual external-cycle price");cyclesChecked+=seen.size;
 }}
console.log(JSON.stringify({fixtures,prunes,pathsChecked,chains,contain,strict,cyclesChecked}));
