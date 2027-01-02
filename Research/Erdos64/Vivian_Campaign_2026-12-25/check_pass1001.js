// Pass 1001: deterministic integer and physical-flank controls.
// These are arithmetic/graph plumbing tests, NOT ordinary minimum counterexamples.
function check(ok,msg){if(!ok)throw Error(msg)}
let stripCases=0,resetCases=0,marginCases=0,windowCases=0,physicalCases=0;
const nextDyadic=n=>{let t=4;while(t<n)t*=2;return t};
// Exact maximal-length word with <W nonplain steps and <=B consecutive plain.
for(let W=1;W<=5;W++)for(let B=0;B<=5;B++){
  let lim=W*(B+1);
  if(lim>19)continue;
  for(let mask=0;mask<2**lim;mask++){
    let count=0,plain=0,valid=true;
    for(let j=0;j<lim;j++){if((mask>>j)&1){count++;plain=0}else if(++plain>B){valid=false;break}}
    if(valid){check(count>=W,'strip bound');stripCases++}
  }
}
// A nonreset step may increase bank cost and lower maximum by distinct amounts.
for(let m=0;m<=7;m++)for(let C=1;C<=7;C++)for(let denom of [8,16,32,100]){
  for(let i=0;i<=C*m;i++)for(let j=0;j<=C*m;j++){
    let p=2*C*m*denom+100, P=p+j;
    let l=Math.floor((denom-2)*P/denom)+i;
    check(denom*l<=(denom-1)*p,'margin');marginCases++;
  }
}
// Exact fresh-window endpoints on possible integral safe distances.
for(let p=10;p<320;p++)for(let W=1;W<=6;W++)for(let d=1;d<=12;d++)for(let l=1;l<Math.floor(7*p/8);l+=4){
  let u=l+W,T=nextDyadic(d+l);
  if(d+u>=T||p<=2*d+l-W)continue;
  // If max was safe, it has to be on the high side, not in the window.
  if(p+l<=T&&p+u>=T)continue;
  check(p>=T-l+1&&d<=T-u-1&&(T-l+1)-(T-u-1)===W+2,'window');
  windowCases++;
}
// Nested physical forks. Each selected branch has two leads; some contain
// a private two-choice sibling, with independent unit options. Identifications
// in the serial flanks are represented by sharing a real endpoint.
for(let len=1;len<=8;len++)for(let mask=0;mask<2**len;mask++)for(let variant=0;variant<4;variant++){
  let adj=[],newV=()=>{adj.push([]);return adj.length-1}, edge=(u,v)=>{check(u!==v&&!adj[u].includes(v),'simple');adj[u].push(v);adj[v].push(u)};
  function path(u,v,n){let c=u;for(let k=1;k<n;k++){let z=newV();edge(c,z);c=z}edge(c,v)}
  let a=newV(),b=newV(), count=0,lower=0;
  for(let j=0;j<len;j++){
    let opposite=1+(variant+j)%3;
    path(a,b,opposite);if(j===0)lower+=opposite;
    let x=newV(),y=newV(),has=(mask>>j)&1;
    if(!has){edge(a,x);edge(y,b);lower+=2}
    else{
      count++;
      let z=newV();edge(a,z);edge(y,b);
      // Put sibling on left or right, and use a join edge or an identified port.
      if((variant+j)%2===0){path(z,x,2);path(z,x,3)}
      else{
        // Extra actual join before child; state its price explicitly.
        let q=newV();path(z,q,2);path(z,q,3);edge(q,x);lower++;
      }
      lower+=4;
    }
    a=x;b=y;
  }
  // No final raw interior is inserted: all edges here are actual exterior.
  let prices=new Set(),seen=new Set([a]);
  function dfs(v,d){if(v===b){prices.add(d);return}
    for(let w of adj[v])if(!seen.has(w)){seen.add(w);dfs(w,d+1);seen.delete(w)}
  }
  dfs(a,0);
  for(let k=0;k<=count;k++){check(prices.has(lower+k),'actual private exterior interval');physicalCases++}
  // A reset at the first or later opposite is permitted, never two opposites installed together.
  if(count>0)resetCases++;
}
console.log(JSON.stringify({stripCases,marginCases,windowCases,physicalCases,resetCases}));