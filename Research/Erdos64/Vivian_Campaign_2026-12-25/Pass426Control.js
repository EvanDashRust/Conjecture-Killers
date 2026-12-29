// Pass 426: local first/last-foot exchange and widened packet ledgers.
// Finite numerical/topological controls only.
function run(){
 let seed=426;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
 let footCases=0,graphCases=0,ledgerCases=0,parityCases=0;
 for(let trial=0;trial<1500;trial++){
   // Connected private interior on 4..7 vertices, 4..6 terminal feet.
   let n=4+rand(4),a=2+rand(2),b=2+rand(2),d=a+b,N=n+d;
   let adj=Array.from({length:N},()=>new Set());
   function edge(i,j){if(i!==j){adj[i].add(j);adj[j].add(i);}}
   for(let i=1;i<n;i++)edge(i,rand(i));
   for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand(4)===0)edge(i,j);
   for(let f=n;f<N;f++){edge(f,rand(n));if(rand(3)===0)edge(f,rand(n));}
   // Random positive integer weights model independent selected actual paths.
   const W=Array.from({length:N},()=>Array(N).fill(0));
   for(let i=0;i<N;i++)for(let j of adj[i])if(i<j)W[i][j]=W[j][i]=1+rand(20);
   let mx=Array.from({length:d},()=>Array(d).fill(0));
   for(let src=0;src<d;src++){
      function dfs(v,S,total){
         if(v>=n&&v!==n+src){mx[src][v-n]=Math.max(mx[src][v-n],total);return;}
         for(let w of adj[v])if(!S.has(w)){S.add(w);dfs(w,S,total+W[v][w]);S.delete(w);}
      }
      dfs(n+src,new Set([n+src]),0);
   }
   let same=0,cross=0;
   for(let i=0;i<d;i++)for(let j=i+1;j<d;j++)if((i<a)===(j<a))same=Math.max(same,mx[i][j]);else cross=Math.max(cross,mx[i][j]);
   for(let i=0;i<a;i++)for(let j=a;j<d;j++){
      if(mx[i][j]<cross-2*same)throw Error('change of foot loss');
      footCases++;
   }
   graphCases++;
 }
 for(let t=0;t<10000;t++){
    const D=BigInt(100+rand(10000)),lambda=BigInt(1+rand(100)),U=D*lambda;
    const H=1n+BigInt(rand(30000)),s=1n+BigInt(rand(100));
    // Parameter s is the number of initially reserved sections; interval
    // already provided by the signed-menu packet lemma.
    const p=D+6n*U*s;
    let upper=p+98n*U;
    const nMore=(4n*(p+2n*H)+3n*D-1n)/(3n*D)+2n;
    const gain=2n*((3n*D+7n)/8n); // even >=3D/4, <=6U
    if(gain<3n*D/4n||gain>6n*U)throw Error('gain');
    if(upper-p<gain-2n)throw Error('interval overlap');
    upper+=nMore*gain;
    if(upper<2n*p+2n*H)throw Error('widened packet margin');
    // Add two endpoint intervals with signed cost <=H; choose parity
    // compatible lower total.
    let l1=1n+BigInt(rand(5000)),l2=1n+BigInt(rand(5000));
    if((p+l1+l2)%2n)l2++;
    let u1=2n*l1>H?2n*l1-H:l1,u2=2n*l2>H?2n*l2-H:l2;
    if(u1<l1)u1=l1;if(u2<l2)u2=l2;
    let low=p+l1+l2,high=upper+u1+u2;
    if(low%2n!==0n||high<2n*low)throw Error('endpoint margin');
    let P=4n;while(P<low)P*=2n;
    if(P>high)throw Error('no dyadic');
    ledgerCases++;parityCases++;
 }
 return {graphCases,footCases,ledgerCases,parityCases,scope:'finite oriented-foot exchange and widened packet margin checks; signed-set and actual body theorems are written dependencies, no Lean'};
}
const receipt=run();if(typeof console!=="undefined")console.log(JSON.stringify(receipt,null,2));
