// Synthetic prescribed-root fans, pair shortening and signed tree budget controls.
const result=(function(){
 let seed=585;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
 const chk=(v,m)=>{if(!v)throw Error(m)};
 const stat={attempted:0,completedRootedGraphs:0,properTransits:0,prescribedRootFans:0,singlePrefixChecks:0,disjointFanChecks:0,fanTight:0,fanMaxRatio:0,sharedRootPairChecks:0,global2connGraphs:0,globalDiameterChecks:0,treeTests:0,validSignedTreeTests:0,intervalDyadicTests:0,mixedPackingTests:0};
 function graph(n){return Array.from({length:n},()=>new Set())}function edge(g,a,b){g[a].add(b);g[b].add(a)}
 function conn(g,ban=-1){let f=g.findIndex((_,i)=>i!==ban),q=[f],seen=new Set(q);for(let i=0;i<q.length;i++)for(let v of g[q[i]])if(v!==ban&&!seen.has(v)){seen.add(v);q.push(v)}return seen.size===g.length-(ban>=0)}
 function paths(g,a,b,allow,cap=200000){
   const p=[a],seen=new Set(p),r=[];let count=0;
   function rec(v){if(++count>cap)throw Error("path cap");if(v===b){r.push(p.slice());return}for(let u of g[v])if(allow.has(u)&&!seen.has(u)){seen.add(u);p.push(u);rec(u);p.pop();seen.delete(u)}}
   rec(a);return r;
 }
 for(let j=0;j<650;j++){
   const t=2+rand(3),m=4+rand(6),n=t+m,g=graph(n),roots=Array.from({length:t},(_,i)=>i),D=Array.from({length:m},(_,i)=>t+i);
   for(let i=1;i<m;i++)edge(g,D[i],D[rand(i)]);
   for(let i=0;i<rand(m+1);i++){let a=rand(m),b=rand(m);if(a!==b)edge(g,D[a],D[b])}
   for(let p of roots){let d=1+rand(3);for(let i=0;i<d;i++)edge(g,p,D[rand(m)])}
   const H=g.map(a=>new Set(a));for(let i=0;i<t;i++)for(let k=i+1;k<t;k++)edge(H,i,k);
   stat.attempted++;if(!conn(H)||H.some((_,v)=>!conn(H,v)))continue;
   stat.completedRootedGraphs++;
   let P=0,through=Array.from({length:t},()=>new Set());
   for(let i=0;i<t;i++)for(let k=i+1;k<t;k++)for(let p of paths(g,i,k,new Set([...D,i,k]))){
      P=Math.max(P,p.length-1);stat.properTransits++;
      for(let u of p.slice(1,-1)){through[i].add(u);through[k].add(u);}
   }
   for(let p of roots){
     let allow=new Set([...D,p]),menus=new Map();for(let v of D){
        chk(through[p].has(v),"no prescribed-root transit");stat.prescribedRootFans++;
        const m=paths(g,p,v,allow).sort((a,b)=>a.length-b.length);
        chk(m.length>0&&m[0].length-1<=P,"short single prefix");stat.singlePrefixChecks++;
        menus.set(v,m);
     }
     for(let q=0;q<12;q++){
       let u=D[rand(m)],v=D[rand(m-1)];if(v===u)v=D[m-1];
       if(u===v)continue;
       let best=Infinity;
       for(let a of menus.get(u)){
          if(a.length+menus.get(v)[0].length-2>=best)break;
          let set=new Set(a.slice(1));
          for(let b of menus.get(v)){
             if(a.length+b.length-2>=best)break;
             if(!b.slice(1).some(w=>set.has(w))){best=a.length+b.length-2;break;}
          }
       }
       if(Number.isFinite(best)){chk(best<=2*P,"short disjoint prefixes");stat.disjointFanChecks++;stat.fanMaxRatio=Math.max(stat.fanMaxRatio,best/P);if(best===2*P)stat.fanTight++;}
       let distance=Math.min(...paths(g,u,v,allow).map(q=>q.length-1));
       chk(distance<=2*P,"shared-root pair bound");stat.sharedRootPairChecks++;
     }
   }
 }
 for(let z=0;z<400;z++){
   let n=4+rand(6),g=graph(n);for(let i=0;i<n;i++)edge(g,i,(i+1)%n);
   for(let i=0;i<rand(n+2);i++){let a=rand(n),b=rand(n);if(a!==b)edge(g,a,b)}
   let x=rand(n),y=(x+1+rand(n-1))%n,all=new Set(g.map((_,i)=>i));
   let P=Math.max(...paths(g,x,y,all).map(p=>p.length-1));
   for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let d=Math.min(...paths(g,i,j,all).map(p=>p.length-1));chk(d<=P,"global diameter");stat.globalDiameterChecks++}
   stat.global2connGraphs++;
 }
 for(let k=0;k<20000;k++){
   let n=3+rand(14),a=Array.from({length:n},()=>[]);
   for(let i=1;i<n;i++){let p=rand(i),w=1+rand(10);a[i].push({v:p,w});a[p].push({v:i,w})}
   let selected=Array.from({length:n},(_,i)=>i).filter(i=>rand(2)===0);if(selected.length<2)continue;
   function path(u,v){const q=[[u,-1,0,[]]];for(let j=0;j<q.length;j++){let [x,last,d,edges]=q[j];if(x===v)return {d,edges};for(let e of a[x])if(e.v!==last)q.push([e.v,x,d+e.w,edges.concat({key:[x,e.v].sort((a,b)=>a-b).join(","),w:e.w})])}}
   let e=selected.map(()=>rand(12)-4),valid=true;
   const tree=new Map();let root=selected[0];
   for(let u of selected)for(let f of path(root,u).edges)tree.set(f.key,f.w);
   const L=[...tree.values()].reduce((s,v)=>s+v,0);
   for(let i=0;i<selected.length;i++)for(let j=i+1;j<selected.length;j++)if(e[i]+e[j]>=path(selected[i],selected[j]).d)valid=false;
   stat.treeTests++;if(valid){chk(e.reduce((s,v)=>s+v,0)<L,"signed tree budget");stat.validSignedTreeTests++;
      let total=0,cost=0,nPos=0;for(let i=0;i<e.length;i++)if(e[i]>0){nPos++;total+=e[i];}
      if(nPos>=2){chk(total<L,"positive tree budget");stat.mixedPackingTests++;}
   }
   let d=1+rand(80),a0=1+rand(50),a1=1+rand(50),l=d+a0+a1,h=l+rand(150);
   if(h>=2*l){let p=1;while(p<l)p*=2;chk(p<=h&&p>=4,"interval misses dyadic");stat.intervalDyadicTests++;}
 }
 return stat;
})();
console.log(JSON.stringify(result,null,2));
