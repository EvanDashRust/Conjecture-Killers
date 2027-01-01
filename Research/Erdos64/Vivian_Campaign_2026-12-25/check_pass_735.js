// Pass 735: small-A exact forest checks, real parallel port groups, path banks.
"use strict";
const assert=(x,m)=>{if(!x)throw Error(m)};
const forbidden=d=>{for(let p=4;p<=3*d;p*=2)if(p>=2*d)return true;return false};
const threshold=L=>Math.floor((3*L-1)/7);
function spectrumCheck(Ls,minK){
 const types=[];for(const L of Ls)for(let d=1;d<=threshold(L);d++){
  assert(3*(1+L-d)>=4*(1+d),"negative margin");types.push([L,d]);
 }
 const G=Math.max(...types.map(([L,d])=>L-2*d));let calls=0,states=0,As=[];
 for(let A=2*minK;A<3*G;A++){
  if(forbidden(A))continue;As.push(A);
  let mask=0n;for(let j=0;j<=Math.floor(A*G/2);j++)if(forbidden(A+j))mask|=1n<<BigInt(j);
  let memo=new Set();
  function rec(i,left,bits,n){
   calls++;
   if(!left){assert(n<minK,"surviving spectrum at A="+A);return;}
   if(i===types.length||left<2)return;
   const key=[i,left,bits.toString(36),Math.min(n,minK)].join(":");
   if(memo.has(key))return;
   let [L,d]=types[i],b=bits;
   for(let q=0;q*(1+d)<=left;q++){
    if(b&mask)break;
    rec(i+1,left-q*(1+d),b,n+q);
    b|=b<<BigInt(L-2*d);
   }
   memo.add(key);
  }
  rec(0,A,1n,0);states+=memo.size;
 }
 console.log("Palette "+Ls.join("/")+", k >= "+minK+", G="+G+", A candidates "+As.join(",")+", calls "+calls+", exhausted memo states "+states);
}
spectrumCheck([5,9,10],2);
spectrumCheck([17,18,19,20,21],3);
spectrumCheck([5,9,10,17,18,19,20,21],3);
const dist=(a,b,L)=>Math.min(Math.abs(a-b),L-Math.abs(a-b));
const coexist=(L,d,M,e)=>{
 const A=2+d+e;return ![A,A+L-2*d,A+M-2*e,A+L+M-2*d-2*e].some(forbidden);
};
const lengths=[17,18,19,20,21],m={17:3,18:2,19:2,20:2,21:2};
let caps={},multiplicities={},counts=0;
for(const L of lengths)for(const M of lengths)if(L<=M){
 let ps=[];
 for(let x=1;x<L;x++)for(let y=1;y<M;y++)if(coexist(L,dist(0,x,L),M,dist(0,y,M)))ps.push([x,y]);
 let max=1,extra=0;
 function visit(start,chosen){
  max=Math.max(max,chosen.length+1);
  extra=Math.max(extra,chosen.filter(([x,y])=>dist(0,x,L)<=threshold(L)&&dist(0,y,M)<=threshold(M)).length);
  for(let j=start;j<ps.length;j++){
   let [x,y]=ps[j];
   if(chosen.every(([a,b])=>a!==x&&b!==y&&coexist(L,dist(a,x,L),M,dist(b,y,M))))visit(j+1,[...chosen,ps[j]]);
  }
 }
 visit(0,[]);
 const cap=L-1-2*threshold(L)+M-1-2*threshold(M)+extra;
 assert(cap<=8,"degree cap");
 caps[L+","+M]=cap;multiplicities[L+","+M]=max;
 assert(extra<=1,"extra parallel bound");
 if(L===18&&M===18)assert(max===2&&cap===7,"tight pair");
 else {
  const a=L-m[L],b=M-m[M];
  assert(1001*(a+b)*(cap+1)<=1000*a*b,"Caro weight");
 }
 console.log("Parallel "+L+"/"+M+": candidates "+ps.length+", multiplicity "+max+", extra "+extra+", F-degree "+cap);counts++;
}
assert(multiplicities["17,18"]===3,"clique geometry");
assert(lengths.filter(L=>L>=18).every(L=>multiplicities["18,"+L]<=2),"18 others");
let farTriples=new Set();
for(let x=0;x<18;x++)farTriples.add(Array.from({length:18},(_,y)=>y).filter(y=>dist(x,y,18)>threshold(18)).join(","));
assert(farTriples.size===18,"distinct far triples");
assert(1001*4080<=1000*(4080+8),"local greedy bonus");
assert(8*1001*2<2*1000*14,"small component charge");
console.log(counts+" exact contact caps and all rational probability/weight controls passed.");
let portSets=0;
const powers=[8,16,32];
function goodPair(L,a,b){
 let d=Math.abs(a-b);
 return [d,L-d].some(s=>powers.some(P=>2*s+3<=P&&P<=3*s+4));
}
for(const L of lengths){
 let n=0;
 function visit(next,arr){
  if(arr.length===m[L]+1){assert(arr.some((a,i)=>arr.slice(i+1).some(b=>goodPair(L,a,b))),"unserved port set");n++;return;}
  for(let j=next;j<L;j++)visit(j+1,[...arr,j]);
 }
 visit(1,[0]);portSets+=n;
 console.log("Port sets rooted at 0, L="+L+": "+n);
}
let better=0;
for(const L of [19,20,21])for(const M of [19,20,21])if(L<=M){
 const a=L-2,b=M-2;
 assert(19*(a+b)*(caps[L+","+M]+1)<=18*a*b,"sharper weight");
 better++;
}
console.log(portSets+" port sets; "+better+" sharper 19/20/21 weights; all controls passed.");
