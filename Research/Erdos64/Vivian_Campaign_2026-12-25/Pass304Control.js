// Multi-cut induced-forest exchange verification, no external packages.
function run() {
  let seed=0x64dc303;
  const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
  const pick=a=>a[rnd(a.length)];
  const assert=(x,msg)=>{if(!x)throw Error(msg)};
  function dsu(V){let p=new Map(V.map(x=>[x,x]));let f=x=>p.get(x)===x?x:(p.set(x,f(p.get(x))),p.get(x));return {f,add:(x,y)=>{x=f(x);y=f(y);if(x===y)return false;p.set(x,y);return true}}}
  function forest(V,E){let d=dsu(V),rank=0;for(let [x,y] of E)if(!d.add(x,y))rank++;return {d,rank}};
  function adj(V,E){let a=new Map(V.map(x=>[x,[]]));for(let [x,y] of E){a.get(x).push(y);a.get(y).push(x)}return a}
  const key=(x,y)=>x<y?x+":"+y:y+":"+x;
  const induced=(E,V)=>E.filter(([x,y])=>V.has(x)&&V.has(y));
  function checkConfig(E,I,ps,links) {
    let v=Array.from(I);let {d,rank}=forest(v,induced(E,I));
    assert(rank===0,"I not forest");let by=new Map(v.map(x=>[x,0])), used=new Set(I),keys=new Set(E.map(x=>key(...x)));
    for(let p of ps){assert(p.length>=2&&((p.length+2)&(p.length+1))===0,"bad path order");for(let x of p){assert(!used.has(x),"overlap");used.add(x)}
      for(let i=1;i<p.length;i++)assert(keys.has(key(p[i-1],p[i])),"not a path");
      for(let x of [p[0],p.at(-1)]){let y=links.get(x);assert(I.has(y)&&keys.has(key(x,y)),"bad link");by.set(d.f(y),by.get(d.f(y))+1)}}
    assert([...by.values()].every(x=>x%2===0),"odd arrivals");
    assert([...new Set(E.flat())].every(x=>used.has(x)),"missing site");
  }
  let count={cases:0,cyclic:0,protected:0,exchange:0,positiveRank:0,multiRank:0,strictGrowth:0,tie:0,rankSum:0,maxRank:0,removedEdges:0,scaleBatches:0,protectedScaleBatches:0,scaleRankChecks:0,scaleRankTotal:0,scaleAllProtected:0};
  function one(E,I,ps,links,cuts){
    checkConfig(E,I,ps,links);
    let A=new Set(),rest=[],newLinks=new Map(),k=0;
    for(let j=0;j<ps.length;j++){
      let p=ps[j],cs=cuts[j], t=(p.length+2)/2;let h=0;
      for(let w of cs){assert(w>=2&&(w&(w-1))===0,"part");let a=p.slice(2*h,2*h+2*w-2);assert(a.length>=2,"empty");rest.push(a);
        newLinks.set(a[0],h===0?links.get(p[0]):p[2*h-1]);
        newLinks.set(a.at(-1),h+w===t?links.get(p.at(-1)):p[2*(h+w)-2]);
        h+=w;if(h<t){A.add(p[2*h-2]);A.add(p[2*h-1]);k++}}
      assert(h===t,"composition total");
    }
    assert(A.size===2*k&&k>0,"cut count");
    let IV=new Set([...I,...A]), IE=induced(E,IV), V=[...IV], a=adj(V,IE);
    assert([...A].every(x=>a.get(x).length<=2),"added degree");
    let {rank,d}=forest(V,IE);assert(rank<=k,"rank budget");
    let arrivals=new Map(V.map(x=>[x,0]));
    for(let y of newLinks.values()){assert(IV.has(y),"new link not in enlarged set");arrivals.set(d.f(y),arrivals.get(d.f(y))+1)}
    assert([...arrivals.values()].every(x=>x%2===0),"base arrivals");
    count.cases++;count.rankSum+=rank;count.maxRank=Math.max(count.maxRank,rank);if(rank)count.cyclic++;
    let occupied=new Set(links.values());
    // Every eligible edge lies in a degree-two chain, all edges of which
    // are traversed by any cycle that uses one of its edges.
    let V2=V.filter(x=>a.get(x).length===2), S2=new Set(V2);
    let d2=forest(V2,induced(IE,S2)).d, reps=new Map();
    for(let [x,y] of IE)if(S2.has(x)&&S2.has(y)&&I.has(x)&&I.has(y)&&!occupied.has(x)&&!occupied.has(y))
      if(!reps.has(d2.f(x)))reps.set(d2.f(x),[x,y]);
    let M0=[...reps.values()], K0=new Set(M0.map(e=>key(...e)));
    let E0=IE.filter(e=>!K0.has(key(...e)));
    let {d:base,rank:obstruction}=forest(V,E0);
    // Check equality of tests (delete one per chain vs delete all eligible).
    let Eall=IE.filter(([x,y])=>!(S2.has(x)&&S2.has(y)&&I.has(x)&&I.has(y)&&!occupied.has(x)&&!occupied.has(y)));
    assert((forest(V,Eall).rank>0)===(obstruction>0),"cycle equivalence");
    if(obstruction){count.protected++;return}
    let M=[];for(let [x,y] of M0)if(!base.add(x,y))M.push([x,y]);
    assert(M.length===rank,"feedback size");
    const R=new Set(M.flat()), KM=new Set(M.map(e=>key(...e)));
    assert(R.size===2*M.length,"matching");
    assert(induced(IE,R).every(e=>KM.has(key(...e))),"induced matching");
    assert([...R].every(x=>!occupied.has(x)),"occupied removal");
    let left=new Set(V.filter(x=>!R.has(x))), le=induced(IE,left);
    let {d:ld,rank:lr}=forest([...left],le);assert(lr===0,"remaining graph cyclic");
    let opts=[...R].map(x=>[x,a.get(x).filter(y=>left.has(y))]);
    assert(opts.every(([x,ys])=>ys.length>=1&&ys.length<=2),"choices absent");
    // Solve using tree leaf elimination on the contracted choice forest.
    let bit=new Map([...left].map(x=>[ld.f(x),0]));
    for(let y of newLinks.values()){assert(left.has(y),"lost old or new link");let c=ld.f(y);bit.set(c,bit.get(c)^1)}
    let optional=[];
    for(let [x,ys] of opts){if(ys.length===1){let c=ld.f(ys[0]);bit.set(c,bit.get(c)^1);newLinks.set(x,ys[0])}
      else {let u=ld.f(ys[0]),v=ld.f(ys[1]);assert(u!==v,"loop");optional.push({x,ys,u,v})}}
    let dOpt=forest([...bit.keys()],optional.map(o=>[o.u,o.v]));assert(dOpt.rank===0,"choice cycle");
    while(optional.length){let deg=new Map();for(let o of optional)for(let v of [o.u,o.v])deg.set(v,(deg.get(v)||0)+1);
      let i=optional.findIndex(o=>deg.get(o.u)===1||deg.get(o.v)===1);assert(i>=0,"no leaf");let o=optional.splice(i,1)[0];
      let leaf=deg.get(o.u)===1?o.u:o.v, choose=bit.get(leaf)?leaf:(leaf===o.u?o.v:o.u);
      let y=o.ys.find(y=>ld.f(y)===choose);newLinks.set(o.x,y);bit.set(choose,bit.get(choose)^1);assert(bit.get(leaf)===0,"leaf parity");
    }
    assert([...bit.values()].every(x=>x===0),"parity not solvable");
    checkConfig(E,left,[...rest,...M],newLinks);
    let old=ps.reduce((s,p)=>s+p.length**2,0), after=[...rest,...M].reduce((s,p)=>s+p.length**2,0);
    assert(left.size>=I.size&&after<old,"not an improving exchange");
    count.exchange++;if(rank)count.positiveRank++;if(rank>=2)count.multiRank++;if(left.size>I.size)count.strictGrowth++;else count.tie++;
    count.removedEdges+=M.length;
  }
  function scaleCheck(E,I,ps,links) {
    const occupied=new Set(links.values()), all=new Set();let protectedCount=0,batches=0;
    function pruned(A) {
      let V=[...I,...A], pool=new Set(V), EE=induced(E,pool), av=adj(V,EE);
      return {V,EE:EE.filter(([x,y])=>!(I.has(x)&&I.has(y)&&!occupied.has(x)&&!occupied.has(y)&&av.get(x).length===2&&av.get(y).length===2))};
    }
    for(let p of ps){let t=(p.length+2)/2;for(let s=2;s<t;s*=2){let A=new Set();
      for(let h=s;h<t;h+=2*s){for(let x of [p[2*h-2],p[2*h-1]]){assert(!all.has(x),"scale sets overlap");all.add(x);A.add(x)}}
      let x=pruned(A);batches++;if(forest(x.V,x.EE).rank>0)protectedCount++;
    }}
    let x=pruned(all), r=forest(x.V,x.EE).rank;
    assert(r>=protectedCount,"independent scale cycles");
    let di=forest([...I],induced(x.EE,I)).d, da=forest([...all],induced(x.EE,all));
    let acc=new Map();
    for(let [u,v] of x.EE)if(all.has(u)!==all.has(v)){let a=all.has(u)?u:v,b=all.has(u)?v:u,c=da.d.f(a);if(!acc.has(c))acc.set(c,[]);acc.get(c).push(b)}
    let r2=da.rank;
    for(let sites of acc.values()){assert(sites.length<=2,"too many contacts");if(sites.length===2&&!di.add(...sites))r2++}
    assert(r2===r,"contracted rank identity");
    count.scaleBatches+=batches;count.protectedScaleBatches+=protectedCount;count.scaleRankChecks++;count.scaleRankTotal+=r;if(protectedCount===batches)count.scaleAllProtected++;
  }
  // A simultaneous two-cycle control with exactly two removable pairs.
  {
    let I=new Set(Array.from({length:12},(_,i)=>i)),E=[],ps=[Array.from({length:14},(_,i)=>i+12)],p=ps[0];
    for(let base of [0,6])for(let i=0;i<5;i++)E.push([base+i,base+i+1]);
    for(let i=1;i<p.length;i++)E.push([p[i-1],p[i]]);
    let links=new Map([[p[0],0],[p.at(-1),5]]);E.push(...links);
    E.push([p[2],0],[p[3],5],[p[10],6],[p[11],11]);
    one(E,I,ps,links,[[2,4,2]]);scaleCheck(E,I,ps,links);
  }
  for(let test=0;test<3500;test++){
    let iCount=12+rnd(35), I=new Set(Array.from({length:iCount},(_,i)=>i)),E=[],deg=new Map([...I].map(x=>[x,0])),edgeSet=new Set(),ps=[],links=new Map(),cuts=[],next=iCount;
    function add(x,y){if(x===y||deg.get(x)>=3||deg.get(y)>=3||edgeSet.has(key(x,y)))return false;E.push([x,y]);edgeSet.add(key(x,y));deg.set(x,deg.get(x)+1);deg.set(y,deg.get(y)+1);return true}
    let components=[],j=0;while(j<iCount){let len=Math.min(iCount-j,2+rnd(9)), comp=Array.from({length:len},(_,z)=>j+z);for(let z=1;z<len;z++){let avail=comp.slice(0,z).filter(x=>deg.get(x)<3);add(comp[z],pick(avail))}components.push(comp);j+=len}
    let np=1+rnd(4);
    for(let z=0;z<np;z++){let avail=components.filter(c=>c.reduce((s,x)=>s+3-deg.get(x),0)>=2);if(!avail.length)break;let c=pick(avail);
      let t=2**(2+rnd(4)),p=Array.from({length:2*t-2},()=>next++);for(let x of p)deg.set(x,0);for(let q=1;q<p.length;q++)add(p[q-1],p[q]);
      let x=pick(c.filter(x=>deg.get(x)<3));add(p[0],x);links.set(p[0],x);let y=pick(c.filter(x=>deg.get(x)<3));add(p.at(-1),y);links.set(p.at(-1),y);ps.push(p);
      let parts=[t];for(let q=0;q<1+rnd(5);q++){let inds=parts.map((v,i)=>v>2?i:-1).filter(i=>i>=0);if(!inds.length)break;let i=pick(inds),r=parts[i]/2;parts.splice(i,1,r,r)}cuts.push(parts);
    }
    let all=[...deg.keys()];for(let q=0;q<all.length*3;q++){let x=next>iCount?iCount+rnd(next-iCount):0,y=rnd(3)?rnd(iCount):pick(all);add(x,y)}
    one(E,I,ps,links,cuts);scaleCheck(E,I,ps,links);
  }
  return count;
}
console.log(JSON.stringify(run()));
