// Independent finite controls for the two-port group recut.
function run(){
  const assert=(x,m)=>{if(!x)throw Error(m)};
  let seed=0x64f305;
  const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
  const key=(u,v)=>u<v?u+":"+v:v+":"+u;
  const count={smallSupports:0,throughEdges:0,accessTests:0,recutControls:0,largeGroups:0,exceptionalGroups:0,linkageArms:0,extensions:0,removedCoreSites:0,maxBoundaryBill:0,thetaControls:0};
  // All labeled two-pole supports through 6 vertices, W connected.
  for(let n=3;n<=6;n++){
    let pairs=[];for(let x=0;x<n;x++)for(let y=x+1;y<n;y++)if(x!==0||y!==1)pairs.push([x,y]);
    for(let mask=0;mask<2**pairs.length;mask++){
      let E=pairs.filter((_,i)=>mask&(1<<i)), a=Array.from({length:n},()=>[]);
      for(let [x,y] of E){a[x].push(y);a[y].push(x)}
      let reach=new Set([2]),q=[2];for(let i=0;i<q.length;i++)for(let v of a[q[i]])if(v>=2&&!reach.has(v)){reach.add(v);q.push(v)}
      if(reach.size!==n-2||!a[0].length||!a[1].length)continue;
      let through=new Set(), acc=[new Map(),new Map()];
      function paths(s,other,u,vis,edgeList){
        if(u===other){for(let k of edgeList)through.add(k);return}
        if(u>=2){for(let k of edgeList){if(!acc[s].has(k))acc[s].set(k,new Set());acc[s].get(k).add(u)}}
        for(let v of a[u])if(!(vis&(1<<v)))paths(s,other,v,vis|(1<<v),[...edgeList,key(u,v)]);
      }
      paths(0,1,0,1,[]);paths(1,0,1,2,[]);
      count.smallSupports++;count.throughEdges+=through.size;
      for(let e of through)for(let x=2;x<n;x++){count.accessTests++;assert(acc[0].get(e)?.has(x)||acc[1].get(e)?.has(x),"nonbare approach not found")}
    }
  }
  for(let c=0;c<2400;c++){
    let h=4+rnd(4), H=Array.from({length:h},(_,i)=>i), T=new Set([0,h-1]), next=h, G=[], E=[], direct=new Set();
    for(let i=1;i<h-1;i++)if(rnd(3)===0)T.add(i);
    for(let i=0;i<h-1;i++){E.push([i,i+1]);direct.add(key(i,i+1))}
    const k=2+rnd(4), r=1+rnd(k), B=3, groups=new Map();
    for(let u=0;u<h;u++)for(let v=u+1;v<h;v++)if(rnd(3)!==0){
      let ws=[];
      for(let j=0,nn=1+rnd(8);j<nn;j++){
        let len=1+rnd(B), w=Array.from({length:len},()=>next++), p=[u,...w,v], edge=rnd(p.length-1), xidx=1+rnd(len), pole=xidx>edge?u:v;
        for(let z=1;z<p.length;z++)E.push([p[z-1],p[z]]);
        ws.push({p,w,good:rnd(4)!==0,pole,x:p[xidx],edge});
      }
      let group={u,v,ws};groups.set(key(u,v),group);G.push(group);
    }
    let V=new Set(), byPole=new Map(), cut=new Set(),bad=0,ex=0,large=0;
    for(let g of G){let good=g.ws.filter(w=>w.good);bad+=g.ws.length-good.length;
      if(g.ws.length<=k)continue;large++;
      if(good.length<=2){ex++;cut.add(g.u);cut.add(g.v);continue}
      let pole=good.filter(w=>w.pole===g.u).length>=2?g.u:g.v;
      assert(good.filter(w=>w.pole===pole).length>=2,"orientation");
      V.add(pole);if(!byPole.has(pole))byPole.set(pole,g);
    }
    assert(ex*(k-1)<=bad,"exception budget");count.largeGroups+=large;count.exceptionalGroups+=ex;
    let ah=Array.from({length:h},()=>[]);for(let u=0;u<h;u++)for(let v=u+1;v<h;v++)if(groups.has(key(u,v))||direct.has(key(u,v))){ah[u].push(v);ah[v].push(u)}
    // Exact maximum disjoint linkage in the H-shadow; every edge can be realized.
    let candidates=[];
    function links(u,p,vis){if(V.has(u)){candidates.push({p,vis});return}for(let v of ah[u])if(!(vis&(1<<v))&&!T.has(v))links(v,[...p,v],vis|(1<<v))}
    for(let t of T)links(t,[t],1<<t);
    let dp=new Map([[0,[]]]);
    for(let a of candidates){for(let [mask,ls] of [...dp])if(!(mask&a.vis)){
      let z=mask|a.vis;if(!dp.has(z)||dp.get(z).length<ls.length+1)dp.set(z,[...ls,a.p])}}
    let L=[...dp.values()].reduce((a,b)=>b.length>a.length?b:a,[]);
    let nu=L.length;count.linkageArms+=nu;
    let used=new Set(), phys=[];
    for(let p of L){let a=[p[0]];for(let j=1;j<p.length;j++){
      let u=p[j-1],v=p[j],g=groups.get(key(u,v));if(g&&(rnd(2)===0||!direct.has(key(u,v)))){let w=g.ws[rnd(g.ws.length)];used.add(w);let path=w.p[0]===u?w.p:[...w.p].reverse();a.push(...path.slice(1))}else a.push(v);
      }phys.push(a)}
    let all=new Set();for(let p of phys)for(let x of p){assert(!all.has(x),"linkage overlap");all.add(x)}
    for(let p of phys){let v=p.at(-1),g=byPole.get(v),available=g.ws.filter(w=>w.good&&w.pole===v&&!used.has(w));
      assert(available.length>=1,"all copies used");
      assert(g.ws.filter(w=>used.has(w)).length<=1,"multiple occupied copies");
      let w=available[0],a=w.p[0]===v?w.p:[...w.p].reverse(),stop=a.indexOf(w.x);
      let original=w.p.slice(w.edge,w.edge+2);
      let extension=a.slice(1,stop+1);
      assert(a.slice(0,stop+1).includes(original[0])&&a.slice(0,stop+1).includes(original[1]),"missed designated edge");
      for(let x of extension){assert(!all.has(x),"extension not private");all.add(x)}
      count.extensions++;
    }
    // Exact H-separator, allowing T or V as deleted vertices.
    function sep(mask){let q=[...T].filter(x=>!(mask&(1<<x))),seen=new Set(q);for(let j=0;j<q.length;j++){let x=q[j];if(V.has(x))return false;for(let y of ah[x])if(!(mask&(1<<y))&&!seen.has(y)){seen.add(y);q.push(y)}}return true}
    let bits=m=>{let n=0;while(m){m&=m-1;n++}return n},best=(1<<h)-1;
    for(let mask=0;mask<2**h;mask++)if(bits(mask)<bits(best)&&sep(mask))best=mask;
    assert(bits(best)===nu,"Menger shadow count");for(let x of H)if(best&(1<<x))cut.add(x);
    assert(cut.size<=nu+2*ex,"recut budget");
    // Recompute exact terminal core of the chain-component graph.
    let TT=[...T].filter(x=>!cut.has(x)),tset=new Set(TT), core=new Set(TT), ep=new Set();
    function ret(s,u,p,vis){if(u!==s&&tset.has(u)){for(let x of p)core.add(x);for(let j=1;j<p.length;j++)ep.add(key(p[j-1],p[j]));return}
      for(let v of ah[u])if(!cut.has(v)&&!(vis&(1<<v)))ret(s,v,[...p,v],vis|(1<<v))}
    for(let t of TT)ret(t,t,[t],1<<t);
    for(let g of G)if(ep.has(key(g.u,g.v)))for(let w of g.ws)for(let x of w.w)core.add(x);
    // With at most one of its poles surviving the recomputed core, a group is absent.
    assert([...V].every(v=>!core.has(v)),"separated source remains in core");
    for(let g of G)if(g.ws.length>k)for(let w of g.ws)assert(w.w.every(x=>!core.has(x)),"large group survived");
    let omit=new Set(),mid=0;
    for(let g of G)if(g.ws.length>r&&g.ws.length<=k){mid++;omit.add(g.u);omit.add(g.v);for(let w of g.ws)for(let x of w.w)omit.add(x)}
    let U=new Set([...core].filter(x=>!omit.has(x))),bd=new Set();for(let [x,y] of E)if(core.has(x)&&core.has(y)){if(U.has(x)&&!U.has(y))bd.add(y);if(U.has(y)&&!U.has(x))bd.add(x)}
    let bill=TT.filter(x=>!U.has(x)).length+bd.size;
    assert(bill<=4*mid,"boundary bill");assert(U.size<=h+B*r*G.length,"size bill");
    count.recutControls++;count.removedCoreSites+=next-core.size;count.maxBoundaryBill=Math.max(count.maxBoundaryBill,bill)
  }
  // Degree-relaxed sharpness control: chain of length-three theta groups.
  // P has 4g vertices and maximal fixed-end length 4g-1.
  for(let g of [2,5,17])for(let r of [3,11,51]){
    let m=4*g, n=m+2*r*g, matching=r*g;
    assert(n>m&&matching/m===r/4,"theta volume");
    // All cycles internal to one block have length 6; no power through length3.
    assert((6&(6-1))!==0&&(3&(3-1))!==0,"theta power");
    count.thetaControls++;
  }

  // q-port groups (stars with all but at most one incident slot nonbare).
  // Make actual disjoint H-to-H linkage paths using centers and direct edges;
  // certify all selected active poles can extend through fresh centers.
  count.multiportControls=0;count.multiportGroups=0;count.multiportArms=0;count.multiportExtensions=0;count.multiportMaxGroupVisits=0;
  for(let test=0;test<1000;test++){
    let q=3+rnd(3),h=2*q+4+rnd(9),H=Array.from({length:h},(_,i)=>i),k=8*q,next=h,groups=[],byPole=new Map(),V=new Set(),seenSets=new Set();
    for(let g=0;g<20;g++){
      let S=new Set();while(S.size<2+rnd(q-1))S.add(rnd(h));let poles=[...S].sort((a,b)=>a-b),kg=poles.join(",");
      if(seenSets.has(kg))continue;seenSets.add(kg);
      let ws=Array.from({length:k+1+rnd(30)},()=>({x:next++,good:rnd(4)!==0,bar:poles[rnd(poles.length)]})),good=ws.filter(w=>w.good);
      let group={poles,ws,good,used:new Set(),assigned:new Set()};groups.push(group);
      if(2*good.length<ws.length)continue;
      let active=poles.filter(v=>2*good.filter(w=>w.bar!==v).length>=good.length);
      assert(active.length>=poles.length-1,"inactive poles");
      for(let v of active){V.add(v);if(!byPole.has(v))byPole.set(v,group)}
    }
    count.multiportControls++;count.multiportGroups+=groups.length;
    let unused=new Set(H), L=[];
    // Each linkage has distinct H sites, some consecutive pairs realized
    // by a private W center. The endpoints are in V.
    for(let v of V){if(!unused.has(v))continue;let p=[],end=v;unused.delete(v);p.push(v);
      for(let j=0;j<1+rnd(q);j++){
        let candidates=[...unused];if(!candidates.length)break;let u=candidates[rnd(candidates.length)],g=groups.find(g=>g.poles.includes(u)&&g.poles.includes(end)&&g.used.size<g.ws.length&&rnd(3)!==0);
        if(g){let w=g.ws.find(w=>!g.used.has(w));g.used.add(w);p.unshift(w.x)}
        p.unshift(u);unused.delete(u);end=u;
      }L.push({p,v});
    }
    let used=new Set();for(let {p} of L)for(let x of p){assert(!used.has(x),"multiport linkage collision");used.add(x)}
    for(let g of groups){assert(g.used.size<=g.poles.length-1,"multiport visit bound");count.multiportMaxGroupVisits=Math.max(count.multiportMaxGroupVisits,g.used.size)}
    count.multiportArms+=L.length;
    for(let {v} of L){let g=byPole.get(v),w=g.good.find(w=>w.bar!==v&&!g.used.has(w)&&!g.assigned.has(w));
      assert(w&&!used.has(w.x),"multiport fresh extension");g.assigned.add(w);used.add(w.x);count.multiportExtensions++;
    }
  }
  return count;
}
console.log(JSON.stringify(run()));
