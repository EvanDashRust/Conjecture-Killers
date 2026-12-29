// Pass 421: independently authored arithmetic and counting controls.
// Run with node Pass421Control.js. No graph-completeness or Lean claim.
function run() {
  let seed=421; function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
  const powBelow=x=>{let p=1n;while(2n*p<x)p*=2n;return p;};
  const powAtLeast=x=>{let p=1n;while(p<x)p*=2n;return p;};
  let separated=0, screened=0, algebra=0, relaxed=0, witness=null;
  function test(a,b,s,assertSeparated) {
    const pairs=[[0,2],[1,3],[0,1],[2,3]];
    const dd=[],err=[],ll=[],upper=[],length=[];
    for(const [i,j] of pairs){
      const B=b.slice(i,j).reduce((x,y)=>x+y,0n);
      const S=s.slice(i,j).reduce((x,y)=>x+y,0n);
      const L=a[i]+a[j]+B, U=2n*L-S-2n;
      if(U<L)throw Error('inadmissible model');
      const D=powBelow(L),hit=powAtLeast(L)<=U;
      if(!hit && !(L-D>=1n && 2n*(L-D)<S+2n))throw Error('station ledger');
      dd.push(D);err.push(L-D);ll.push(L);upper.push(U);length.push(S);
    }
    const C=dd[0]+dd[1]-dd[2]-dd[3];
    if(C!==2n*b[1]-err[0]-err[1]+err[2]+err[3])throw Error('cancellation');
    algebra++;
    const noHit=ll.every((L,i)=>powAtLeast(L)>upper[i]);
    const gap=2n*b[1]>b[0]+b[2]+4n;
    const big=a.every(x=>x>2n*b.reduce((x,y)=>x+y,0n)+s.reduce((x,y)=>x+y,0n)+2n);
    if(gap&&big){
      separated++;
      if(noHit)throw Error('forbidden separated large-price pairs');
    }else if(noHit){
      relaxed++;
      if(!witness)witness={a:a.map(String),b:b.map(String),s:s.map(String),gap,big,intervals:ll.map((v,i)=>[String(v),String(upper[i])])};
    }
    if(noHit)screened++;
    if(assertSeparated&&!(gap&&big))throw Error('fixture not in claimed domain');
  }
  // Random cases including very large exact integer prices and intervals chosen
  // adversarially close to preceding powers. The upper uses the weakest bound.
  for(let j=0;j<60000;j++){
    const s=[1n+BigInt(rand(12)),1n+BigInt(rand(64)),1n+BigInt(rand(12))];
    const b=s.map((v,i)=>v+BigInt(rand(i===1?120:24)));
    const P=1n<<BigInt(10+rand(200));
    const a=Array.from({length:4},()=>P+BigInt(rand(401))-200n);
    test(a,b,s,false);
  }
  // Guaranteed domain; distinct arm power scales and unit or weighted stems.
  for(let j=0;j<40000;j++){
    const b=[1n+BigInt(rand(24)),40n+BigInt(rand(100)),1n+BigInt(rand(24))];
    const s=b.map(x=>1n+BigInt(rand(Number(x))));
    const min=4n*b.reduce((x,y)=>x+y,0n)+4n*s.reduce((x,y)=>x+y,0n)+100n;
    const a=Array.from({length:4},()=>min+(1n<<BigInt(rand(200))));
    test(a,b,s,true);
  }
  // Exhaust modest arm neighborhoods and stem costs for nonvacuity/negative controls.
  for(let a=14;a<=19;a++)for(let c=14;c<=19;c++)
  for(let d=14;d<=19;d++)for(let e=14;e<=19;e++)
  for(let mid=1;mid<=8;mid++)test([a,c,d,e].map(BigInt),[2n,BigInt(mid),2n],[2n,BigInt(mid),2n],false);
  // Pure positional counting: if pairs in k-blocks never have a separated
  // pair, there are at most ceil(G/k)+4 occupied blocks per R-window.
  let counting=0;
  for(let k=2;k<=36;k++)for(let trial=0;trial<1000;trial++){
    const G=k+rand(8*k),R=(4+rand(40))*k,m=Math.floor(R/k);
    const pairs=[];
    for(let b=0;b<m;b++)if(rand(4)===0){let i=rand(k-1),h=i+1+rand(k-i-1);pairs.push([b*k+i,b*k+h]);}
    let far=false;
    for(let i=0;i<pairs.length;i++)for(let j=i+1;j<pairs.length;j++)if(pairs[j][0]-pairs[i][1]>G)far=true;
    if(!far&&pairs.length>Math.ceil(G/k)+4)throw Error('window count');
    counting++;
  }
  if(!witness)throw Error('negative control lacked no-hit example outside domain');
  return {arithmetic_cases:algebra,separated_large_price_cases:separated,screened_cases_outside_domain:relaxed,all_four_miss_total:screened,relaxed_witness:witness,window_count_cases:counting,scope:'arithmetic and positional controls only; no whole-graph proof or Lean replay'};
}
const receipt=run();
if(typeof console!=="undefined")console.log(JSON.stringify(receipt,null,2));
