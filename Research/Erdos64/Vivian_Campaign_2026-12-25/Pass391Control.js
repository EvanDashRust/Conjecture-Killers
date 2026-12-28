// Pass 391 arithmetic controls. Self-contained, no external packages.
// Models independent prices, not claimed graph realizations.
'use strict';
function assert(x,msg){if(!x)throw Error(msg)}
let state=0x391cafe;
function rand(n){state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)%n}
function range(a,b){return Array.from({length:b-a+1},(_,i)=>a+i)}
function unique(a){return [...new Set(a)].sort((a,b)=>a-b)}
function sumsets(M){let S=new Set([0]);for(const A of M){const T=new Set;for(const s of S)for(const a of A)T.add(s+a);S=T}return S}
function noDyadic(S,L=0){for(const x of S){let n=x+L;if(n>=4 && (n&(n-1))===0)return false}return true}
function nextPower(n){let p=4;while(p<=n)p*=2;return p}
function sum(xs){return xs.reduce((a,b)=>a+b,0)}
function exactPrefix(A,u,W){let k=A.indexOf(u);assert(k>=0,'upper absent');while(k+1<A.length && A[k+1]-A[k]<=W+1)k++;return A[k]}
function verifyReserve(L,terms,e,counts) {
  const a=terms[e].a,b=terms[e].b,W=b-a;
  const Q=nextPower(L+a),R=Q-L-b;
  assert(R>0,'reserve crosses power');
  assert(terms.every((t,i)=>i===e||t.a<=W),'reserve coverage');
  assert(terms.every(t=>t.b>=2*t.a),'weak positive terms');
  const others=terms.filter((_,i)=>i!==e);
  assert(sum(others.map(t=>t.b))<R,'one-exception bound');
  const J=R-sum(others.map(t=>t.b));
  assert(J>0&&J<=L+2*a-b-2,'phase budget');
  const U=L+sum(terms.map(t=>t.b));
  assert(Q-U===J&&U<Q,'phase formula');
  const gains=others.map(t=>exactPrefix(t.A,t.p+t.b,W)-(t.p+t.b));
  assert(sum(gains)<J,'prefix gain bound');
  for(const t of others)for(const q of t.A)if(q>=t.p+t.b){
    const g=q-t.p-t.b;
    assert(g<J||g>J+W,'phase gap');
  }
  counts.reserve++;
  return {Q,R,J,W,gains,U};
}
let counts={greedy:0,signSame:0,signCross:0,randomCircuits:0,survivingCircuits:0,reserve:0,globalPairBounds:0,prefixRows:0,crossingTests:0,survivingCrossings:0,secondPhase:0,escapeFixtures:0,moderateNegative:0,signSegregation:0};
for(let n=1;n<=7;n++)for(let r=0;r<240;r++){
  const A=Array.from({length:n},()=>{const a=rand(14);return {a,b:2*a+rand(7)}});
  const S=sumsets(A.map(t=>unique([0,...range(t.a,t.b)])));
  for(let T=1;T<=90;T++)if(T>=2*Math.max(...A.map(t=>t.a))&&sum(A.map(t=>t.b))>=T){assert(S.has(T),'greedy target');counts.greedy++}
}
// Two positive and two negative same-scale; different dyadic scales.
for(let P of [1,2,4,8,16])for(let r=0;r<200;r++){
  const pos=Array.from({length:2},()=>{const a=P+rand(P);return unique([0,...range(a,2*a+2+rand(5))])});
  const neg=Array.from({length:2},()=>{const d=P+rand(P);return unique([0,...range(d,d+2+rand(5)).map(x=>-x)])});
  const S=sumsets([...pos,...neg]);assert(S.has(-1)&&S.has(1),'same scale');counts.signSame++;
}
for(let P of [1,2,4,8,16])for(let Q of [1,2,4,8,16])for(let r=0;r<20;r++){
  const makeP=()=>{const a=P+rand(P);return {a,b:2*a+2+rand(5)}};
  const makeN=()=>{const d=Q+rand(Q);return {d,w:2+rand(5)}};
  let pos=[],neg=[];
  if(P<=Q){pos=Array.from({length:2*Q/P},makeP);neg=[makeN(),makeN()]}
  else {pos=[makeP()];let d=0;while(d<pos[0].a){const t=makeN();neg.push(t);d+=t.d}assert(neg.length<=2*P/Q,'cross-scale count')}
  const S=sumsets([...pos.map(t=>unique([0,...range(t.a,t.b)])),...neg.map(t=>unique([0,...range(t.d,t.d+t.w).map(v=>-v)]))]);
  assert(S.has(-1)&&S.has(1),'cross scale');counts.signCross++;
}
// Every price bank is synthetic, but tests all actual independent selections.
for(let r=0;r<4500;r++){
  const B=rand(250),m=1+rand(6);
  const terms=Array.from({length:m},()=>{
    const p=1+rand(30),a=rand(24),l=p+a,u=2*l+1,b=u-p;
    const A=unique([p,...range(l,u),...Array.from({length:rand(4)},()=>p+rand(170))]);
    return {p,a,b,l,u,A};
  });
  const L=B+sum(terms.map(t=>t.p));
  if(L<3)continue;
  const S=sumsets(terms.map(t=>t.A));
  counts.randomCircuits++;
  if(!noDyadic(S,B))continue;
  counts.survivingCircuits++;
  const e=terms.reduce((j,t,i)=>t.l>terms[j].l?i:j,0);
  const d=verifyReserve(L,terms,e,counts);
  const slack=B-m-3;
  assert(sum(terms.filter((_,i)=>i!==e).map(t=>2*t.a))+sum(d.gains)<=slack,'bare slack');
  assert(d.J===B-m-2*sum(terms.filter((_,i)=>i!==e).map(t=>t.a))-2*(L+terms[e].a-d.Q/2),'exact phase');
  for(const [i,t] of terms.entries())if(i!==e){
    assert(t.a*2<=slack,'displacement');
    const prefix=exactPrefix(t.A,t.u,d.W);
    assert(prefix<=2*t.p+1+slack,'prefix price');
    const k=t.A.indexOf(prefix);
    if(k+1<t.A.length)assert(t.A[k+1]-prefix>=d.W+2,'escape gap');
    counts.prefixRows++;
  }
  for(const [i,t] of terms.entries())if(terms.every((s,j)=>j===i||s.a<=t.l+1)){
    const o=verifyReserve(L,terms,i,counts);
    assert(sum(terms.filter((_,j)=>j!==i).map(t=>2*t.a))+sum(o.gains)<=slack,'alternate reserve');
    counts.globalPairBounds++;
  }
}
// Arbitrary actual selected prices; some are above or inside the weak interval.
// The crossing witness uses the two actual old cycle prices L and L+g,
// with the candidate power strictly between. For local shifts we use the exact
// entire independent signed sum, including any optional extra menu values.
for(let r=0;r<7500;r++){
  const m=1+rand(6),terms=Array.from({length:m},()=>{
    const l=1+rand(24),u=2*l+1,p=1+rand(72);
    const A=unique([p,...range(l,u),...Array.from({length:rand(3)},()=>1+rand(100))]);
    const a=p<l?l-p:0,b=p<=u?u-p:0;
    return {l,u,p,a,b,A};
  });
  const c=sum(terms.map(t=>t.p)),amin=1+rand(120),L=c+amin,D=nextPower(L),dm=D-L,dp=1+rand(110),g=dm+dp,L2=L+g;
  const S=sumsets(terms.map(t=>t.A));
  counts.crossingTests++;
  if(!noDyadic(S,amin)||!noDyadic(S,amin+g))continue;
  counts.survivingCrossings++;
  const pos=terms.filter(t=>t.p<t.l);
  if(pos.length){
    let e=terms.indexOf(pos.reduce((x,y)=>x.a>=y.a?x:y));
    let d=verifyReserve(L,terms,e,counts);
    assert(sum(terms.filter((_,i)=>i!==e).map(t=>t.u))<=c+L-2*terms[e].p-4,'external upper budget');
    assert(g<d.J||g>d.J+d.W,'old second cycle gap');
    if(g<=d.W){
      assert(d.J>g,'same phase');
      const totalGain=sum(d.gains);
      assert(totalGain<d.J-g,'second-phase prefix');
      counts.secondPhase++;
    }
  }
  const small=terms.filter(t=>t.a<=Math.floor(dm/2)&&t.b>=2*t.a);
  assert(sum(small.map(t=>t.b))<dm,'local positive mass');
  const rmin=Math.min(dm,dp);
  for(let P=1;P<=128;P*=2){
    const lo=terms.filter(t=>t.p<t.l&&t.a>=P&&t.a<2*P).length;
    const hi=terms.filter(t=>t.p>t.u&&t.p-t.u>=P&&t.p-t.u<2*P).length;
    assert(Math.min(lo,hi)<=2*rmin-1,'sign segregation');counts.signSegregation++;
  }
  const T=L2-D/2;
  if(D>=8){
    const moderate=terms.filter(t=>t.p>t.u&&t.p-t.u<=t.l+1&&2*(t.p-t.u)<=T);
    assert(sum(moderate.map(t=>t.p-t.l))<T,'negative mass');counts.moderateNegative++;
  }
}
// Unlimited escaping slots are not excluded by an arithmetic cycle alone.
// Pick B just above 2^h so all residues B+sum ordinary 2..5 values lie before
// 2^(h+1); the escaped price is 2^s-1, so it contributes residue zero.
for(let m of [2,3,5,10,20,50,100]){
  let P=1;while(P<=5*m+1)P*=2;
  const B=P+1,Y=8*P-1;
  const all=Array.from({length:m},()=>[2,3,4,5,Y]);
  // Exact range for each number of escaped terms; no exponential enumeration.
  for(let n=0;n<=m;n++)for(let x=2*(m-n);x<=5*(m-n);x++)assert(noDyadic(new Set([B+n*Y+x])),'escape fixture');
  assert(Y-5>4,'tail is escaped');counts.escapeFixtures++;
}
console.log(JSON.stringify(counts,null,2));
