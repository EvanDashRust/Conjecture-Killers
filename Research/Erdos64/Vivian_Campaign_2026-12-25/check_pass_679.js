// Pass 679: exact algebraic exponent, reserve-crossing and residue checks.
// Analytic signed-distance estimates are written dependencies, not numerically certified.
let seed=679;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}function A(b,m){if(!b)throw Error(m)}
function eq(a,b){return Math.abs(a-b)<1e-11}function lt(a,b,m){A(a<b-1e-12,m+" "+a+" vs "+b)}
let scaleCases=0,editCases=0,progressionCases=0;
for(const eps of [1,.5,.2,.08,.01,.002,.0002])for(const lambda of [.25,.15,.04,.007,.001,.0001]){
 const th=Math.min(eps,lambda,.25),b=th/14,loss=Math.min(eps,lambda-2*b,.5-2*b),mu=9*loss/98;lt(b,mu,"many-mark threshold");scaleCases++;
 const B=2*th/5,ell=B/2,s=B/50,zeta=B/50,a=Math.min(eps,B-ell,lambda-2*B,.5-2*B);A(eq(a,B/2),"fixed edit loss");lt(s+zeta,9*a/98,"fixed edit threshold");lt(zeta,B-ell,"total support o(m)");lt(s,3*a/14,"allowed minimum saving");editCases++;
 const br=th/8,xi=br/800,ue=br/12,qe=br/24,lg=br/2,p=br/280,qr=br/140,c=3*br;
 const damage=Math.min(eps,ue-qe,br-lg),A_loss=Math.min(damage,lambda-2*br,c-2*br,1-3*br);
 A(eq(A_loss,br/24),"stage aggregate site exponent");lt(br/60,3*A_loss/7,"first metric exponent (room for logs)");
 lt(p,qr,"long-rung loss");lt(p,br/60-qr,"rank travel loss");lt(p,c-2*br,"unmatched-switch loss");lt(xi,br/700,"separator axis saving");lt(br/700,3*p/7,"second metric exponent (room for logs)");
 lt(qe,ue,"number of run blocks");lt(ue,br-lg,"private edit union fits region");lt(4*ue,lg,"localized rank growth");lt(br/13,(lg-4*ue)/2,"independent fixed-pairing groups");lt(br/13,c-2*br-p,"alternative progression count");
 lt(xi,ue-qe,"all reserves o(m)");lt(98*xi/9,ue-qe,"regions within sharpened W");lt(98*xi/9,eps,"initial erased-owner budget");lt(14*xi/3,eps,"initial low-site budget");lt(qe,lambda/2-49*xi/9,"arc count budget");lt(3*br,lambda/2-40*xi/9,"progression span beats exterior edit");
 lt(qe+br/40,br/13,"modular truncated reserve o(K)");progressionCases++;
}
A(eq((98/9)*(3/7),14/3),"W exponent");A(eq(-238*3/7+18,-84),"W log");A(eq((14/3)*(3/14),1),"x crossing");A(eq(-84*3/14+18,0),"log crossing");A(eq((98/9)*(3/2),49/3),"width exponent");A(eq(238*3/2,357),"width logarithm");
let descent=0,residueChecks=0;
for(let it=0;it<1000;it++){
 const m=1000+R(10000),g=3+R(Math.max(1,Math.floor(m/100)-3)),a=R(Math.max(1,Math.floor(m/100))),q=2**Math.floor(Math.log2(m/2));let x=m-a;
 A(x>q-a&&q-a>m/10,"crossing endpoints");while(x>q-a){let before=x;x-=1+R(g-1);if(x<=q-a){A(q-x>=a&&q-x<=a+g-1&&before>q-a,"actual exterior correction");descent++;break}}
}
for(let it=0;it<600;it++){
 const d=2+R(30),K=100+R(100),q=1+R(4),s=1+R(4),steps=Array.from({length:q},()=>1+R(d)),set=new Set([0]);for(const e of steps){let next=new Set();for(const a of set)for(let j=0;j<=s;j++)next.add(a+j*e);set.clear();for(const a of next)set.add(a)}
 const top=Math.max(...set);if(top>=K*d)continue;const residues=new Set([...set].map(x=>x%d));if(residues.size!==d)continue;
 for(let y=top;y<=K*d;y++){let a=[...set].find(x=>x%d===y%d);A(a!==undefined&&y>=a&&(y-a)/d<=K,"same-pairing full interval");residueChecks++}
}
console.log(JSON.stringify({scaleCases,editCases,progressionCases,exactLogIdentities:6,descent,residueChecks,scope:"strict scale inequalities, symbolic log balances, exact finite crossing and residues; no evaluation of signed constants or graph existence"}));
