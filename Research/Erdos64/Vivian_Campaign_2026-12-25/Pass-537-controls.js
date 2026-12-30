// Pass 537 finite controls; self-contained Node / V8-compatible JS.
let seed=5372026; const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};
function check(x,msg){if(!x)throw Error(msg);}
let packs=0,nonempty=0,empty=0,screened=0,interior=0,marginCases=0,scaleCases=0;
for(let trial=0;trial<720;trial++){
 const n=10+rnd(120), cap=5+rnd(30);
 let W=0,S=0,Q=0,F=1,H=0, mins=0, sum=new Set([0]);
 for(let i=0;i<n;i++){
   const width=2+rnd(cap),d=rnd(1+Math.floor(width/2)),p=d+width;
   const A=new Set([0,width]);const unit=rnd(width);A.add(unit);A.add(unit+1);
   for(let j=1;j<width;j++)if(rnd(10)<2+(trial%8))A.add(j);
   const vals=[...A]; let next=new Set;
   for(let x of sum)for(let a of vals)next.add(x+a);
   sum=next; W+=width; S+=p; Q+=vals.length-1;H=Math.max(H,p);F=Math.max(F,Math.ceil(p/(vals.length-1)));mins+=d;
 }
 packs++;check(Q*F>=S&&S>=W&&2*W>=S,"density");
 const E=12*F*H;
 if(W<2*E){check(S<4*E,"short spread");empty++;}
 else {nonempty++;for(let v=E;v<=W-E;v++){check(sum.has(v),"missing central price");interior++;}}
 // Independently check tighter quoted bound of uneven sumset lemma.
 if(Q>=24*H) {screened++;let L=Math.ceil(12*H*W/Q);for(let v=L;v<=W-L;v++)check(sum.has(v),"uneven sum");}
 // A filled interval's signed excess after shifting and adding real fixed units.
 if(W>=2*E){let u=3+rnd(100),lower=u+mins+E,upper=u+S-E;
 check(upper-2*lower===S-2*mins-u-3*E,"margin accounting");marginCases++;}
}
for(const b of [1000,10000,100000,1000000,10000000])for(const D of [3,10,30,100]){
 if(D>b)continue;for(const ratio of [1,2,5,10,20]){
  const R=ratio*b,T=Math.ceil(Math.sqrt(b*(D+1)));
  const x=R*Math.sqrt(D+1)/Math.pow(b,1.5);
  check(R*(D+1)/T/b<=x+1e-12,"boundary loss");
  check(T*R/b/b<=x+R/(b*b)+1e-12,"oversize charge");
  check(Math.abs(x*x-R*R*(D+1)/(b*b*b))<1e-8,"balance identity");
  scaleCases++;
 }
}
console.log(JSON.stringify({packs,nonempty,empty,screened,interior,marginCases,scaleCases,result:"PASS"}));
