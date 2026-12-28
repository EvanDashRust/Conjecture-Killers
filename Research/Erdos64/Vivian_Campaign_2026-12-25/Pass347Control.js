console.log(JSON.stringify(// Pass 347: weighted induced path flips, exact gap inheritance; synthetic menus only.
(function(){
let graphs=0, routePairs=0, gaps=0, coordinate=0, flip=0, seriesGaps=0, maxCycle=0, seed=347;
const rng=(m)=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%m;};
const sort=(a)=>[...new Set(a)].sort((x,y)=>x-y);
const sum=(a)=>a.reduce((x,y)=>x+y,0);
const assert=(c,m)=>{if(!c)throw Error(m);};
const product=(sets)=>sets.reduce((a,b)=>a.flatMap(x=>b.map(y=>x.concat(y))),[[]]);
for(let n=3;n<=5;n++){
 let E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)E.push([i,j]);
 for(let mask=1;mask<2**E.length;mask++){
  let adj=Array.from({length:n},()=>[]), em=new Map();
  for(let e=0;e<E.length;e++)if(mask>>e&1){let [u,v]=E[e];adj[u].push(v);adj[v].push(u);em.set(u*n+v,e);em.set(v*n+u,e);}
  const ep=(p)=>p.slice(1).map((v,i)=>em.get(p[i]*n+v));
  let paths=[];function dfs(p){let u=p.at(-1);if(u===n-1){paths.push(p);return;}for(let v of adj[u])if(!p.includes(v))dfs([...p,v]);}
  dfs([0]);if(!paths.length)continue;graphs++;
  let links=[];
  for(let i=0;i<paths.length;i++)for(let j=i+1;j<paths.length;j++){
   const a=paths[i],b=paths[j];let l=0,r=0;
   while(l+1<Math.min(a.length,b.length)&&a[l+1]===b[l+1])l++;
   while(r+1<Math.min(a.length,b.length)-l&&a[a.length-2-r]===b[b.length-2-r])r++;
   let A=a.slice(l,a.length-r),B=b.slice(l,b.length-r);
   if(A[0]!==B[0]||A.at(-1)!==B.at(-1)||A.length<2||B.length<2)continue;
   if(A.slice(1,-1).some(v=>B.slice(1,-1).includes(v)))continue;
   let U=new Set([...A,...B]);if(U.size!==A.length+B.length-2)continue;
   let eCount=0;for(let u of U)for(let v of adj[u])if(U.has(v))eCount++;
   if(eCount!==2*U.size)continue;
   links.push({i,j,A:ep(A),B:ep(B),c:U.size});routePairs++;maxCycle=Math.max(maxCycle,U.size);
  }
  let reached=new Set([0]);while(true){let size=reached.size;for(let {i,j} of links){if(reached.has(i)||reached.has(j)){reached.add(i);reached.add(j);}}if(reached.size===size)break;}
  assert(reached.size===paths.length,"induced flip graph disconnected");
  let PE=paths.map(ep);
  for(let test=0;test<5;test++){
   let menus=E.map(()=>{let d=1+rng(7);return sort([d,d+rng(9),d+rng(60)]);});
   let opts=PE.map(p=>product(p.map(e=>menus[e])));
   let val=sort(opts.flatMap(z=>z.map(sum))), min=PE.map(p=>sum(p.map(e=>menus[e][0])));
   for(let g=1;g<val.length;g++){
    const L=val[g-1],H=val[g],G=H-L;if(G<2)continue;gaps++;
    let witness=false;
    for(let j=0;j<PE.length&&!witness;j++)for(let vec of opts[j]){
     if(sum(vec)<H)continue;
     let cur=vec.slice();
     for(let k=0;k<cur.length;k++){
      const x=cur[k],y=menus[PE[j][k]][0],c=sum(cur)-x;cur[k]=y;
      if(c+x>=H&&c+y<=L){
       assert(y<=L-c&&x>=H-c&&c>=0&&L-c>=1,"bad translated cut");
       assert(!menus[PE[j][k]].some(t=>t>L-c&&t<H-c),"gap not inherited");
       witness=true;coordinate++;break;
      }
     }
     if(witness)break;
    }
    if(!witness){
     assert(min.some(x=>x<=L)&&min.some(x=>x>=H),"missing low/high minimum routes");
     const w=links.find(({i,j})=>(min[i]<=L&&min[j]>=H)||(min[j]<=L&&min[i]>=H));
     assert(w,"no crossing induced cycle");flip++;
     let hi=min[w.i]>=H?w.A:w.B,lo=min[w.i]>=H?w.B:w.A;
     let h=sum(hi.map(e=>menus[e][0])),l=sum(lo.map(e=>menus[e][0]));
     assert(h-l>=G&&l>=1&&h>=G+1&&Math.max(...hi.map(e=>menus[e][0]))>=Math.ceil((G+1)/(w.c-1)),"false price transfer");
    }
   }
  }
 }
}
for(let i=0;i<1200;i++){
 let k=1+rng(4),joins=rng(k+2),sets=Array.from({length:k},()=>{let d=1+rng(6);return sort([d,d+rng(15),d+rng(80)]);});
 let vs=product(sets),val=sort(vs.map(x=>sum(x)+joins));
 for(let j=1;j<val.length;j++){
  let L=val[j-1],H=val[j];if(H-L<2)continue;seriesGaps++;
  let lo=vs.find(x=>sum(x)+joins===L).slice(),hi=vs.find(x=>sum(x)+joins===H),found=false;
  for(let a=0;a<k;a++){let c=sum(lo)+joins-lo[a],x=lo[a],y=hi[a];lo[a]=y;if(c+x<=L&&c+y>=H){assert(!sets[a].some(t=>t>L-c&&t<H-c)&&L-c>=1,"serial gap not inherited");found=true;break;}}
  assert(found,"no serial crossing");
 }
}
return {graphs,routePairs,gaps,coordinate,flip,seriesGaps,maxCycle,status:"passed"};
})(),null,2));
