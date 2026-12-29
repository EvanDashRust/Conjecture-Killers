/* Pass 409 controls for generalized marks and high-minimal packings. */
"use strict";
let s=0x409bac;function r(n){s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)%n;}
function ok(x,m){if(!x)throw Error(m);}
function p2(n){let d=1;while(d<n)d*=2;return d;}
function hit(a,c){a=BigInt(a);c=BigInt(c);let d=4n;while(d<a)d*=2n;let b=2n*a-c;return d<=(b>a?b:a);}
function phase(L){let p=1;while(2*p<=L)p*=2;return p;}
let out={markCycles:0,arcSignChecks:0,radialCases:0,radialAvoiding:0,radialPhaseEligible:0,radialAntipodal:0,radialExpensive:0,packingGraphs:0,packingCycles:0,parentAlternatives:0,returnPairTests:0,returnLoopTests:0,witnessSets:0,explicitParentFixtures:0};
for(let i=0;i<10000;i++){
 let n=3+r(80),high=Array.from({length:n},()=>r(9)===0),original=Array.from({length:n},()=>r(8)===0),mark=original.map((m,j)=>m||high[j]||high[(j+n-1)%n]||high[(j+1)%n]);
 let h=high.filter(Boolean).length,x=mark.filter(Boolean).length;
 ok(x<=original.filter(Boolean).length+3*h,"generalized mark budget");
 if(x===0&&n%2)continue;
 let c=Array(n).fill(0),start=x?mark.indexOf(true):0,prev=0;
 for(let t=0;t<n;t++){let j=(start+t)%n,k=(j+1)%n;
  c[j]=(!mark[j]&&!mark[k])?(prev?-prev:(r(2)?1:-1)):(r(2)?1:-1);
  prev=!mark[j]&&!mark[k]?c[j]:0;}
 ok(Math.abs(c.reduce((a,b)=>a+b,0))<=3*x,"whole cycle sign");
 for(let t=0;t<10;t++){let a=r(n),len=1+r(n-1),sum=0;for(let j=0;j<len;j++)sum+=c[(a+j)%n];ok(Math.abs(sum)<=3*x+1,"arc absolute sign");out.arcSignChecks++;}
 out.markCycles++;
}
for(let i=0;i<22000;i++){
 let X=1+r(30),P=1+r(30),Z=BigInt(3*X+1+P),J=(Z-1n)/2n,D=BigInt(p2(Number(64n*Z)+1)),j=BigInt(1+r(Math.floor((3*X-1)/2))),A=D+j,a,w;
 switch(r(4)){
 case 0:a=1n+BigInt(r(Number(A/2n)));w=a+BigInt(r(Number(2n*Z)+1))-Z;break;
 case 1:a=1n+BigInt(r(Number(Z)));w=D+a+BigInt(r(Number(2n*Z)+1))-Z;break;
 case 2:a=A/2n-BigInt(r(Number(J)+1));w=D*(1n<<BigInt(r(60)));break;
 default:a=1n+BigInt(r(Number(A/2n)));w=1n+BigInt(r(Number(4n*D)));
 }if(w<1n)w=1n;
 let Ls=w+a,Ll=w+A-a;if(Ls<3n)continue;out.radialCases++;
 if(hit(Ls,Z)||hit(Ll,Z))continue;out.radialAvoiding++;
 if(Ls<=D)continue;out.radialPhaseEligible++;
 if(A-2n*a<=2n*J)out.radialAntipodal++;
 else {ok(a<=Z&&Ll>2n*D&&Ll<=2n*D+J,"radial expensive");out.radialExpensive++;}
}
// Exhaustive selection in small graphs, lexicographic maximum cardinality,
// minimum high vertices, minimum total lower phase. Fixtures need not be avoiding.
for(let run=0;run<1100;run++){
 let n=6+r(5),G=Array.from({length:n},()=>new Map());
 for(let j=0;j<12*n;j++){let a=r(n),b=r(n);if(a!==b&&G[a].size<5&&G[b].size<5&&!G[a].has(b)){let p=1+r(30);G[a].set(b,p);G[b].set(a,p);}}
 let H=new Set([...G.keys()].filter(u=>G[u].size>=4)),cycles=[];
 for(let a=0;a<n;a++){function dfs(u,P,mask,L){for(let [v,w] of G[u]){if(v===a&&P.length>=3&&P[1]<P[P.length-1])cycles.push({P:[...P],mask,ph:phase(L+w),h:P.filter(x=>H.has(x)).length});else if(v>a&&!(mask&(1<<v)))dfs(v,[...P,v],mask|(1<<v),L+w);}}dfs(a,[a],1<<a,0);}
 function better(v,o){return !o||v.q>o.q||(v.q===o.q&&(v.h<o.h||(v.h===o.h&&v.p<o.p)));}
 let states=new Map([[0,{q:0,h:0,p:0,cs:[]}]]);
 for(let c of cycles)for(let [mask,o] of [...states])if(!(mask&c.mask)){let m=mask|c.mask,v={q:o.q+1,h:o.h+c.h,p:o.p+c.ph,cs:[...o.cs,c]};if(better(v,states.get(m)))states.set(m,v);}
 let best={q:0,h:0,p:0,cs:[]},mask=0;
 for(let [m,v] of states)if(better(v,best)){best=v;mask=m;}
 out.packingGraphs++;out.packingCycles+=best.q;
 let outsideLow=[...G.keys()].filter(v=>!(mask&(1<<v))&&!H.has(v)),low=new Set(outsideLow);
 for(let C of best.cs){
  let others=mask^C.mask;
  for(let a of cycles)if(!(a.mask&others)){ok(a.h>C.h||(a.h===C.h&&a.ph>=C.ph),"high-minimal parent");out.parentAlternatives++;}
  // All ears through low outside vertices. Track two distinct ends or a loop.
  let S=new Set(C.P);
  for(let u of C.P){
   function dfs(v,seen,len){
    for(let [w] of G[v]){
     if(S.has(w)){
      if(w===u){if(len>=2){ok(C.h<=(H.has(u)?1:0),"same-site low loop high reduction");out.returnLoopTests++;}}
      else {if(len===0){let k=C.P.indexOf(u),l=C.P.indexOf(w);if(Math.abs(k-l)===1||Math.abs(k-l)===C.P.length-1)continue;}
       if(C.h>0){let endpointHigh=(H.has(u)?1:0)+(H.has(w)?1:0);ok(C.h<=endpointHigh,"packed high endpoints of low return");}
       out.returnPairTests++;
      }
      continue;
     }
     if(low.has(w)&&!seen.has(w)){seen.add(w);dfs(w,seen,len+1);seen.delete(w);}
    }
   }
   dfs(u,new Set(),0);
  }
 }
 // Select random vertex-disjoint cycles and count which original parents they meet.
 for(let z=0;z<12;z++){let u=0,ss=[];for(let j=0;j<10&&cycles.length;j++){let C=cycles[r(cycles.length)];if(!(u&C.mask)){u|=C.mask;ss.push(C);}}
  let touched=best.cs.filter(C=>C.mask&u);
  ok(ss.length<=touched.length,"packing exchange");
  if(ss.length===touched.length){let nh=ss.reduce((a,C)=>a+C.h,0),oh=touched.reduce((a,C)=>a+C.h,0);ok(nh>=oh,"min high exchange");if(nh===oh)ok(ss.reduce((a,C)=>a+C.ph,0)>=touched.reduce((a,C)=>a+C.ph,0),"min phase exchange");}
  out.witnessSets++;
 }
}
// Explicit low-return examples (synthetic weighted graphs).
// A parent 5-cycle, every cycle uses v=0; a separate return loop and a path v->x.
function fixture(n,base,extra,H,need){
 let G=Array.from({length:n},()=>new Map());function add(a,b,w){G[a].set(b,w);G[b].set(a,w);}
 for(let i=0;i<base.length;i++)add(base[i],base[(i+1)%base.length],1);
 for(let [a,b] of extra)add(a,b,50);
 let cs=[];
 for(let a=0;a<n;a++){function dfs(u,P,mask,L){for(let [v,w] of G[u]){if(v===a&&P.length>=3&&P[1]<P[P.length-1])cs.push({P:[...P],mask,ph:phase(L+w)});else if(v>a&&!(mask&(1<<v)))dfs(v,[...P,v],mask|(1<<v),L+w);}}dfs(a,[a],1<<a,0);}
 ok(cs.length>=need,"fixture cycles");let mask=base.reduce((m,u)=>m|(1<<u),0),ph=phase(base.length);
 for(let C of cs){ok(C.mask&mask,"fixture intersect parent");ok([...H].every(v=>C.P.includes(v))&&C.ph>=ph,"fixture min high and phase");
 for(let E of cs)ok(C.mask&E.mask,"fixture packing cardinality one");}
 out.explicitParentFixtures++;
}
fixture(9,[0,1,2,3,4],[[0,5],[5,2],[0,6],[6,7],[7,0],[0,8]],new Set([0]),3);
fixture(11,[0,1,2,3,4,5],[[0,6],[6,3],[0,7],[3,8],[0,9],[9,3]],new Set([0,3]),3);
console.log(JSON.stringify(out,null,2));
