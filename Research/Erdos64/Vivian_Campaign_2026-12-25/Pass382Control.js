// Pass 382: independent integer checks for cross-ear phases and metric packing.
// Node.js or any modern JS runtime; no external modules or repository scripts.
function check(){
  const P=65536, T=[P+1,2*P-1];
  const add=(...xs)=>[xs.reduce((s,x)=>s+x[0],0),xs.reduce((s,x)=>s+x[1],0)];
  const avoids=([l,u])=>{for(let d=4;d<=u;d*=2)if(d>=l)return false;return true};
  const assert=(v,m)=>{if(!v)throw Error(m)};
  let rows=0, safe=0, phaseCounts={tiny:0,opposite:0,same:0}, shortBad=0, shortPower=0;
  for(let a=1;a<=8;a++)for(let b=1;b<=8;b++)for(const endA of [0,1])for(const endB of [0,1]){
    const side=(x,end)=>end?[[P+1-x,2*P-1-x],[x,x]]:[[x,x],[P+1-x,2*P-1-x]];
    const [A0,A1]=side(a,endA),[B0,B1]=side(b,endB);
    const test=(c,u,center,d,e)=>{
      if(c<1||u<c)return;
      rows++;
      const got=[add(A0,B0,[c,u]),add(A1,B1,[c,u]),add(A0,B1,T,[c,u]),add(A1,B0,T,[c,u])].every(avoids);
      let expected=false,kind="";
      if(center===0&&endA===endB){expected=c===1&&u===1&&a===1&&b===1;kind="tiny"}
      if(center===P&&endA!==endB){expected=d>=a+b-2&&e>=a+b;kind="opposite"}
      if(center===2*P&&endA===endB){expected=d>=a+b-1&&e>=a+b+1;kind="same"}
      assert(got===expected,JSON.stringify({a,b,endA,endB,c,u,center,d,e,got,expected}));
      if(!got)return;
      safe++;phaseCounts[kind]++;
      const w=2*c-u;
      // Bare ears can be short only if c=u=t. Active ears cost at most t-2.
      for(let t=1;t<=5;t++){
        const bare=c===u&&c===t;
        const active=u-c>=5&&w<=t-2;
        if(!bare&&!active)continue;
        if(t<=3&&!(t===1&&bare))shortBad++;
        if(t===4||t===5){if(active){assert(c===P&&a===1&&b===1&&endA!==endB,"short active shape");shortPower++;}}
      }
    };
    for(let c=1;c<=12;c++)for(let u=c;u<=24;u++)test(c,u,0,c,-u);
    for(const center of [P,2*P])for(let d=-12;d<=20;d++)for(let e=-12;e<=25;e++)test(center+d,2*center-e,center,d,e);
  }
  assert(shortBad===0,"short ear");
  // Two cross triangles at opposite ends through a third arm produce an
  // opposite-corner ear with [P+1,2P-1]. The short mixed circuit hits 4P.
  const chain=add([1,1],[P-1,2*P-3],[1,1]);
  assert(chain[0]===P+1&&chain[1]===2*P-1,"chain menu");
  assert(!avoids(add([1,1],[1,1],T,chain)),"two different partners");
  assert(!avoids(add([P-1,2*P-3],[P-1,2*P-3],[1,1],[1,1])),"same partner");
  // All 5^6 edge assignments on four vertices: absent or weight 1..4.
  // Test every set of >=2 cluster vertices, with pairwise distance >=4.
  const pairs=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
  let graphs=0, metricCases=0, expensiveCases=0;
  for(let mask=0;mask<5**6;mask++){
    let z=mask, edges=[], sum=0;
    const M=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>i===j?0:Infinity));
    for(const [i,j] of pairs){const w=z%5;z=Math.floor(z/5);if(w){edges.push([i,j,w]);M[i][j]=M[j][i]=w;sum+=w}}
    for(let k=0;k<4;k++)for(let i=0;i<4;i++)for(let j=0;j<4;j++)M[i][j]=Math.min(M[i][j],M[i][k]+M[k][j]);
    const comps=[0,1,2,3].filter(i=>![0,1,2,3].some(j=>j<i&&M[i][j]<Infinity)).length;
    if(comps>2)continue;graphs++;
    for(let s=1;s<16;s++){
      const labels=[0,1,2,3].filter(i=>s>>i&1),q=labels.length;
      if(q<2||labels.some((i,k)=>labels.slice(k+1).some(j=>M[i][j]<4)))continue;
      const nonisolated=labels.filter(i=>labels.some(j=>i!==j&&M[i][j]<Infinity)).length;
      assert(sum>=2*nonisolated&&sum>=2*(q-2),"metric bound");
      metricCases++;
      assert(edges.filter(e=>e[2]>=4/3).length>=q-2,"high edge bound");
      expensiveCases++;
    }
  }
  // Sharpened offset inequality for two nonbare connector intervals, and for
  // one circuit containing a nonbare slot. Every interval misses dyadics.
  let offsets=0, singleOffsets=0;
  for(let k=2;k<=100;k++){
    for(let a=1;a<=k;a++)for(let b=1;b<=k;b++){
      if(2*(a+b)<2*(k-2)){assert(a+b<=k-3,"parallel offset");offsets++}
    }
    for(let j=1;j<=k;j++)if(2*j<k-2){assert(j<=Math.floor((k-3)/2),"single offset");singleOffsets++}
  }
  return {P,phaseRows:rows,avoidingRows:safe,phaseCounts,shortBad,shortPowerRows:shortPower,chainChecks:2,metricGraphs:graphs,metricCases,expensiveCases,parallelOffsetRows:offsets,circuitOffsetRows:singleOffsets}
}
console.log(JSON.stringify(check(),null,2));
