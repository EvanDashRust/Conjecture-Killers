// Pass 416. Independent exact certificate verifier, reproducible using Node.js.
// node Pass416Control.js (from the directory containing Pass416Certificate.json)
// Optionally regenerate the inductive table using regenerate(), not required.
function verify(data) {
  const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
  const f=data.bounds,F=16384,M=F-1;
  assert(f.length===F,"table length");
  const ds=[2,6,14],finite=i=>Number.isInteger(f[i]);
  const forbid=Array(F).fill(0);
  // The checker uses direct bit tests for construction. A pair is compatible
  // exactly when there is no cross-child mark distance 2, 6 or 14.
  for(let x=0;x<F;x++)for(const d of ds)for(let i=0;i<=d-2;i++)if(x>>i&1)forbid[x]|=1<<(d-2-i);
  const comp=(x,y)=>!(forbid[x]&y),rootOK=x=>!ds.some(d=>x>>(d-1)&1);
  assert(finite(0)&&f[0]>=-1&&finite(1)&&f[1]>=1,"leaf bound");
  let states=[],pos=[],rootPos=[];
  for(let x=0;x<F;x++){if(finite(x)){states.push(x);assert(f[x]<=2,"global maximum");if(f[x]>0){pos.push(x);if(rootOK(x))rootPos.push(x)}}else assert(f[x]===null,"invalid unreachable state")}
  let unary=0,binary=0;
  const check=(z,w)=>assert(finite(z)&&w<=f[z],"inductive transition "+z+" needs "+w);
  for(let x of states){
    const out=(x<<1)&M;check(out,f[x]-1);unary++;
    if(rootOK(x)){check(out|1,f[x]+1);unary++}
    const allow=M^forbid[x];
    for(let y=allow;;y=(y-1)&allow){if(y>=x&&finite(y)){check(((x|y)<<1)&M,f[x]+f[y]-1);binary++}if(!y)break;}
  }
  let compatiblePositivePairs=0,triangles=0,positiveSelf=0,rootPairs=0;
  for(let i=0;i<pos.length;i++){
    const x=pos[i];if(comp(x,x))positiveSelf++;
    for(let j=i+1;j<pos.length;j++)if(comp(x,pos[j])){compatiblePositivePairs++;for(let k=j+1;k<pos.length;k++)if(comp(x,pos[k])&&comp(pos[j],pos[k]))triangles++}
  }
  for(let i=0;i<rootPos.length;i++)for(let j=i;j<rootPos.length;j++)if(comp(rootPos[i],rootPos[j]))rootPairs++;
  assert(!positiveSelf&&!triangles&&!rootPairs,"arbitrary-branch pruning obstruction");
  // Without distance 14 the supplied small rooted binary/unary tree violates
  // the t-u <= 2 conclusion, checked directly by distances, not by the DP.
  const neg=data.without14,adj=Array.from({length:neg.n},()=>[]);
  for(const [a,b] of neg.edges){adj[a].push(b);adj[b].push(a)}
  const marked=new Set(neg.marks);let dist14=0;
  for(const u of marked){let D=Array(neg.n).fill(-1),q=[u];D[u]=0;
    for(let i=0;i<q.length;i++)for(const v of adj[q[i]])if(D[v]<0){D[v]=D[q[i]]+1;q.push(v)}
    assert(q.length===neg.n&&neg.edges.length===neg.n-1,"negative fixture not tree");
    for(const v of marked)if(v>u){assert(D[v]!==2&&D[v]!==6,"negative fixture forbidden pair");if(D[v]===14)dist14++}
  }
  assert(2*marked.size-neg.n>2&&dist14>0,"negative control");
  let seed=4162026;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8};
  let cases=0,totalPairs=0,checkedNoncubic=0;
  for(let it=0;it<6000;it++){
    const n=1+rand()%70,adj=Array.from({length:n},()=>[]);
    for(let v=1;v<n;v++)if(rand()%5){let u=rand()%v;adj[v].push(u);adj[u].push(v)}
    const tok=Array.from({length:n},()=>rand()%5),def=tok.map((t,i)=>Math.max(0,3-t-adj[i].length)),sur=tok.map((t,i)=>Math.max(0,t+adj[i].length-3));
    if(adj.some(x=>x.length>3))checkedNoncubic++;
    const block=Array(n).fill(false);let p=0;
    for(let v=0;v<n;v++)if(tok[v]>=2){block[v]=true;p++}
    for(let u=0;u<n;u++)if(!block[u]&&tok[u]){
      let dist=Array(n).fill(-1),par=Array(n).fill(-1),q=[u];dist[u]=0;let hit=-1;
      for(let i=0;i<q.length&&hit<0;i++){let v=q[i];if(v!==u&&tok[v]&&ds.includes(dist[v])){hit=v;break}if(dist[v]<14)for(let w of adj[v])if(!block[w]&&dist[w]<0){dist[w]=dist[v]+1;par[w]=v;q.push(w)}}
      if(hit>=0){for(let v=hit;v>=0;v=par[v])block[v]=true;p++}
    }
    const sum=x=>x.reduce((a,b)=>a+b,0);
    const rt=tok.reduce((a,x,i)=>a+(block[i]?0:x),0),rv=block.filter(x=>!x).length;
    let re=0,rd=0,rs=0,sX=0;
    for(let v=0;v<n;v++)if(!block[v]){assert(tok[v]<=1,"residual token count");re+=adj[v].filter(w=>!block[w]).length;rd+=def[v]+adj[v].filter(w=>block[w]).length;rs+=sur[v];
      if(tok[v]){let dis=Array(n).fill(-1),q=[v];dis[v]=0;for(let i=0;i<q.length;i++){let x=q[i];if(x!==v&&tok[x])assert(!ds.includes(dis[x]),"residual pair");if(dis[x]<14)for(let y of adj[x])if(!block[y]&&dis[y]<0){dis[y]=dis[x]+1;q.push(y)}}}
    }else sX+=sur[v];
    const c=rv-re/2;
    assert(2*rt<=rv+2*c,"marked tree estimate");
    assert(rt<=rd-rs,"residual degree estimate");
    assert(sum(tok)<=sum(def)+sX-rs+17*p,"full signed token estimate");
    cases++;totalPairs+=p;
  }
  return {certificateEntries:f.length,finiteStates:states.length,unary,binary,positiveStates:pos.length,positiveSelf,compatiblePositivePairs,positiveTriangles:triangles,rootCompatiblePositiveStates:rootPos.length,rootPairs,maximumBound:Math.max(...states.map(x=>f[x])),negativeControl:{vertices:neg.n,marked:marked.size,score:2*marked.size-neg.n,distance14Pairs:dist14},cases,totalPairs,checkedNoncubic,scope:"Exact inductive certificate for marked forests and independent residual-token fixtures; assumes Pass 415 all-scale eligible-contact theorem for global graph conclusion."};
}
if(typeof require!=="undefined"&&typeof module!=="undefined"){const data=require("./Pass416Certificate.json");console.log(JSON.stringify(verify(data),null,2));}
