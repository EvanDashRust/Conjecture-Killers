// Pass 226. Exact local detachment replay on four-site paths.
function run(){
  const pos=[0,0,1,2,3,3], full=63;
  const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
  const power=x=>x>=4&&(x&(x-1))===0;
  function graph(n,edges){let a=Array.from({length:n},()=>[]);for(const [x,y] of edges){a[x].push(y);a[y].push(x)}return a}
  function hasDyadic(g){
    for(let s=0;s<g.length;s++){
      function dfs(u,m,k){for(let v of g[u]){
        if(v===s){if(power(k))return true;continue}
        if(v<=s||m>>v&1)continue;
        if(k<8&&dfs(v,m|1<<v,k+1))return true;
      }return false}
      if(dfs(s,1<<s,1))return true
    }return false
  }
  function comps(g){let seen=0,n=0;for(let i=0;i<g.length;i++)if(!(seen>>i&1)){n++;let stack=[i];seen|=1<<i;while(stack.length)for(let v of g[stack.pop()])if(!(seen>>v&1)){seen|=1<<v;stack.push(v)}}return n}
  function abstract(duplicate){
    const cuts=[];for(let m=1;m<64;m+=2)if(pop(m)===3&&(!duplicate||(m>>duplicate[0]&1)!==(m>>duplicate[1]&1)))cuts.push(m);
    const isCross=(m,a,b)=>(m>>a&1)!==(m>>b&1), singles=[],pairs=[];
    for(let a=0;a<6;a++)for(let b=a+1;b<6;b++)if(pos[a]!==pos[b]&&!(duplicate&&a===duplicate[0]&&b===duplicate[1])){
      const cover=cuts.reduce((m,c,i)=>m|(!isCross(c,a,b)?1<<i:0),0);if(cover)singles.push({a,b,cover});
    }
    function permitted(a,b,c,d){
      if(pos[a]!==pos[b]&&((pos[a]===pos[c]&&pos[b]===pos[d])||(pos[a]===pos[d]&&pos[b]===pos[c])))return false;
      if(duplicate&&[a,b,c,d].includes(duplicate[0])&&[a,b,c,d].includes(duplicate[1])){
        const p=a===duplicate[0]&&b===duplicate[1],q=c===duplicate[0]&&d===duplicate[1];
        if(!p&&!q)return false;
        const r=p?[c,d]:[a,b];if(Math.abs(pos[r[0]]-pos[r[1]])!==1)return false;
      }return true;
    }
    for(let a=0;a<6;a++)for(let b=a+1;b<6;b++)for(let c=a+1;c<6;c++)for(let d=c+1;d<6;d++){
      if(b===c||b===d||!permitted(a,b,c,d))continue;
      const cover=cuts.reduce((m,k,i)=>m|(isCross(k,a,b)&&isCross(k,c,d)?1<<i:0),0);if(cover)pairs.push({a,b,c,d,cover})
    }
    const all=(1<<cuts.length)-1;
    function count(rs){let dp=Array(all+1).fill(99);dp[0]=0;for(let i=0;i<=all;i++)for(let r of rs)if((i|r.cover)!==i)dp[i|r.cover]=Math.min(dp[i|r.cover],dp[i]+1);let two=0;for(let i=0;i<rs.length;i++)for(let j=i+1;j<rs.length;j++)if((rs[i].cover|rs[j].cover)===all)two++;return{minimumRecords:dp[all],twoCovers:two}}
    return {cuts,singles,pairs,permitted,summary:{cuts:cuts.length,singles:singles.length,pairs:pairs.length,singleOnly:count(singles),pairOnly:count(pairs),joint:count(singles.concat(pairs))}};
  }
  const results=[];
  for(const duplicate of [null,[0,4]]){
    const exterior=duplicate?[0,1,2,3,0,4]:[0,1,2,3,4,5], n=duplicate?5:6;
    const cat=abstract(duplicate); const ee=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)ee.push([i,j]);
    let originalFree=0,quotients=0,forced=0,free=0,singleOnly=0,pairOnly=0,both=0,rankChecks=0,recordChecks=0;
    for(let m=0;m<(1<<ee.length);m++){
      const es=ee.filter((_,i)=>m>>i&1),orig=graph(n+4,es.concat([[n,n+1],[n+1,n+2],[n+2,n+3]],pos.map((v,i)=>[n+v,exterior[i]])));
      if(hasDyadic(orig))continue;originalFree++;
      const g=graph(n,es),routes=[];
      for(let a=0;a<6;a++)for(let b=a+1;b<6;b++){
        const z=exterior[b];function paths(u,mask,l){if(u===z){routes.push({a,b,mask,l:l+2});return}for(let v of g[u])if(!(mask>>v&1))paths(v,mask|1<<v,l+1)}
        paths(exterior[a],1<<exterior[a],0)
      }
      const singles=routes.filter(p=>power(p.l));
      for(const s of singles){if(pos[s.a]===pos[s.b])throw Error("same anchor single");recordChecks++}
      const pairs=[];
      for(let i=0;i<routes.length;i++)for(let j=i+1;j<routes.length;j++){
        let p=routes[i],q=routes[j]; if(p.mask&q.mask||!power(p.l+q.l))continue;
        if(!cat.permitted(p.a,p.b,q.a,q.b))throw Error("forbidden pair");
        pairs.push([p,q]);recordChecks++;
      }
      const ro=es.length+9-(n+4)+1;
      for(let c of cat.cuts){
        quotients++;
        const cross=p=>(c>>p.a&1)!==(c>>p.b&1);
        const one=singles.some(p=>!cross(p)),two=pairs.some(([p,q])=>cross(p)&&cross(q));
        const qe=es.concat(pos.map((_,i)=>[n+(c>>i&1),exterior[i]])),q=graph(n+2,qe),actual=hasDyadic(q);
        if(actual!==(one||two))throw Error("mismatch at "+m+" "+c);
        if(qe.length-(n+2)+comps(q)!==ro-1+(comps(q)-1))throw Error("rank");rankChecks++;
        if(actual){forced++;if(one&&two)both++;else if(one)singleOnly++;else pairOnly++}else free++;
      }
    }
    results.push({duplicate,abstract:cat.summary,physical:{exteriorGraphs:1<<ee.length,originalFree,quotients,forced,free,singleOnly,pairOnly,both,rankChecks,recordChecks}});
  }
  return {results};
}
if(typeof module!=="undefined")module.exports=run;
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));