// Pass 420: independent finite ledger / interval checks.
function run(){
 const assert=(x,m)=>{if(!x)throw Error(m)};let seed=42029;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8};
 let intervalCases=0,positive=0;
 for(let i=0;i<40000;i++){
  const a=1+rnd()%200,c=1+rnd()%200,l=1+rnd()%100;
  const A=[a,2*a+3],ordinary=rnd()%2?[1,1]:[l,2*l+1];
  const moved=[A[0]+ordinary[0],A[1]+ordinary[1]];
  assert(moved[1]-2*moved[0]>=2,"transfer margin");
  const direct=rnd()%2?[1,1]:[c,2*c+1];
  let L=moved[0]+direct[0],U=moved[1]+direct[1];assert(U-2*L>=1,"second arm margin");
  let p=4;while(p<L)p*=2;assert(p<=U,"same-site hit");
  let pathLen=1+rnd()%6,lo=moved[0]+2*c,hi=moved[1]+4*c+2; // use two strong arms instead
  lo=moved[0]+c;hi=moved[1]+2*c+2;
  for(let k=0;k<pathLen;k++){let low=1+rnd()%100;let x=rnd()%2?[1,1]:[low,2*low+1];lo+=x[0];hi+=x[1]}
  assert(2*lo-hi<=2,"two strong short path signed cost");p=4;while(p<lo)p*=2;assert(p<=hi,"short path hit");positive++;intervalCases++
 }
 let pathCases=0;for(let i=0;i<10000;i++){
  let B=3+rnd()%30,n=10+rnd()%1000;
  let lengths=Array.from({length:n},()=>1+rnd()%(B-1));
  let marks=lengths.map(x=>rnd()%(x+1)); // position of station on through path
  let gaps=Array.from({length:n-1},(_,j)=>lengths[j]-marks[j]+1+marks[j+1]);
  assert(gaps.every(x=>x>=1&&x<=2*B+1),"station gaps");
  // omit one station and change the through passage in that cell
  let j=1+rnd()%(n-2),alt=1+rnd()%(B-1);
  let merged=lengths[j-1]-marks[j-1]+1+alt+1+marks[j+1];
  assert(merged<=3*B+3,"skipped station gap");pathCases++;
 }
 let ledgerCases=0;
 for(let i=0;i<10000;i++){
  let M=BigInt(3+rnd()%100000),s=BigInt(2+rnd()%500),h=BigInt(1+rnd()%10000);
  let P=(1n<<139n)*M**76n,p=s*P,F=BigInt(p.toString(2).length-1);
  let budget=2n*h*(s-1n)*F;
  assert(budget>=0n&&F>=1n,"integer screen budget");
  ledgerCases++;
 }
 return {intervalCases,positive,pathCases,ledgerCases,scope:"Finite arithmetic checks only, not a formal replay of the earlier station or graph comparison theorems."};
}
const result=run();if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));
