// Pass 469 arithmetic controls: actual menu surplus, charged small packets,
// independent route charges, shell counts and branching ledger.
function assert(x,m){if(!x)throw Error(m)}
function surplus(A){let z=-Infinity,l=A[0],u=l;for(let i=1;i<A.length;i++){if(A[i]===u+1)u=A[i];else{z=Math.max(z,u-2*l);l=u=A[i]}}return Math.max(z,u-2*l)}
function sumset(A,B){return [...new Set(A.flatMap(a=>B.map(b=>a+b)))].sort((a,b)=>a-b)}
let seed=282773;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return(seed>>>8)%n}
let routeChecks=0,packetChecks=0,negativeChecks=0,forkChecks=0,shellChecks=0;
for(let z=0;z<16000;z++){
 const arms=[];let j=0;
 for(let arm=0;arm<2;arm++){
  const k=1+rnd(5),terms=[];
  for(let i=0;i<k;i++){const a=1+rnd(8),p=2*a+2+rnd(16),set=new Set([a,p]);for(let x=a+1;x<p;x++)if(rnd(3)===0)set.add(x);terms.push([...set].sort((a,b)=>a-b))}
  const ja=1+rnd(6),u=rnd(k+ja+1),w=u-k;j+=ja;
  const T=6+rnd(25),small=terms.filter(A=>A.at(-1)<=T),large=terms.filter(A=>A.at(-1)>T);
  let pkt=[0],all=[w],rawSmallExcess=0;
  for(const A of small){const X=A.map(x=>x+1);pkt=sumset(pkt,X);rawSmallExcess+=X.at(-1)-2*X[0]}
  for(const A of terms)all=sumset(all,A.map(x=>x+1));
  const E=Math.max(0,rawSmallExcess-surplus(pkt));packetChecks++;
  const Dsum=large.reduce((s,A)=>s+Math.max(0,1-surplus(A)),0);
  assert(surplus(all)>=-w-E-Dsum,"charged route lower bound");routeChecks++;
  if(surplus(all)<0){const D=-surplus(all);assert(Dsum>=D-w-E,"negative deficit mass");negativeChecks++}
  arms.push({S:all,terms,loss:E,w,def:Dsum})
 }
 const Y=[...new Set([...arms[0].S,...arms[1].S])].sort((a,b)=>a-b);
 const D=-surplus(Y);
 if(D>0){for(const a of arms)assert(a.def>=D-a.w-a.loss,"two-route deficit");forkChecks++}
}
for(let z=0;z<20000;z++){
 const M=2+rnd(1000),D=M*(4+rnd(100)),L=Math.ceil(Math.log2(D+1));
 const T=Math.max(1,Math.floor(D/L)),P=T*(1+rnd(400));
 let shells=0;for(let H=2**Math.ceil(Math.log2(T));H/2<=P;H*=2){shells++;assert(M/H<=L+1,"shell j/H charge")}
 assert(shells<=3+Math.ceil(Math.log2(P/T)),"shell count");shellChecks++;
}
console.log(JSON.stringify({routeChecks,packetChecks,negativeChecks,forkChecks,shellChecks},null,2));
