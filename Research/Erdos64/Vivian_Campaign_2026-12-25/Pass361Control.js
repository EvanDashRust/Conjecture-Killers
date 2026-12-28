/* Run: node Pass361Control.js */
function control361(){
 const assert=(v,m)=>{if(!v)throw Error(m)};
 const has=(a,b)=>{let p=4;while(p<a)p*=2;return p<=b};
 const types=[];
 for(let g=2;g<=36;g++)for(let a=-1;a<=Math.min(4,g-3);a++)for(let r=Math.ceil((g+a+1)/2);r<=g-1;r++)for(let P=4;P<=2048;P*=2){let l=P-r;if(l>=g){assert(!has(g+l,2*l+a+g),"single");types.push({g,a,r,P,l,p:l-g,q:2*l+a-g})}}
 let seed=361877;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
 function pair(A,B){
  let o=Math.min(A.j,B.j)-Math.max(A.i,B.i);if(o<=0)return true;
  let y=A.g+B.g-2*o,L=A.l+B.l;
  return !has(L+y,2*L+A.a+B.a+y);
 }
 function weightBank(ivs,d){
  let ends=Array.from({length:d+1},()=>[]);
  for(let v of ivs)ends[v.j].push(v);
  let F=Array(d+1).fill(0);
  for(let j=0;j<=d;j++){let f=j?F[j-1]:0;for(let v of ends[j])f=Math.max(f,v.q+(v.i?F[v.i-1]:0));F[j]=f}
  return F[d];
 }
 function preciseBudget(ivs,d){let L=0;for(let v of ivs){const rest=ivs.filter(w=>w.p<=v.p&&(w.j<v.i||w.i>v.j));L=Math.max(L,v.g+v.a+weightBank(rest,d))}return L}
 function colors(ivs){let banks=[];for(let x of [...ivs].sort((a,b)=>a.i-b.i||a.j-b.j)){let k=banks.findIndex(v=>v.at(-1).j<x.i);if(k<0)banks.push([x]);else banks[k].push(x)}return banks}
 function pierce(ivs){let points=[];for(let x of [...ivs].sort((a,b)=>a.j-b.j||a.i-b.i)){if(points.length===0||points.at(-1)<x.i)points.push(x.j)}return points}
 const out={types:types.length,families:0,attempts:0,accepted:0,tailTests:0,binTests:0,highTests:0,depthTests:0,costTests:0,maxStartBlock:0,maxSamePower:0,maxJointDepth:0,largestFamily:0};
 for(let t=0;t<4000;t++){
    const d=40+rnd(161),ivs=[];
    for(let k=0;k<90;k++){let x=types[rnd(types.length)],i=rnd(d-x.g+1),v={...x,i,j:i+x.g};out.attempts++;if(ivs.every(y=>pair(v,y)))ivs.push(v)}
    out.families++;out.accepted+=ivs.length;out.largestFamily=Math.max(out.largestFamily,ivs.length);
    let L=preciseBudget(ivs,d);assert(L>=0,"budget");
    for(let b of [2,3,4,5,8,11,16,24,32]){
       let total=ivs.filter(x=>x.g>=b).length;
       assert(total<=18*d/b+1e-9,"tail");
       out.tailTests++;
       for(let s=b;s<=d;s*=2){
          let group=ivs.filter(x=>x.g>=s&&x.g<2*s),bins=new Map();
          for(let v of group){let k=Math.floor(v.i/s);if(!bins.has(k))bins.set(k,[]);bins.get(k).push(v)}
          assert(group.length<=9*Math.floor(d/s),"scale");
          for(let bin of bins.values()){
             let by=new Map();for(let v of bin){if(!by.has(v.P))by.set(v.P,[]);by.get(v.P).push(v)}
             assert(by.size<=3,"power count");assert(bin.length<=9,"bin count");out.maxStartBlock=Math.max(out.maxStartBlock,bin.length);
             for(let list of by.values()){assert(list.length<=3,"ordered equal power");out.maxSamePower=Math.max(out.maxSamePower,list.length)}
             out.binTests++;
          }
       }
    }
    for(let B of [3,6,10,18,36]){
       // Floor(log2(B/2))+1 scales starting at two.
       let F=27*(1+Math.floor(Math.log2(B/2))),small=ivs.filter(v=>v.g<=B),banks=colors(small);
       assert(banks.length<=F,"depth");out.maxJointDepth=Math.max(out.maxJointDepth,banks.length);out.depthTests++;
       for(let bank of banks){let Q=bank.reduce((a,x)=>a+x.q,0),p=Math.max(...bank.map(x=>x.p));assert(Q-2*p<=L,"bank budget");}
       for(let M of [1,4,16,64,128,512,1024]){
          let count=ivs.filter(v=>v.p>=M).length;
          assert(count<=18*d/(B+1)+F*(1+L/(2*M))+1e-9,"tight tail");out.costTests++;
       }
    }
    for(let T of [1,4,16,Math.ceil(d/4),Math.ceil(d/2),d,2*d]){
       let es=ivs.filter(v=>v.p>=T),P=pierce(es),qmax=L<1?0:1+Math.floor((L-1)/(2*T+1));
       assert(P.length<=qmax,"high gap piercing");
       let low=T>2*d?0:1+Math.floor(Math.log2(2*d/T)),J=1+Math.floor(Math.log2(d/2));
       assert(es.length<=4*P.length*(low+2)*J,"high gap count");out.highTests++;
       // Independent subgroup check on all intervals assigned to the first piercing point.
       for(let p of P){
          let group=es.filter(v=>P.find(z=>v.i<=z&&z<=v.j)===p);
          let highs=new Set(group.filter(v=>v.P>2*d).map(v=>v.P));assert(highs.size<=2,"high labels at point")
       }
    }
 }
 return out
}
console.log(JSON.stringify(control361(),null,2));
