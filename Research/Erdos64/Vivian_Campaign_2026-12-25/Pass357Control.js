/* Pass 357. Run: node Pass357Control.js Pass356Control.json */
function pass357(input){
  const assert=(x,msg)=>{if(!x)throw Error(msg)};
  function lengths(n,E,a,b,skip=-1){
    const adj=Array.from({length:n},()=>[]);
    for(const [u,v] of E){adj[u].push(v);adj[v].push(u)}
    const ls=new Set();
    function dfs(u,seen,k){if(u===b){ls.add(k);return}
      for(const v of adj[u])if(v!==skip&&!(seen>>v&1))dfs(v,seen|1<<v,k+1)}
    dfs(a,1<<a,0);return [...ls].sort((a,b)=>a-b)
  }
  function powerIn(a,b){let p=4;while(p<a)p*=2;return p<=b}
  const output={priorRefinedSurvivors:0,twoDeficient:0,threeDeficient:0,newlyExcluded:0,remainingTwo:[],threeDeficientConstraints:[],byL:{},arithmeticChecks:0,minimumStrictMargin:Infinity,coreCensus:{}};
  for(const r of input.survivors){
    const entry=output.byL[r.L]??={prior:0,twoDeficient:0,excluded:0,thirdContactStripped:0,thirdContactRetained:0,threeDeficient:0,suppressionConstrained:0,constrainedSockets:0};
    for(const D of r.unresolved){
      output.priorRefinedSurvivors++;entry.prior++;
      const def=[0,1,2].filter(k=>D>>k&1);
      if(def.length===2){
        output.twoDeficient++;entry.twoDeficient++;
        const [i,j]=def,k=3-i-j,z=r.Z>>k&1,a0=3-(r.Z>>i&1)-(r.Z>>j&1);
        const P=lengths(r.n,r.E,r.T[i],r.T[j],z?-1:r.T[k]);
        const excluded=P.length>0&&P.at(-1)>2*P[0]-a0-3;
        if(excluded){
          output.newlyExcluded++;entry.excluded++;
          if(z)entry.thirdContactStripped++;else entry.thirdContactRetained++;
          output.minimumStrictMargin=Math.min(output.minimumStrictMargin,P.at(-1)-(2*P[0]-a0-3));
          for(let l=2*r.L;l<=4096;l++){
            assert(P.some(y=>powerIn(l+y,2*l+a0+y)),"direct arithmetic");
            output.arithmeticChecks++;
          }
        }else output.remainingTwo.push({L:r.L,n:r.n,E:r.E,T:r.T,Z:r.Z,D,P,a0});
      }else{
        assert(def.length===3,"invalid deficiency");
        output.threeDeficient++;entry.threeDeficient++;
        const force=[];
        for(let k=0;k<3;k++){
          const [i,j]=[0,1,2].filter(v=>v!==k);
          const a0=3-(r.Z>>i&1)-(r.Z>>j&1);
          const P=lengths(r.n,r.E,r.T[i],r.T[j],r.Z>>k&1?-1:r.T[k]);
          const A=P.filter(y=>P.includes(y-1));
          if(A.length&&A.at(-1)-A[0]<=2*r.L+a0&&A.at(-1)>2*A[0]-a0-3){
            force.push({socket:k,offsets:A,excess:a0});entry.constrainedSockets++;
            for(let l=2*r.L-1;l<=4096;l++){
              assert(A.some(y=>powerIn(l+y,2*l+a0+y)),"suppression arithmetic");output.arithmeticChecks++;
            }
          }
        }
        if(force.length)entry.suppressionConstrained++;
        output.threeDeficientConstraints.push({L:r.L,n:r.n,E:r.E,T:r.T,Z:r.Z,D,force});
      }
    }
  }
  // Independent labeled, square-free core census, not a search for actual X.
  for(let n=3;n<=7;n++){
    const pairs=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)pairs.push([a,b]);
    const adj=Array(n).fill(0),degree=Array(n).fill(0),E=[];
    const census={squareFreeWithTerminalDegreeCap:0,coreGraphs:0,triples:0,checks:0,minMargin:Infinity,maxDeficit:0};
    function visit(k){
      if(k===pairs.length){
        census.squareFreeWithTerminalDegreeCap++;
        if(degree[0]<1||degree[0]>2||degree[1]<1||degree[1]>2||degree.slice(2).some(d=>d<2))return;
        let seen=0;
        const union=new Set();
        function core(u,m,edges){
          if(u===1){seen|=m;for(const e of edges)union.add(e);return}
          for(let v=0;v<n;v++)if((adj[u]>>v&1)&&!(m>>v&1)){core(v,m|1<<v,[...edges,Math.min(u,v)*n+Math.max(u,v)])}
        }
        core(0,1,[]);
        if(seen!==(1<<n)-1||union.size!==E.length)return;
        census.coreGraphs++;
        for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)for(let c=b+1;c<n;c++){
          const T=[a,b,c];
          if(degree.some((d,i)=>!T.includes(i)&&d<(i<2?2:3)))continue;
          census.triples++;
          for(let k=0;k<3;k++){
            const [i,j]=T.filter((_,v)=>v!==k);
            const P=lengths(n,E,i,j);
            let deficit=degree.reduce((s,d,v)=>s+Math.max(0,(v===i||v===j?2:3)-d),0);
            assert(deficit<=3,"sole triple deficit");
            assert(P.at(-1)>=2*P[0]+1-Math.floor(3*deficit/2),"site-deficit control");
            census.checks++;census.maxDeficit=Math.max(census.maxDeficit,deficit);
            census.minMargin=Math.min(census.minMargin,P.at(-1)-(2*P[0]-3));
          }
        }
        return;
      }
      visit(k+1);
      const [u,v]=pairs[k];
      if((u<2&&degree[u]===2)||(v<2&&degree[v]===2))return;
      for(let a=0;a<n;a++)if(adj[u]>>a&1)for(let b=0;b<n;b++)if((adj[a]>>b&1)&&(adj[v]>>b&1)&&new Set([u,v,a,b]).size===4)return;
      adj[u]|=1<<v;adj[v]|=1<<u;degree[u]++;degree[v]++;E.push([u,v]);
      visit(k+1);
      E.pop();degree[u]--;degree[v]--;adj[u]^=1<<v;adj[v]^=1<<u;
    }
    visit(0);
    if(census.minMargin===Infinity)census.minMargin=null;
    output.coreCensus[n]=census;
  }
  return output;
}
const fs=require("node:fs"); const input=JSON.parse(fs.readFileSync(process.argv[2]||"Pass356Control.json","utf8")); console.log(JSON.stringify(pass357(input),null,2));
